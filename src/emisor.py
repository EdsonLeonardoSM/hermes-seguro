import base64
import json
import os

import cripto
import red

# [XTZ-26]
TAMANO_MAXIMO_ARCHIVO = 100 * 1024 * 1024


def pedir_ip():
    while True:
        ip = input("IP del receptor: ").strip()
        if red.es_ip_valida(ip):
            return ip
        print("IP no valida. Ejemplo: 192.168.1.10")


def preguntar_si(pregunta):
    return input(f"{pregunta} (s/n): ").strip().lower() == "s"


# [XTZ-20]
def a_base64(datos):
    return base64.b64encode(datos).decode("ascii")


def cambiar_un_byte(texto_base64):
    datos = bytearray(base64.b64decode(texto_base64))
    datos[-1] ^= 1
    return a_base64(bytes(datos))


# [XTZ-27]
def pedir_llave(ip):
    pem = red.enviar_y_recibir(ip, b"PEDIR_LLAVE")
    llave_publica = cripto.pem_a_llave_publica(pem)
    return pem, llave_publica


def confirmar_huella(pem):
    print(f"Huella de la llave publica: {cripto.huella_llave(pem)}")
    return preguntar_si("¿Es igual a la huella que muestra el receptor?")


# [XTZ-21]
def conectar_con_receptor():
    print("\n=== PASO 1: Intercambio y red ===")
    ip = pedir_ip()

    mac = red.obtener_mac(ip)
    if mac:
        print(f"MAC del receptor: {mac}")
    else:
        print("MAC del receptor: no encontrada (revisa que esten en la misma red)")

    pem, llave_publica = pedir_llave(ip)
    print("Llave publica RSA recibida:")
    print(red.texto_para_consola(pem))
    if not confirmar_huella(pem):
        raise ValueError("la huella no coincide, la llave no es del receptor")
    return ip, mac, pem


# [XTZ-28]
def revisar_receptor(ip, mac, pem):
    mac_actual = red.obtener_mac(ip)
    if mac and not mac_actual:
        print("\nAVISO: no se pudo revisar la MAC del receptor")
        if not preguntar_si("¿Enviar de todos modos?"):
            raise ValueError("envio cancelado, no se pudo revisar la MAC")
    elif mac and mac_actual != mac:
        raise ValueError(f"la MAC del receptor cambio ({mac} -> {mac_actual}), posible suplantacion")

    pem_actual, llave_publica = pedir_llave(ip)
    if pem_actual != pem:
        print("\nAVISO: la llave del receptor cambio (¿se reinicio el receptor?)")
        if not confirmar_huella(pem_actual):
            raise ValueError("la huella no coincide, envio cancelado")
    return pem_actual, llave_publica


# [XTZ-22]
def capturar_contenido(opcion):
    print("\n=== PASO 2: Captura de contenido ===")
    if opcion == "2":
        ruta = input("Ruta del archivo (puedes arrastrarlo aqui): ")
        ruta = ruta.strip().strip('"').strip("'")
        if not os.path.isfile(ruta):
            raise ValueError("el archivo no existe o no es un archivo")
        if os.path.getsize(ruta) > TAMANO_MAXIMO_ARCHIVO:
            raise ValueError("el archivo pesa mas de 100 MB")
        with open(ruta, "rb") as archivo:
            return os.path.basename(ruta), archivo.read()

    texto = input("Escribe el mensaje: ")
    if not texto.strip():
        raise ValueError("el mensaje esta vacio")
    return "mensaje.txt", texto.encode("utf-8")


