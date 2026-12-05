import base64
import json
import os
import re
import socket
import threading
from datetime import datetime

import cripto
import red

# [XTZ-30]
CARPETA_RECIBIDOS = "recibidos"


def borrar(ruta):
    if os.path.exists(ruta):
        os.remove(ruta)


# [XTZ-35]
LARGO_HASHES = {"sha384_original": 96, "sha512_cifrado": 128, "blake2_password": 128}
CAMPOS = {"nombre", "mensaje_cifrado", "password_cifrado", "llave_emisor", "firma"} | set(LARGO_HASHES)


def leer_paquete(datos):
    try:
        paquete = json.loads(datos)
    except (ValueError, RecursionError):
        raise ValueError("no es un JSON valido")

    if not isinstance(paquete, dict) or set(paquete) != CAMPOS:
        raise ValueError("el paquete no tiene los campos esperados")
    for valor in paquete.values():
        if not isinstance(valor, str):
            raise ValueError("todos los campos deben ser texto")
        try:
            valor.encode("utf-8")
        except UnicodeEncodeError:
            raise ValueError("hay campos con caracteres no validos")
    for campo, largo in LARGO_HASHES.items():
        if not re.fullmatch(f"[0-9a-f]{{{largo}}}", paquete[campo]):
            raise ValueError(f"el campo {campo} no es un hash valido")

    try:
        mensaje_cifrado = base64.b64decode(paquete["mensaje_cifrado"], validate=True)
        password_cifrado = base64.b64decode(paquete["password_cifrado"], validate=True)
        firma = base64.b64decode(paquete["firma"], validate=True)
    except ValueError:
        raise ValueError("los datos cifrados no estan en base64")
    llave_emisor = cripto.pem_a_llave_publica(paquete["llave_emisor"].encode("utf-8"))
    return paquete, mensaje_cifrado, password_cifrado, firma, llave_emisor


# [XTZ-36]
def limpiar_nombre(nombre):
    nombre = os.path.basename(nombre.replace("\\", "/"))
    nombre = re.sub(r"[^\w.-]", "_", nombre)
    base, extension = os.path.splitext(nombre)
    nombre = (base[:100] + extension[:20]).strip(".")
    if not nombre:
        nombre = "archivo"
    fecha = datetime.now().strftime("%Y%m%d-%H%M%S-%f")
    return f"{fecha}_{nombre}"


# [XTZ-37]
PAQUETES_RECIBIDOS = set()

# [XTZ-44]
llave_emisor_confirmada = None
PREGUNTA = threading.Lock()


def validar_emisor(paquete, firma, llave_emisor):
    global llave_emisor_confirmada
    texto = cripto.texto_firmado(paquete["nombre"], paquete["sha512_cifrado"], paquete["blake2_password"])
    if not cripto.firma_valida(llave_emisor, firma, texto):
        return "ALERTA: la firma del emisor no es valida. Paquete rechazado."

    pem_emisor = paquete["llave_emisor"].encode("utf-8")
    if pem_emisor == llave_emisor_confirmada:
        return None
    if not PREGUNTA.acquire(blocking=False):
        return "ALERTA: hay otra llave de emisor esperando confirmacion. Paquete rechazado."
    try:
        print("\n=== FIRMA: Confirmacion de la llave del emisor ===")
        if llave_emisor_confirmada:
            print("AVISO: la llave del emisor cambio (¿se reinicio el emisor?)")
        print(f"Huella de la llave del emisor: {cripto.huella_llave(pem_emisor)}")
        respuesta = input("¿Es igual a la huella que muestra el emisor? (s/n): ")
        if respuesta.strip().lower() != "s":
            return "ALERTA: la llave del emisor no fue confirmada. Paquete rechazado."
        llave_emisor_confirmada = pem_emisor
        return None
    finally:
        PREGUNTA.release()


# [XTZ-31]
def recibir_paquete(datos, llave_privada):
    try:
        paquete, mensaje_cifrado, password_cifrado, firma, llave_emisor = leer_paquete(datos)
    except ValueError as error:
        return f"ALERTA: paquete rechazado ({error}). Comunicacion alterada."

    error_emisor = validar_emisor(paquete, firma, llave_emisor)
    if error_emisor:
        return error_emisor

    with CANDADO:
        print("\n=== FIRMA: Validacion de la firma y la llave del emisor ===")
        print("Firma correcta y llave del emisor confirmada")
        if paquete["sha512_cifrado"] in PAQUETES_RECIBIDOS:
            return "ALERTA: este paquete ya se habia recibido antes (repeticion). Rechazado."

        os.makedirs(CARPETA_RECIBIDOS, exist_ok=True)
        nombre = limpiar_nombre(paquete["nombre"])
        ruta_cifrado = os.path.join(CARPETA_RECIBIDOS, nombre + ".cifrado")
        ruta_descifrado = os.path.join(CARPETA_RECIBIDOS, nombre)

        try:
            resultado = procesar_paquete(
                paquete, mensaje_cifrado, password_cifrado, llave_privada, ruta_cifrado, ruta_descifrado
            )
        except Exception:
            borrar(ruta_cifrado)
            borrar(ruta_descifrado)
            return "ALERTA: no se pudo descifrar, comunicacion alterada. Mensaje borrado."

        if resultado.startswith("SISTEMA LISTO"):
            PAQUETES_RECIBIDOS.add(paquete["sha512_cifrado"])
        return resultado


TAMANO_MAXIMO_EN_CONSOLA = 10000


