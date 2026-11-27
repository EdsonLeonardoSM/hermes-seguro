import base64
import json
import os
import socket

import cripto
import red

# [XTZ-30]
CARPETA_RECIBIDOS = "recibidos"


def borrar(ruta):
    if os.path.exists(ruta):
        os.remove(ruta)


# [XTZ-31]
def recibir_paquete(datos, llave_privada):
    try:
        paquete = json.loads(datos)
        nombre = os.path.basename(paquete["nombre"])
    except (ValueError, KeyError):
        return "ALERTA: el paquete llego danado. Comunicacion alterada."

    os.makedirs(CARPETA_RECIBIDOS, exist_ok=True)
    ruta_cifrado = os.path.join(CARPETA_RECIBIDOS, nombre + ".cifrado")
    ruta_descifrado = os.path.join(CARPETA_RECIBIDOS, nombre)

    try:
        return procesar_paquete(paquete, llave_privada, ruta_cifrado, ruta_descifrado)
    except (ValueError, KeyError):
        borrar(ruta_cifrado)
        borrar(ruta_descifrado)
        return "ALERTA: no se pudo descifrar, comunicacion alterada. Mensaje borrado."


# [XTZ-32]
def procesar_paquete(paquete, llave_privada, ruta_cifrado, ruta_descifrado):
    with open(ruta_cifrado, "wb") as archivo:
        archivo.write(base64.b64decode(paquete["mensaje_cifrado"]))
    password_cifrado = base64.b64decode(paquete["password_cifrado"])
    print(f"Archivo cifrado guardado en: {ruta_cifrado}")

    print("\n=== PASO 9: Validacion BLAKE2 del password cifrado ===")
    if cripto.hash_blake2(password_cifrado) != paquete["blake2_password"]:
        borrar(ruta_cifrado)
        return "ALERTA: comunicacion alterada (BLAKE2 no coincide). Mensaje borrado."
    print("BLAKE2 correcto")

    print("\n=== PASO 10: Descifrar el password con la llave privada RSA ===")
    password = cripto.descifrar_rsa(llave_privada, password_cifrado)
    print("Password descifrado")
    # [XTZ-33]

    print("\n=== PASO 11: Validacion SHA-512 del mensaje cifrado ===")
    with open(ruta_cifrado, "rb") as archivo:
        mensaje_cifrado = archivo.read()
    if cripto.hash_sha512(mensaje_cifrado) != paquete["sha512_cifrado"]:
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
    if cripto.hash_sha384(mensaje) != paquete["sha384_original"]:
        borrar(ruta_descifrado)
        return "VULNERACION: el mensaje no es el original (SHA-384 no coincide). Mensaje borrado."
    print("SHA-384 correcto")

    if os.path.basename(ruta_descifrado) == "mensaje.txt":
        print(f"Mensaje recibido: {mensaje.decode('utf-8', errors='replace')}")
    return f"SISTEMA LISTO: integridad confirmada. Archivo: {ruta_descifrado}"


# [XTZ-34]
def main():
    print("========== HERMES - RECEPTOR ==========")
    llave_privada, llave_publica = cripto.generar_llaves_rsa()
    pem = cripto.llave_publica_a_pem(llave_publica)
    print("Llaves RSA de 2048 bits generadas")
    print(f"IP de este equipo: {red.obtener_mi_ip()}   Puerto: {red.PUERTO}")
    print("Esperando al emisor... (Ctrl+C para salir)")

    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as servidor:
        servidor.bind(("0.0.0.0", red.PUERTO))
        servidor.listen()
        servidor.settimeout(1)

        while True:
            try:
                conexion, direccion = servidor.accept()
            except TimeoutError:
                continue

            with conexion:
                datos = red.recibir_todo(conexion)
                if datos == b"PEDIR_LLAVE":
                    conexion.sendall(pem)
                    print(f"\n{direccion[0]} pidio la llave publica. Enviada.")
                else:
                    print(f"\nPaquete recibido de {direccion[0]}")
                    resultado = recibir_paquete(datos, llave_privada)
                    print(f"\n>>> {resultado}")
                    conexion.sendall(resultado.encode("utf-8"))


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nReceptor cerrado")
