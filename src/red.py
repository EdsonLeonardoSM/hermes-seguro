import ipaddress
import os
import re
import socket
import subprocess
import time

# [XTZ-10]
PUERTO = 5000
TAMANO_BLOQUE = 65536
TAMANO_MAXIMO = 150 * 1024 * 1024
TIEMPO_LIMITE = 30
TIEMPO_MAXIMO_CONEXION = 900
TIEMPO_ESPERA_RESPUESTA = 120


# [XTZ-11]
def recibir_todo(conexion):
    partes = []
    total = 0
    hora_limite = time.monotonic() + TIEMPO_MAXIMO_CONEXION
    while True:
        bloque = conexion.recv(TAMANO_BLOQUE)
        if not bloque:
            break
        total += len(bloque)
        if total > TAMANO_MAXIMO:
            raise ValueError("los datos superan el tamano maximo permitido")
        if time.monotonic() > hora_limite:
            raise TimeoutError("la conexion tardo demasiado")
        partes.append(bloque)
    return b"".join(partes)


# [XTZ-12]
def enviar_y_recibir(ip, datos):
    with socket.create_connection((ip, PUERTO), timeout=TIEMPO_ESPERA_RESPUESTA) as conexion:
        conexion.sendall(datos)
        conexion.shutdown(socket.SHUT_WR)
        return recibir_todo(conexion)


# [XTZ-13]
def obtener_mac(ip):
    opcion_ping = "-n" if os.name == "nt" else "-c"
    try:
        subprocess.run(["ping", opcion_ping, "1", ip], capture_output=True, timeout=5)
        salida = subprocess.run(
            ["arp", "-a", ip], capture_output=True, text=True, errors="ignore", timeout=5
        ).stdout
    except (OSError, subprocess.TimeoutExpired):
        return None
    encontrada = re.search(r"([0-9a-fA-F]{2}[:-]){5}[0-9a-fA-F]{2}", salida)
    if encontrada:
        return encontrada.group(0).lower().replace(":", "-")
    return None


# [XTZ-14]
def obtener_mi_ip():
    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as prueba:
        try:
            prueba.connect(("8.8.8.8", 80))
            return prueba.getsockname()[0]
        except OSError:
            pass
    try:
        return socket.gethostbyname(socket.gethostname())
    except OSError:
        return "127.0.0.1"


# [XTZ-15]
def es_ip_valida(texto):
    try:
        ipaddress.IPv4Address(texto)
        return True
    except ValueError:
        return False


# [XTZ-16]
def texto_para_consola(datos):
    texto = datos.decode("utf-8", errors="replace").replace("\r\n", "\n")
    return "".join(c if c.isprintable() or c in "\n\t" else "?" for c in texto)
