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
   - 3.8 [Validaciones de seguridad](#38-validaciones-de-seguridad)
   - 3.9 [Pruebas realizadas](#39-pruebas-realizadas)
   - 3.10 [Manual de uso](#310-manual-de-uso)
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

Cada intercambio usa su propia conexión TCP: una para pedir la llave pública y otra para enviar el paquete. El receptor genera un par de llaves nuevo cada vez que se inicia; la llave privada solo existe en memoria y nunca se guarda en disco ni se envía. Al iniciar, el receptor muestra la **huella** de su llave pública para que el emisor la compare. Antes de cada envío, el emisor vuelve a pedir la llave, así que reiniciar el receptor no rompe la comunicación.

### 3.4 Emisor

| Paso | Rúbrica | Implementación |
|---|---|---|
| 1 | Intercambio y red (8 pts) | Pide la IP del receptor y la vuelve a pedir si no es una IPv4 válida. Hace un `ping` para que el sistema resuelva la dirección por ARP y lee la MAC con `arp -a <ip>`. Después solicita la llave pública RSA al receptor, revisa que sea RSA de al menos 2048 bits y pide confirmar que su huella es igual a la que muestra el receptor. `[XTZ-13]`, `[XTZ-15]`, `[XTZ-21]`, `[XTZ-27]` |
| 2 | Captura de contenido (5 pts) | Permite escribir un mensaje (no vacío) o indicar la ruta de un archivo de cualquier extensión (debe existir y pesar máximo 100 MB); el archivo se lee en binario. `[XTZ-22]` |
| 3 | Hash del mensaje (5 pts) | SHA-384 del contenido original. `[XTZ-01]` |
| 4 | Cifrado simétrico (16 pts) | Se genera un password aleatorio de 256 bits. El mensaje se cifra con Camellia-256 en modo CBC con IV aleatorio y relleno PKCS7. El password se cifra con RSA-OAEP usando la llave pública recibida. `[XTZ-04]`, `[XTZ-05]`, `[XTZ-09]` |
| 5 | Hash del mensaje cifrado (5 pts) | SHA-512 del mensaje cifrado (incluye el IV). `[XTZ-02]` |
| 6 | Hash del password cifrado (5 pts) | BLAKE2b del password cifrado. `[XTZ-03]` |

El password nunca se muestra en pantalla ni viaja sin cifrar. Se genera uno nuevo en cada envío, así que dos envíos del mismo archivo producen resultados cifrados distintos.

**Revisión antes de cada envío `[XTZ-28]`.** El emisor vuelve a leer la MAC del receptor y la compara con la del paso 1; si cambió, cancela el envío porque alguien podría estar suplantando al receptor. También vuelve a pedir la llave pública; si cambió (por ejemplo, porque se reinició el receptor), pide confirmar la huella nueva.

**Modo prueba.** Para demostrar las validaciones del receptor, el emisor puede alterar el paquete antes de enviarlo `[XTZ-24]`:
- Alterar el password cifrado: falla la validación BLAKE2 (paso 9).
- Alterar el mensaje cifrado: falla la validación SHA-512 (paso 11).
- Alterar el hash SHA-384: falla la validación final (paso 13).

### 3.5 Receptor y validación
Al recibir el paquete, el receptor primero revisa su formato (sección 3.8). Si es correcto, guarda el mensaje cifrado como archivo (`recibidos/<fecha>_<nombre>.cifrado`) y ejecuta los pasos en orden `[XTZ-32]`:

| Paso | Rúbrica | Implementación | Si falla |
|---|---|---|---|
| 9 | Validación BLAKE2 (5 pts) | Calcula el BLAKE2b del password cifrado recibido y lo compara con el enviado | "Comunicación alterada"; borra el archivo cifrado |
| 10 | Extracción (6 pts) | Descifra el password con la llave privada RSA y revisa que mida 32 bytes | Alerta y borra |
| 11 | Validación SHA-512 (5 pts) | Lee el archivo cifrado y compara su SHA-512 | "Error"; borra el archivo cifrado |
| 12 | Descifrado (6 pts) | Descifra el mensaje con Camellia y el password obtenido con la llave privada; guarda el resultado y elimina el archivo cifrado | Alerta y borra |
| 13 | Validación SHA-384 final (5 pts) | Compara el SHA-384 del archivo descifrado con el del original | "Vulneración"; borra el archivo descifrado |

Si todo es correcto, el receptor muestra **"SISTEMA LISTO: integridad confirmada"**. Si el contenido es un mensaje de texto, lo muestra en pantalla. El resultado también se envía de regreso al emisor.

**Aclaración sobre el borrado del archivo cifrado `[XTZ-33]`.** La rúbrica indica que en el paso 10 se elimina el archivo cifrado. Sin embargo, el paso 11 necesita ese archivo para validar su SHA-512 y el paso 12 lo necesita para descifrar el mensaje. Por eso el equipo decidió **no borrarlo en el paso 10**: se elimina en cuanto deja de ser necesario, justo después de descifrar el mensaje (paso 12), o antes si alguna validación falla. La validación final SHA-384 se realiza sobre el archivo ya descifrado, como indicó el docente.

**Nombre del archivo.** El receptor solo conserva el nombre del archivo y descarta cualquier ruta (por ejemplo `..\..\archivo`), cambia por `_` los caracteres no permitidos y le agrega fecha y hora al inicio (`20261201-170534-872762_foto.png`). Así nadie puede escribir fuera de la carpeta `recibidos` ni sobrescribir un archivo recibido antes. `[XTZ-36]`

Las comparaciones de hashes se hacen con `hmac.compare_digest` `[XTZ-40]`, que tarda lo mismo sin importar en qué carácter difieren los hashes.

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
| XTZ-04 | cripto | `TAMANO_PASSWORD`, `generar_password` | Password aleatorio de 32 bytes por envío |
| XTZ-05 | cripto | `cifrar_camellia` | Camellia-256-CBC, IV aleatorio de 16 bytes al inicio, relleno PKCS7 |
| XTZ-06 | cripto | `descifrar_camellia` | Separa el IV, descifra y quita el relleno |
| XTZ-07 | cripto | `generar_llaves_rsa` | Par de llaves RSA de 2048 bits, exponente 65537 |
| XTZ-08 | cripto | `llave_publica_a_pem` / `pem_a_llave_publica` | Conversión de la llave pública a texto PEM y de regreso; rechaza llaves que no sean RSA de 2048 bits o más |
| XTZ-09 | cripto | `cifrar_rsa` / `descifrar_rsa` | RSA con relleno OAEP y SHA-256 |
| XTZ-40 | cripto | `hashes_iguales` | Comparación de hashes en tiempo constante |
| XTZ-41 | cripto | `huella_llave` | Huella corta de la llave pública para compararla en las dos pantallas |
| XTZ-10 | red | `PUERTO`, `TAMANO_BLOQUE`, `TAMANO_MAXIMO`, `TIEMPO_LIMITE`, `TIEMPO_MAXIMO_CONEXION` | Puerto 5000, bloques de 64 KB, máximo 150 MB, 30 s de espera sin datos y 5 minutos por conexión |
| XTZ-11 | red | `recibir_todo` | Lee hasta que el otro lado termina de enviar, sin pasar del tamaño ni del tiempo máximo |
| XTZ-12 | red | `enviar_y_recibir` | Una conexión por intercambio: envía, cierra escritura y espera respuesta |
| XTZ-13 | red | `obtener_mac` | `ping` + `arp -a` para obtener la MAC de la contraparte |
| XTZ-14 | red | `obtener_mi_ip` | IP local del receptor para mostrarla en pantalla |
| XTZ-15 | red | `es_ip_valida` | Validación de la IP escrita por el usuario |
| XTZ-20 | emisor | `a_base64` / `cambiar_un_byte` | Conversión a base64 y alteración de un bit (modo prueba) |
| XTZ-21 | emisor | `conectar_con_receptor` | Paso 1 |
| XTZ-22 | emisor | `capturar_contenido` | Paso 2 |
| XTZ-23 | emisor | `armar_paquete` | Pasos 3 a 6 |
| XTZ-24 | emisor | `alterar_paquete` | Modo prueba |
| XTZ-25 | emisor | `main` | Menú del emisor |
| XTZ-26 | emisor | `TAMANO_MAXIMO_ARCHIVO`, `pedir_ip`, `preguntar_si` | Límite de archivo y preguntas validadas al usuario |
| XTZ-27 | emisor | `pedir_llave` / `confirmar_huella` | Petición, validación y confirmación de la llave pública |
| XTZ-28 | emisor | `revisar_receptor` | Revisión de MAC y llave antes de cada envío |
| XTZ-30 | receptor | `CARPETA_RECIBIDOS`, `borrar` | Carpeta de recepción y eliminación de archivos |
| XTZ-31 | receptor | `recibir_paquete` | Validación, revisión de repetición y manejo de errores de descifrado |
| XTZ-32 | receptor | `procesar_paquete` | Pasos 9 a 13 |
| XTZ-33 | receptor | comentario del paso 10 | Borrado pospuesto del archivo cifrado (ver 3.5) |
| XTZ-34 | receptor | `atender` / `main` | Generación de llaves y atención de conexiones sin que el receptor se cierre |
| XTZ-35 | receptor | `leer_paquete` | Validación del formato del paquete |
| XTZ-36 | receptor | `limpiar_nombre` | Nombre de archivo seguro y único |
| XTZ-37 | receptor | `PAQUETES_RECIBIDOS` | Protección contra repetición de paquetes |

### 3.8 Validaciones de seguridad
Además de los pasos de la rúbrica, el sistema valida toda la información que recibe, ya sea del usuario o de la red. La regla es: **nada se usa sin revisarlo primero, y ningún error cierra el programa.**

**Receptor**

| Amenaza | Validación | ID |
|---|---|---|
| Paquete que no es JSON, le faltan o sobran campos, o trae números en vez de texto | Se revisa el formato completo antes de guardar nada; si falla, se rechaza con alerta | `[XTZ-35]` |
| Hashes falsos o mal formados | Cada hash debe ser hexadecimal con su largo exacto (96 para SHA-384, 128 para SHA-512 y BLAKE2) | `[XTZ-35]` |
| Datos cifrados que no son base64 | Se decodifican en modo estricto (`validate=True`) | `[XTZ-35]` |
| Nombre de archivo malicioso (`..`, rutas, `?`, `CON`, vacío) | Se limpia el nombre y se le agrega fecha y hora | `[XTZ-36]` |
| Repetición de un paquete capturado (replay) | Se guarda el SHA-512 de cada paquete aceptado y se rechazan los repetidos | `[XTZ-37]` |
| Password de un tamaño distinto al esperado | Después de descifrarlo, debe medir 32 bytes | `[XTZ-32]` |
| Ataque de tiempo al comparar hashes | Comparación en tiempo constante | `[XTZ-40]` |
| Conexión que no envía nada (congela al receptor) | Cada conexión tiene 30 s máximo de espera sin datos | `[XTZ-10]`, `[XTZ-34]` |
| Conexión que manda un byte cada pocos segundos para no soltarse nunca | Cada conexión dura máximo 5 minutos en total | `[XTZ-10]`, `[XTZ-11]` |
| Envío gigante para llenar la memoria | Máximo 150 MB por conexión | `[XTZ-11]` |
| Conexión cortada a medio envío o cualquier error inesperado | Se descarta esa conexión y el receptor sigue escuchando | `[XTZ-34]` |
| Puerto ocupado por otro programa | Mensaje claro en vez de error | `[XTZ-34]` |

**Emisor**

| Amenaza | Validación | ID |
|---|---|---|
| IP mal escrita | Se vuelve a pedir hasta que sea una IPv4 válida | `[XTZ-15]`, `[XTZ-26]` |
| Llave pública falsa o débil | Debe ser RSA de 2048 bits o más | `[XTZ-08]` |
| Hombre en medio (alguien entrega su propia llave) | El usuario compara la huella de la llave con la que muestra el receptor | `[XTZ-27]`, `[XTZ-41]` |
| Suplantación por ARP spoofing | Antes de cada envío se compara la MAC con la del paso 1 | `[XTZ-28]` |
| Reinicio del receptor (llaves nuevas) | Se pide la llave antes de cada envío y se confirma la huella nueva | `[XTZ-28]` |
| Mensaje vacío, archivo inexistente o de más de 100 MB | Se rechaza y se regresa al menú | `[XTZ-22]` |
| Opción no válida en el menú o en el modo prueba | Se avisa y no se envía nada | `[XTZ-24]`, `[XTZ-25]` |
| `ping` o `arp` que no responden | 5 segundos máximo por comando | `[XTZ-13]` |
| Receptor falso que responde con datos gigantes o muy lentos | Las mismas reglas de 150 MB y 5 minutos se aplican a lo que recibe el emisor | `[XTZ-11]` |

**Límites conocidos.** Los hashes comprueban **integridad**, no **autenticidad**: alguien que conozca la llave pública del receptor puede armar un paquete propio con hashes correctos. Para evitarlo haría falta firma digital del emisor, que no forma parte de la rúbrica. La comparación de la huella reduce el riesgo de que un tercero se haga pasar por el receptor. Además, el receptor atiende una conexión a la vez: cada conexión lenta se corta (30 s sin datos o 5 minutos en total), pero un atacante que las repite sin parar puede mantenerlo ocupado (negación de servicio). Eso se controla con un firewall, fuera del programa.

### 3.9 Pruebas realizadas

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

**Pruebas de validaciones** en una sola computadora (1 de diciembre de 2026), mandando paquetes manipulados directo al receptor:

| Prueba | Resultado esperado | Resultado |
|---|---|---|
| Paquete válido y luego el mismo paquete otra vez | El segundo se rechaza por repetición | Correcto |
| JSON que es lista, texto basura, bytes no UTF-8, JSON anidado 100 000 niveles | Paquete rechazado, el receptor sigue funcionando | Correcto |
| Campo `nombre` numérico, campo faltante, campo extra | Paquete rechazado | Correcto |
| Hash que no es hexadecimal, datos que no son base64 | Paquete rechazado | Correcto |
| Mensaje cifrado vacío, password cifrado de 10 bytes | No se pudo descifrar, mensaje borrado | Correcto |
| Password válido de 16 bytes en vez de 32 | Alerta de tamaño, mensaje borrado | Correcto |
| Nombres `""`, `..`, `a?b.txt`, `..\..\evil.txt`, `CON`, `a:b.txt` | Se guardan dentro de `recibidos` con nombre limpio | Correcto |
| Conexión que no envía nada | Se descarta por tiempo y el receptor atiende la siguiente | Correcto |
| Conexión cortada a medio envío | Se descarta y el receptor sigue funcionando | Correcto |
| Segundo receptor con el puerto ocupado | Mensaje "No se pudo abrir el puerto 5000" | Correcto |
| Llave pública de 1024 bits o PEM basura en el emisor | Llave rechazada | Correcto |
| IP `999.1.1.1`, `abc`, vacía | Se vuelve a pedir | Correcto |
| Huella no confirmada (`n`) | El emisor no continúa | Correcto |
| Mensaje vacío, archivo inexistente, opción no válida | Error y regreso al menú | Correcto |
| Reiniciar el receptor con el emisor abierto | Aviso de llave nueva; con la huella confirmada, envío correcto | Correcto |
| Archivo binario de 300 KB | Llega idéntico al original | Correcto |
| Las 3 alteraciones del modo prueba | Cada una detectada en su paso | Correcto |

**Pruebas en red virtual con Docker** (1 de diciembre de 2026). Se armó una red de contenedores con Python 3.10 (la versión mínima): un receptor, un emisor, un equipo atacante y ocho receptores falsos, cada uno con su propia IP y MAC. Se usó el código real de `src/` sin cambios, y los tiempos límite se probaron con su valor real. Resultado: todas las pruebas pasaron.

| Prueba | Resultado esperado | Resultado |
|---|---|---|
| 51 paquetes manipulados (formato, hashes, base64, cifrado, password, nombres de archivo) | Cada uno rechazado con su alerta, o guardado con nombre limpio dentro de `recibidos` | Correcto |
| Búsqueda de archivos escritos fuera de `recibidos` | Ninguno | Correcto |
| 50 conexiones al mismo tiempo, escaneo de puertos y conexión cortada con RST | El receptor responde a todas y sigue funcionando | Correcto |
| Conexión que no envía nada | Se suelta a los 30.0 s | Correcto |
| Conexión que manda un byte cada 20 s | Se corta al pasar los 5 minutos; el receptor sigue funcionando | Correcto |
| Envío de 150 MB + 1 byte / exactamente 150 MB | El primero se corta; el segundo se lee y se rechaza | Correcto |
| MAC del receptor capturada por el emisor | `02-42-ac-1e-00-0a` (la MAC real del contenedor) | Correcto |
| Huella vista en el emisor | Igual a la del receptor | Correcto |
| Otro equipo toma la IP del receptor con otra MAC (ARP spoofing) | El emisor detecta el cambio de MAC y cancela | Correcto |
| Texto con acentos, ñ y emoji; texto de 500 000 caracteres | Sistema listo, texto idéntico | Correcto |
| Archivos de 1 MB, vacío, con ñ en el nombre y de exactamente 100 MB | Llegan idénticos (SHA-256 igual) | Correcto |
| Archivo de 100 MB + 1 byte, carpeta, archivo inexistente, archivo sin permiso | Error y regreso al menú | Correcto |
| 7 IPs inválidas, IP sin receptor, IP sin equipo, IP fuera de la red | Se vuelve a pedir o "No se pudo conectar" | Correcto |
| Receptores falsos: llave de 1024 bits, llave que no es RSA, basura, vacío, 200 MB, goteo, sin respuesta, respuesta binaria | Llave rechazada, corte por tamaño o tiempo, o error; el emisor no se cae | Correcto |
| Programa receptor cerrado y reabierto / laptop receptora apagada y prendida | Error, regreso al menú, aviso de llave nueva y envío correcto al confirmar la huella | Correcto |
| Fin de entrada y Ctrl+C en cada pregunta del emisor; Ctrl+C en el receptor | "Emisor cerrado" / "Receptor cerrado", sin errores | Correcto |
| Revisión final de los logs y de `recibidos` | Ningún error de Python, ningún `.cifrado` sobrante | Correcto |

### 3.10 Manual de uso
1. Instalar dependencias: `pip install -r requirements.txt`
2. En la computadora receptora: `python src\receptor.py`. Anotar la IP y la huella que muestra. Si aparece el aviso del firewall de Windows, permitir el acceso en redes privadas.
3. En la computadora emisora: `python src\emisor.py` y escribir la IP del receptor.
4. Comparar la huella que muestra el emisor con la del receptor. Si es igual, contestar `s`.
5. Elegir en el menú: `1` mensaje, `2` archivo, `3` modo prueba.
6. Los archivos recibidos quedan en la carpeta `recibidos`, con la fecha y hora al inicio del nombre.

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

Python Software Foundation. (s. f.). *hmac — Keyed-hashing for message authentication*. Recuperado el 1 de diciembre de 2026, de https://docs.python.org/3/library/hmac.html

Python Software Foundation. (s. f.). *socket — Low-level networking interface*. Recuperado el 26 de noviembre de 2026, de https://docs.python.org/3/library/socket.html
