import base64
import json
import os

import cripto
import red


# [XTZ-20]
def a_base64(datos):
    return base64.b64encode(datos).decode("ascii")


def cambiar_un_byte(texto_base64):
    datos = bytearray(base64.b64decode(texto_base64))
    datos[-1] ^= 1
    return a_base64(bytes(datos))


# [XTZ-21]
def conectar_con_receptor():
    print("\n=== PASO 1: Intercambio y red ===")
    ip = input("IP del receptor: ").strip()

    mac = red.obtener_mac(ip)
    if mac:
        print(f"MAC del receptor: {mac}")
    else:
        print("MAC del receptor: no encontrada (revisa que esten en la misma red)")

    pem = red.enviar_y_recibir(ip, b"PEDIR_LLAVE")
    llave_publica = cripto.pem_a_llave_publica(pem)
    print("Llave publica RSA recibida:")
    print(pem.decode("ascii"))
    return ip, llave_publica


# [XTZ-22]
def capturar_contenido(opcion):
    print("\n=== PASO 2: Captura de contenido ===")
    if opcion == "2":
        ruta = input("Ruta del archivo (puedes arrastrarlo aqui): ")
        ruta = ruta.strip().strip('"').strip("'")
        with open(ruta, "rb") as archivo:
            return os.path.basename(ruta), archivo.read()

    texto = input("Escribe el mensaje: ")
    return "mensaje.txt", texto.encode("utf-8")


# [XTZ-23]
def armar_paquete(nombre, datos, llave_publica):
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

    return {
        "nombre": nombre,
        "mensaje_cifrado": a_base64(mensaje_cifrado),
        "password_cifrado": a_base64(password_cifrado),
        "sha384_original": sha384_original,
        "sha512_cifrado": sha512_cifrado,
        "blake2_password": blake2_password,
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
        print("Opcion no valida, el paquete se envia sin alterar")


# [XTZ-25]
def main():
    print("========== HERMES - EMISOR ==========")
    try:
        ip, llave_publica = conectar_con_receptor()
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
            paquete = armar_paquete(nombre, datos, llave_publica)
            if opcion == "3":
                alterar_paquete(paquete)
            respuesta = red.enviar_y_recibir(ip, json.dumps(paquete).encode("utf-8"))
            print(f"\nRespuesta del receptor: {respuesta.decode('utf-8')}")
        except OSError as error:
            print(f"Error: {error}")


if __name__ == "__main__":
    main()
