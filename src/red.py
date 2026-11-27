import os
import re
import socket
import subprocess

# [XTZ-10]
PUERTO = 5000
TAMANO_BLOQUE = 65536


# [XTZ-11]
def recibir_todo(conexion):
    partes = []
    while True:
        bloque = conexion.recv(TAMANO_BLOQUE)
        if not bloque:
            break
        partes.append(bloque)
    return b"".join(partes)


# [XTZ-12]
def enviar_y_recibir(ip, datos):
    with socket.create_connection((ip, PUERTO), timeout=60) as conexion:
        conexion.sendall(datos)
        conexion.shutdown(socket.SHUT_WR)
        return recibir_todo(conexion)


# [XTZ-13]
def obtener_mac(ip):
    opcion_ping = "-n" if os.name == "nt" else "-c"
    subprocess.run(["ping", opcion_ping, "1", ip], capture_output=True)
    salida = subprocess.run(
        ["arp", "-a", ip], capture_output=True, text=True, errors="ignore"
    ).stdout
    encontrada = re.search(r"([0-9a-fA-F]{2}[:-]){5}[0-9a-fA-F]{2}", salida)
    if encontrada:
        return encontrada.group(0)
    return None


# [XTZ-14]
def obtener_mi_ip():
    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as prueba:
        try:
            prueba.connect(("8.8.8.8", 80))
            return prueba.getsockname()[0]
        except OSError:
            return socket.gethostbyname(socket.gethostname())