# [XTZ-23]
def armar_paquete(nombre, datos, llave_publica, llave_privada_emisor, pem_emisor):
    print("\n=== PASO 3: Hash SHA-384 del mensaje original ===")
    sha384_original = cripto.hash_sha384(datos)
    print(sha384_original)

    print("\n=== PASO 4: Cifrado Camellia y password cifrado con RSA ===")
    password = cripto.generar_password()
    mensaje_cifrado = cripto.cifrar_camellia(password, datos)
    password_cifrado = cripto.cifrar_rsa(llave_publica, password)
    print(f"Mensaje cifrado con Camellia: {len(mensaje_cifrado)} bytes")
    print(f"Password cifrado con RSA: {len(password_cifrado)} bytes")

    print("\n=== PASO 5: Hash SHA-512 del mensaje cifrado ===")
    sha512_cifrado = cripto.hash_sha512(mensaje_cifrado)
    print(sha512_cifrado)

    print("\n=== PASO 6: Hash BLAKE2 del password cifrado ===")
    blake2_password = cripto.hash_blake2(password_cifrado)
    print(blake2_password)

    # [XTZ-43]
    print("\n=== FIRMA: Firma RSA-PSS del emisor ===")
    firma = cripto.firmar(
        llave_privada_emisor, cripto.texto_firmado(nombre, sha512_cifrado, blake2_password)
    )
    print(f"Firma: {len(firma)} bytes")

    return {
        "nombre": nombre,
        "mensaje_cifrado": a_base64(mensaje_cifrado),
        "password_cifrado": a_base64(password_cifrado),
        "sha384_original": sha384_original,
        "sha512_cifrado": sha512_cifrado,
        "blake2_password": blake2_password,
        "llave_emisor": pem_emisor.decode("ascii"),
        "firma": a_base64(firma),
    }


# [XTZ-24]
def alterar_paquete(paquete):
    print("\n=== MODO PRUEBA: que parte del paquete se altera ===")
    print("1. Password cifrado  (debe fallar BLAKE2 en el paso 9)")
    print("2. Mensaje cifrado   (debe fallar SHA-512 en el paso 11)")
    print("3. Hash SHA-384      (debe fallar SHA-384 en el paso 13)")
    opcion = input("Opcion: ").strip()

    if opcion == "1":
        paquete["password_cifrado"] = cambiar_un_byte(paquete["password_cifrado"])
    elif opcion == "2":
        paquete["mensaje_cifrado"] = cambiar_un_byte(paquete["mensaje_cifrado"])
    elif opcion == "3":
        paquete["sha384_original"] = cripto.hash_sha384(b"mensaje falso")
    else:
        raise ValueError("opcion de modo prueba no valida, envio cancelado")


# [XTZ-25]
def main():
    print("========== HERMES - EMISOR ==========")
    llave_privada_emisor, llave_publica_emisor = cripto.generar_llaves_rsa()
    pem_emisor = cripto.llave_publica_a_pem(llave_publica_emisor)
    print("Llaves RSA del emisor generadas (para firmar)")
    print(f"Huella de la llave del emisor: {cripto.huella_llave(pem_emisor)}")
    print("El receptor la pedira confirmar en el primer envio")

    try:
        ip, mac, pem = conectar_con_receptor()
    except (OSError, ValueError) as error:
        print(f"No se pudo conectar con el receptor: {error}")
        return

    while True:
        print("\n1. Enviar mensaje de texto")
        print("2. Enviar archivo")
        print("3. Modo prueba (enviar paquete alterado)")
        print("0. Salir")
        opcion = input("Opcion: ").strip()

        if opcion == "0":
            break
        if opcion not in ("1", "2", "3"):
            print("Opcion no valida")
            continue

        try:
            nombre, datos = capturar_contenido(opcion)
            pem, llave_publica = revisar_receptor(ip, mac, pem)
            paquete = armar_paquete(nombre, datos, llave_publica, llave_privada_emisor, pem_emisor)
            if opcion == "3":
                alterar_paquete(paquete)
            respuesta = red.enviar_y_recibir(ip, json.dumps(paquete).encode("utf-8"))
            if respuesta:
                print(f"\nRespuesta del receptor: {red.texto_para_consola(respuesta[:1000])}")
            else:
                print("\nEl receptor no respondio (rechazo la conexion)")
        except (OSError, ValueError) as error:
            print(f"Error: {error}")


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\nEmisor cerrado")
