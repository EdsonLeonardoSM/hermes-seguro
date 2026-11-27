<div align="center">

# Universidad Autónoma de Aguascalientes

## Ingeniería en Sistemas Computacionales

### Seguridad en Sistemas de Cómputo I

<br>

# Proyecto Final
# Hermes: sistema de comunicación segura entre dos equipos

<br>

**Docente:** Arturo Ocampo Silva

**Integrantes:**
Diana Ruth Gutiérrez Márquez
Alonso Herrera Benavides
Edson Leonardo Sánchez Montalvo

**Grupo:** 7.º A

Aguascalientes, Ags., 7 de diciembre de 2026

</div>

---

## Índice
1. [Introducción](#1-introducción)
2. [Objetivo](#2-objetivo)
3. [Desarrollo](#3-desarrollo)
   - 3.1 [Descripción general](#31-descripción-general)
   - 3.2 [Tecnologías utilizadas](#32-tecnologías-utilizadas)
   - 3.3 [Arquitectura](#33-arquitectura)
   - 3.4 [Emisor](#34-emisor)
   - 3.5 [Receptor y validación](#35-receptor-y-validación)
   - 3.6 [Formato del paquete](#36-formato-del-paquete)
   - 3.7 [Documentación segura](#37-documentación-segura)
   - 3.8 [Pruebas realizadas](#38-pruebas-realizadas)
   - 3.9 [Manual de uso](#39-manual-de-uso)
4. [Conclusiones](#4-conclusiones)
5. [Bibliografía](#5-bibliografía)

---

## 1. Introducción

> Cada integrante redacta su propia introducción (rúbrica: 5 puntos).

### 1.1 Introducción — Diana Ruth Gutiérrez Márquez
_Pendiente._

### 1.2 Introducción — Alonso Herrera Benavides
_Pendiente._

### 1.3 Introducción — Edson Leonardo Sánchez Montalvo
_Pendiente._

---

## 2. Objetivo

### Objetivo general
Desarrollar un sistema que permita enviar mensajes y archivos entre dos computadoras de una misma red de forma confidencial e íntegra. Para lograrlo se combinan cifrado simétrico (Camellia), cifrado asimétrico (RSA) y funciones hash (SHA-384, SHA-512 y BLAKE2), aplicando lo visto durante el curso.

### Objetivos específicos
- Identificar a la contraparte por su dirección IP y su dirección MAC, y obtener su llave pública RSA por la red.
- Proteger la confidencialidad del contenido cifrándolo con Camellia y proteger el password cifrándolo con RSA.
- Garantizar la integridad del mensaje original, del mensaje cifrado y del password cifrado mediante tres funciones hash diferentes.
- Detectar cualquier alteración en el receptor y eliminar el mensaje comprometido.
- Documentar el sistema sin exponer en el código fuente el funcionamiento de sus mecanismos de seguridad.

---

## 3. Desarrollo

### 3.1 Descripción general
Hermes está formado por dos programas de consola: el **emisor**, que prepara y envía el mensaje, y el **receptor**, que lo recibe, lo valida y lo descifra. Se ejecutan en dos computadoras conectadas a la misma red local.

El sistema usa **cifrado híbrido**:
- El cifrado simétrico (Camellia) es rápido, pero las dos partes necesitan el mismo password.
- El cifrado asimétrico (RSA) resuelve cómo compartir ese password sin enviarlo en claro.
- El mensaje se cifra con Camellia y solo el password (32 bytes) se cifra con RSA.

### 3.2 Tecnologías utilizadas
| Tecnología | Uso |
|---|---|
| Python 3.10+ | Lenguaje del sistema |
| `cryptography` (≥ 47.0) | Camellia, RSA, relleno PKCS7 y OAEP |
| `hashlib` (librería estándar) | SHA-384, SHA-512 y BLAKE2b |
| `socket` (librería estándar) | Comunicación TCP entre emisor y receptor (puerto 5000) |
| `subprocess` + comandos `ping` y `arp` | Captura de la dirección MAC de la contraparte |
| `json` y `base64` (librería estándar) | Empaquetado de los datos que viajan por la red |

En la versión actual de `cryptography`, Camellia está en el módulo `cryptography.hazmat.decrepit`. Desde la versión 47 se movió ahí, y por eso se pide esa versión como mínima.

### 3.3 Arquitectura
| Módulo | Responsabilidad |
|---|---|
| `src/cripto.py` | Funciones criptográficas: hashes, Camellia, RSA |
| `src/red.py` | Envío y recepción por sockets, captura de MAC e IP local |
| `src/emisor.py` | Pasos 1 a 6 de la rúbrica y modo prueba |
| `src/receptor.py` | Pasos 9 a 13 de la rúbrica |

```mermaid
sequenceDiagram
    participant E as Emisor
    participant R as Receptor
    R->>R: Genera llaves RSA 2048
    E->>E: Paso 1: IP y MAC del receptor
    E->>R: Paso 1: solicita llave pública
    R-->>E: Llave pública (PEM)
    E->>E: Pasos 2 a 6: captura, hashes y cifrado
    E->>R: Paquete cifrado
    R->>R: Pasos 9 a 13: validación y descifrado
    R-->>E: Resultado
```

Cada intercambio usa su propia conexión TCP: una para pedir la llave pública y otra para enviar el paquete. El receptor genera un par de llaves nuevo cada vez que se inicia; la llave privada solo existe en memoria y nunca se guarda en disco ni se envía.

### 3.4 Emisor

| Paso | Rúbrica | Implementación |
|---|---|---|
| 1 | Intercambio y red (8 pts) | Pide la IP del receptor. Hace un `ping` para que el sistema resuelva la dirección por ARP y lee la MAC con `arp -a <ip>`. Después solicita la llave pública RSA al receptor. `[XTZ-13]`, `[XTZ-21]` |
| 2 | Captura de contenido (5 pts) | Permite escribir un mensaje o indicar la ruta de un archivo de cualquier extensión; el archivo se lee en binario. `[XTZ-22]` |
| 3 | Hash del mensaje (5 pts) | SHA-384 del contenido original. `[XTZ-01]` |
| 4 | Cifrado simétrico (16 pts) | Se genera un password aleatorio de 256 bits. El mensaje se cifra con Camellia-256 en modo CBC con IV aleatorio y relleno PKCS7. El password se cifra con RSA-OAEP usando la llave pública recibida. `[XTZ-04]`, `[XTZ-05]`, `[XTZ-09]` |
| 5 | Hash del mensaje cifrado (5 pts) | SHA-512 del mensaje cifrado (incluye el IV). `[XTZ-02]` |
| 6 | Hash del password cifrado (5 pts) | BLAKE2b del password cifrado. `[XTZ-03]` |

El password nunca se muestra en pantalla ni viaja sin cifrar. Se genera uno nuevo en cada envío, así que dos envíos del mismo archivo producen resultados cifrados distintos.

**Modo prueba.** Para demostrar las validaciones del receptor, el emisor puede alterar el paquete antes de enviarlo `[XTZ-24]`:
- Alterar el password cifrado: falla la validación BLAKE2 (paso 9).
- Alterar el mensaje cifrado: falla la validación SHA-512 (paso 11).
- Alterar el hash SHA-384: falla la validación final (paso 13).

### 3.5 Receptor y validación
Al recibir el paquete, el receptor guarda el mensaje cifrado como archivo (`recibidos/<nombre>.cifrado`) y ejecuta los pasos en orden `[XTZ-32]`:

| Paso | Rúbrica | Implementación | Si falla |
|---|---|---|---|
| 9 | Validación BLAKE2 (5 pts) | Calcula el BLAKE2b del password cifrado recibido y lo compara con el enviado | "Comunicación alterada"; borra el archivo cifrado |
| 10 | Extracción (6 pts) | Descifra el password con la llave privada RSA | Alerta y borra |
| 11 | Validación SHA-512 (5 pts) | Lee el archivo cifrado y compara su SHA-512 | "Error"; borra el archivo cifrado |
| 12 | Descifrado (6 pts) | Descifra el mensaje con Camellia y el password obtenido con la llave privada; guarda el resultado y elimina el archivo cifrado | Alerta y borra |
| 13 | Validación SHA-384 final (5 pts) | Compara el SHA-384 del archivo descifrado con el del original | "Vulneración"; borra el archivo descifrado |

Si todo es correcto, el receptor muestra **"SISTEMA LISTO: integridad confirmada"**. Si el contenido es un mensaje de texto, lo muestra en pantalla. El resultado también se envía de regreso al emisor.

**Aclaración sobre el borrado del archivo cifrado `[XTZ-33]`.** La rúbrica indica que en el paso 10 se elimina el archivo cifrado. Sin embargo, el paso 11 necesita ese archivo para validar su SHA-512 y el paso 12 lo necesita para descifrar el mensaje. Por eso el equipo decidió **no borrarlo en el paso 10**: se elimina en cuanto deja de ser necesario, justo después de descifrar el mensaje (paso 12), o antes si alguna validación falla. La validación final SHA-384 se realiza sobre el archivo ya descifrado, como indicó el docente.

**Nombre del archivo.** El receptor solo conserva el nombre del archivo y descarta cualquier ruta (por ejemplo `..\..\archivo`), para que nadie pueda escribir fuera de la carpeta `recibidos`. `[XTZ-31]`

### 3.6 Formato del paquete
El paquete viaja como JSON. Los datos binarios van en base64:

| Campo | Contenido |
|---|---|
| `nombre` | Nombre del archivo (`mensaje.txt` si es texto) |
| `mensaje_cifrado` | IV + mensaje cifrado con Camellia (base64) |
| `password_cifrado` | Password cifrado con RSA (base64) |
| `sha384_original` | SHA-384 del mensaje original (hexadecimal) |
| `sha512_cifrado` | SHA-512 del mensaje cifrado (hexadecimal) |
| `blake2_password` | BLAKE2b del password cifrado (hexadecimal) |

### 3.7 Documentación segura
Para cumplir el punto 14 de la rúbrica, el código fuente **no contiene comentarios que expliquen el funcionamiento de la seguridad**. Cada bloque relevante tiene solo un identificador corto `[XTZ-XX]`, y su explicación vive en este documento y en `docs/XTZ-REFERENCIA.md`. Quien obtenga solo el código no recibe una guía de cómo están construidos los mecanismos de protección.

#### Tabla de identificadores
| ID | Módulo | Elemento | Descripción |
|---|---|---|---|
| XTZ-01 | cripto | `hash_sha384` | SHA-384 del mensaje original (pasos 3 y 13) |
| XTZ-02 | cripto | `hash_sha512` | SHA-512 del mensaje cifrado (pasos 5 y 11) |
| XTZ-03 | cripto | `hash_blake2` | BLAKE2b del password cifrado (pasos 6 y 9) |
| XTZ-04 | cripto | `generar_password` | Password aleatorio de 32 bytes por envío |
| XTZ-05 | cripto | `cifrar_camellia` | Camellia-256-CBC, IV aleatorio de 16 bytes al inicio, relleno PKCS7 |
| XTZ-06 | cripto | `descifrar_camellia` | Separa el IV, descifra y quita el relleno |
| XTZ-07 | cripto | `generar_llaves_rsa` | Par de llaves RSA de 2048 bits, exponente 65537 |
| XTZ-08 | cripto | `llave_publica_a_pem` / `pem_a_llave_publica` | Conversión de la llave pública a texto PEM y de regreso |
| XTZ-09 | cripto | `cifrar_rsa` / `descifrar_rsa` | RSA con relleno OAEP y SHA-256 |
| XTZ-10 | red | `PUERTO`, `TAMANO_BLOQUE` | Puerto 5000 y lectura en bloques de 64 KB |
| XTZ-11 | red | `recibir_todo` | Lee hasta que el otro lado termina de enviar |
| XTZ-12 | red | `enviar_y_recibir` | Una conexión por intercambio: envía, cierra escritura y espera respuesta |
| XTZ-13 | red | `obtener_mac` | `ping` + `arp -a` para obtener la MAC de la contraparte |
| XTZ-14 | red | `obtener_mi_ip` | IP local del receptor para mostrarla en pantalla |
| XTZ-20 | emisor | `a_base64` / `cambiar_un_byte` | Conversión a base64 y alteración de un bit (modo prueba) |
| XTZ-21 | emisor | `conectar_con_receptor` | Paso 1 |
| XTZ-22 | emisor | `capturar_contenido` | Paso 2 |
| XTZ-23 | emisor | `armar_paquete` | Pasos 3 a 6 |
| XTZ-24 | emisor | `alterar_paquete` | Modo prueba |
| XTZ-25 | emisor | `main` | Menú del emisor |
| XTZ-30 | receptor | `CARPETA_RECIBIDOS`, `borrar` | Carpeta de recepción y eliminación de archivos |
| XTZ-31 | receptor | `recibir_paquete` | Lectura del JSON, limpieza del nombre y manejo de errores de descifrado |
| XTZ-32 | receptor | `procesar_paquete` | Pasos 9 a 13 |
| XTZ-33 | receptor | comentario del paso 10 | Borrado pospuesto del archivo cifrado (ver 3.5) |
| XTZ-34 | receptor | `main` | Generación de llaves y atención de conexiones |

### 3.8 Pruebas realizadas

**Pruebas en una sola computadora** (26 de noviembre de 2026):

| Prueba | Resultado esperado | Resultado |
|---|---|---|
| Mensaje de texto con acentos y ñ | Sistema listo | Correcto |
| Archivo binario de 1 MB | Sistema listo | Correcto |
| Archivo vacío | Sistema listo | Correcto |
| Archivo de 100 MB | Sistema listo | Correcto (3.5 s) |
| Envío por red local (localhost) | Sistema listo | Correcto |
| Password cifrado alterado | Falla BLAKE2, mensaje borrado | Correcto |
| Mensaje cifrado alterado | Falla SHA-512, mensaje borrado | Correcto |
| Hash SHA-384 alterado | Vulneración, mensaje borrado | Correcto |
| Paquete con datos basura | Alerta de paquete dañado | Correcto |
| Nombre de archivo con ruta `..\..\` | Se guarda solo dentro de `recibidos` | Correcto |
| Captura de MAC (contra el router de la red) | Muestra la MAC | Correcto |

**Prueba con dos computadoras** en la misma red: el envío funcionó correctamente.

### 3.9 Manual de uso
1. Instalar dependencias: `pip install -r requirements.txt`
2. En la computadora receptora: `python src\receptor.py`. Anotar la IP que muestra. Si aparece el aviso del firewall de Windows, permitir el acceso en redes privadas.
3. En la computadora emisora: `python src\emisor.py` y escribir la IP del receptor.
4. Elegir en el menú: `1` mensaje, `2` archivo, `3` modo prueba.
5. Los archivos recibidos quedan en la carpeta `recibidos`.

---

## 4. Conclusiones

> Cada integrante redacta su propia conclusión explicando cómo establecer medidas de seguridad basadas en cada una de las vulnerabilidades estudiadas (rúbrica: 8 puntos).

### 4.1 Conclusión — Diana Ruth Gutiérrez Márquez
_Pendiente._

### 4.2 Conclusión — Alonso Herrera Benavides
_Pendiente._

### 4.3 Conclusión — Edson Leonardo Sánchez Montalvo
_Pendiente._

---

## 5. Bibliografía

Matsui, M., Nakajima, J., & Moriai, S. (2004). *A description of the Camellia encryption algorithm* (RFC 3713). Internet Engineering Task Force. https://www.rfc-editor.org/rfc/rfc3713

Moriarty, K., Kaliski, B., Jonsson, J., & Rusch, A. (2016). *PKCS #1: RSA cryptography specifications version 2.2* (RFC 8017). Internet Engineering Task Force. https://www.rfc-editor.org/rfc/rfc8017

National Institute of Standards and Technology. (2015). *Secure Hash Standard (SHS)* (FIPS PUB 180-4). https://doi.org/10.6028/NIST.FIPS.180-4

Saarinen, M.-J., & Aumasson, J.-P. (2015). *The BLAKE2 cryptographic hash and message authentication code (MAC)* (RFC 7693). Internet Engineering Task Force. https://www.rfc-editor.org/rfc/rfc7693

Plummer, D. C. (1982). *An Ethernet address resolution protocol* (RFC 826). Internet Engineering Task Force. https://www.rfc-editor.org/rfc/rfc826

Stallings, W. (2017). *Cryptography and network security: Principles and practice* (7th ed.). Pearson.

Python Cryptographic Authority. (s. f.). *cryptography* [Documentación]. Recuperado el 26 de noviembre de 2026, de https://cryptography.io/

Python Software Foundation. (s. f.). *hashlib — Secure hashes and message digests*. Recuperado el 26 de noviembre de 2026, de https://docs.python.org/3/library/hashlib.html

Python Software Foundation. (s. f.). *socket — Low-level networking interface*. Recuperado el 26 de noviembre de 2026, de https://docs.python.org/3/library/socket.html