# [XTZ-32]
def procesar_paquete(paquete, mensaje_cifrado, password_cifrado, llave_privada, ruta_cifrado, ruta_descifrado):
    with open(ruta_cifrado, "wb") as archivo:
        archivo.write(mensaje_cifrado)
    print(f"Archivo cifrado guardado en: {ruta_cifrado}")

    print("\n=== PASO 9: Validacion BLAKE2 del password cifrado ===")
    if not cripto.hashes_iguales(cripto.hash_blake2(password_cifrado), paquete["blake2_password"]):
        borrar(ruta_cifrado)
        return "ALERTA: comunicacion alterada (BLAKE2 no coincide). Mensaje borrado."
    print("BLAKE2 correcto")

    print("\n=== PASO 10: Descifrar el password con la llave privada RSA ===")
    password = cripto.descifrar_rsa(llave_privada, password_cifrado)
    if len(password) != cripto.TAMANO_PASSWORD:
        borrar(ruta_cifrado)
        return "ALERTA: el password no tiene el tamano correcto. Mensaje borrado."
    print("Password descifrado")
    # [XTZ-33]

    print("\n=== PASO 11: Validacion SHA-512 del mensaje cifrado ===")
    with open(ruta_cifrado, "rb") as archivo:
        mensaje_cifrado = archivo.read()
    if not cripto.hashes_iguales(cripto.hash_sha512(mensaje_cifrado), paquete["sha512_cifrado"]):
        borrar(ruta_cifrado)
        return "ERROR: el mensaje cifrado fue alterado (SHA-512 no coincide). Mensaje borrado."
    print("SHA-512 correcto")

    print("\n=== PASO 12: Descifrar el mensaje con Camellia ===")
    mensaje = cripto.descifrar_camellia(password, mensaje_cifrado)
    with open(ruta_descifrado, "wb") as archivo:
        archivo.write(mensaje)
    borrar(ruta_cifrado)
    print(f"Mensaje descifrado guardado en: {ruta_descifrado}")
    print("Archivo cifrado eliminado")

    print("\n=== PASO 13: Validacion SHA-384 final ===")
    if not cripto.hashes_iguales(cripto.hash_sha384(mensaje), paquete["sha384_original"]):
        borrar(ruta_descifrado)
        return "VULNERACION: el mensaje no es el original (SHA-384 no coincide). Mensaje borrado."
    print("SHA-384 correcto")

    if paquete["nombre"] == "mensaje.txt":
        if len(mensaje) <= TAMANO_MAXIMO_EN_CONSOLA:
            print(f"Mensaje recibido: {red.texto_para_consola(mensaje)}")
        else:
            print("Mensaje recibido: es muy largo para mostrarlo, revisa el archivo")
    return f"SISTEMA LISTO: integridad confirmada. Archivo: {ruta_descifrado}"


# [XTZ-45]
MAXIMO_CONEXIONES = 5
MAXIMO_POR_IP = 2
CUPOS = threading.BoundedSemaphore(MAXIMO_CONEXIONES)
CANDADO = threading.Lock()
CONEXIONES_POR_IP = {}
CANDADO_IP = threading.Lock()


def tomar_cupo(ip):
    with CANDADO_IP:
        if CONEXIONES_POR_IP.get(ip, 0) >= MAXIMO_POR_IP:
            return f"ese equipo ya tiene {MAXIMO_POR_IP} conexiones abiertas"
        if not CUPOS.acquire(blocking=False):
            return f"hay {MAXIMO_CONEXIONES} conexiones abiertas"
        CONEXIONES_POR_IP[ip] = CONEXIONES_POR_IP.get(ip, 0) + 1
    return None


def soltar_cupo(ip):
    with CANDADO_IP:
        CONEXIONES_POR_IP[ip] -= 1
        if CONEXIONES_POR_IP[ip] == 0:
            del CONEXIONES_POR_IP[ip]
        CUPOS.release()


# [XTZ-34]
def atender(conexion, direccion, llave_privada, pem):
    conexion.settimeout(red.TIEMPO_LIMITE)
    datos = red.recibir_todo(conexion)
    if datos == b"PEDIR_LLAVE":
        conexion.sendall(pem)
        print(f"\n{direccion[0]} pidio la llave publica. Enviada.")
        return

    print(f"\nPaquete recibido de {direccion[0]}")
    resultado = recibir_paquete(datos, llave_privada)
    print(f"\n>>> {resultado}")
    conexion.sendall(resultado.encode("utf-8"))


def atender_en_hilo(conexion, direccion, llave_privada, pem):
    try:
        with conexion:
            atender(conexion, direccion, llave_privada, pem)
    except Exception as error:
        print(f"\nConexion de {direccion[0]} descartada: {error}")
    finally:
        soltar_cupo(direccion[0])


def main():
    print("========== HERMES - RECEPTOR ==========")
    llave_privada, llave_publica = cripto.generar_llaves_rsa()
    pem = cripto.llave_publica_a_pem(llave_publica)
    print("Llaves RSA de 2048 bits generadas")
    print(f"Huella de la llave publica: {cripto.huella_llave(pem)}")
    print(f"IP de este equipo: {red.obtener_mi_ip()}   Puerto: {red.PUERTO}")

    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as servidor:
        try:
            servidor.bind(("0.0.0.0", red.PUERTO))
        except OSError:
            print(f"No se pudo abrir el puerto {red.PUERTO}. Revisa que no haya otro receptor abierto.")
            return
        servidor.listen()
        servidor.settimeout(1)
        print("Esperando al emisor... (Ctrl+C para salir)")

        while True:
            try:
                conexion, direccion = servidor.accept()
            except TimeoutError:
                continue

            motivo = tomar_cupo(direccion[0])
            if motivo:
                print(f"\nConexion de {direccion[0]} rechazada: {motivo}")
                conexion.close()
                continue
            threading.Thread(
                target=atender_en_hilo, args=(conexion, direccion, llave_privada, pem), daemon=True
            ).start()


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nReceptor cerrado")
