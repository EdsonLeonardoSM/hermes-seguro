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
Hoy casi toda la información que compartimos viaja por una red: mensajes, documentos, fotos, contraseñas. Cuando dos computadoras se comunican, lo normal es que los datos pasen por equipos que no controlamos, como un router, un punto de acceso WiFi u otras computadoras de la misma red, y cualquiera de ellos podría leerlos o modificarlos sin que nos demos cuenta. Por eso la seguridad de la información se apoya en tres propiedades básicas: la **confidencialidad**, que solo el destinatario pueda leer el mensaje; la **integridad**, que el mensaje llegue exactamente como se envió; y la **autenticidad**, tener la certeza de con quién nos estamos comunicando.

Durante el curso estudiamos las herramientas que permiten garantizar estas propiedades: el cifrado simétrico, el cifrado asimétrico, las funciones hash y las firmas digitales, además de los ataques que buscan romperlas, como la intercepción, la suplantación de identidad o la repetición de mensajes. Cada herramienta resuelve una parte del problema, pero ninguna lo resuelve sola. El cifrado simétrico es rápido pero necesita que las dos partes compartan una llave; el asimétrico resuelve cómo compartirla, pero es lento para datos grandes; y un hash detecta cambios, pero no dice quién hizo el cambio.

En este proyecto desarrollamos **Hermes**, un sistema que combina estas herramientas para enviar mensajes y archivos entre dos computadoras de la misma red. El mensaje se cifra con Camellia, el password de ese cifrado se protege con RSA, y tres funciones hash distintas, SHA-384, SHA-512 y BLAKE2, permiten al receptor comprobar, paso por paso, que nada fue alterado en el camino. Si algo no coincide, el receptor alerta y borra el mensaje.

Para mí, lo más valioso de este proyecto fue pasar de la teoría a un sistema que funciona entre dos equipos reales. Al implementarlo nos dimos cuenta de que la seguridad no depende solo de elegir buenos algoritmos, sino también de validar todo lo que llega por la red, de pensar en cómo un atacante podría abusar de cada parte del programa y de mantener el código lo bastante simple para poder revisarlo y corregirlo.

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
| `cryptography` (≥ 47.0) | Camellia, RSA, relleno PKCS7 y OAEP, firma RSA-PSS |
| `hashlib` (librería estándar) | SHA-384, SHA-512 y BLAKE2b |
| `socket` (librería estándar) | Comunicación TCP entre emisor y receptor (puerto 5000) |
| `subprocess` + comandos `ping` y `arp` | Captura de la dirección MAC de la contraparte |
| `json` y `base64` (librería estándar) | Empaquetado de los datos que viajan por la red |

En la versión actual de `cryptography`, Camellia está en el módulo `cryptography.hazmat.decrepit`. Desde la versión 47 se movió ahí, y por eso se pide esa versión como mínima.

### 3.3 Arquitectura
| Módulo | Responsabilidad |
|---|---|
| `src/cripto.py` | Funciones criptográficas: hashes, Camellia, RSA y firma RSA-PSS |
| `src/red.py` | Envío y recepción por sockets, captura de MAC e IP local |
| `src/emisor.py` | Pasos 1 a 6 de la rúbrica y modo prueba |
| `src/receptor.py` | Pasos 9 a 13 de la rúbrica |

```mermaid
sequenceDiagram
    participant E as Emisor
    participant R as Receptor
    R->>R: Genera llaves RSA 2048
    E->>E: Genera sus llaves RSA 2048 para firmar
    E->>E: Paso 1: IP y MAC del receptor
    E->>R: Paso 1: solicita llave pública
    R-->>E: Llave pública (PEM)
    E->>E: Pasos 2 a 6: captura, hashes y cifrado
    E->>E: Firma RSA-PSS del paquete
    E->>R: Paquete cifrado y firmado
    R->>R: Validación de la firma y de la llave del emisor
    R->>R: Pasos 9 a 13: validación y descifrado
    R-->>E: Resultado
```

Cada intercambio usa su propia conexión TCP: una para pedir la llave pública y otra para enviar el paquete. El receptor genera un par de llaves nuevo cada vez que se inicia; la llave privada solo existe en memoria y nunca se guarda en disco ni se envía. Al iniciar, el receptor muestra la **huella** de su llave pública para que el emisor la compare. Antes de cada envío, el emisor vuelve a pedir la llave, así que reiniciar el receptor no rompe la comunicación.

El emisor también genera su propio par de llaves RSA al iniciar y muestra su huella. Con su llave privada firma cada paquete, y el receptor confirma la huella de la llave del emisor en el primer envío. Así cada lado confirma la identidad del otro.

El receptor atiende las conexiones de una en una: termina con una antes de aceptar la siguiente. Cada conexión tiene un tiempo límite, así que ninguna puede bloquearlo para siempre. `[XTZ-34]`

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

**Firma digital del emisor `[XTZ-42]`, `[XTZ-43]`.** Después del paso 6, el emisor firma con su llave privada (RSA-PSS con SHA-256) el nombre del archivo, el SHA-512 del mensaje cifrado y el BLAKE2 del password cifrado. El paquete lleva la firma y la llave pública del emisor. Como el receptor revisa en los pasos 9 y 11 que esos hashes correspondan a los datos, la firma protege también el mensaje cifrado y el password cifrado. El SHA-384 no se firma a propósito: cambiarlo solo hace que el receptor rechace el mensaje, y así el modo prueba puede demostrar el paso 13.

**Revisión antes de cada envío `[XTZ-28]`.** El emisor vuelve a leer la MAC del receptor y la compara con la del paso 1; si cambió, cancela el envío porque alguien podría estar suplantando al receptor. Si en el paso 1 se obtuvo la MAC pero ahora no se puede leer, avisa y pregunta si se envía de todos modos. También vuelve a pedir la llave pública; si cambió (por ejemplo, porque se reinició el receptor), pide confirmar la huella nueva.

**Modo prueba.** Para demostrar las validaciones del receptor, el emisor puede alterar el paquete antes de enviarlo `[XTZ-24]`:
- Alterar el password cifrado: falla la validación BLAKE2 (paso 9).
- Alterar el mensaje cifrado: falla la validación SHA-512 (paso 11).
- Alterar el hash SHA-384: falla la validación final (paso 13).

### 3.5 Receptor y validación
Al recibir el paquete, el receptor primero revisa su formato (sección 3.8). Después valida al emisor `[XTZ-44]`:
- Revisa que la firma sea válida. Si no, rechaza el paquete: alguien cambió el nombre, los hashes o los datos cifrados.
- Si la llave del emisor es nueva (primer envío, o el emisor se reinició), muestra su huella y pregunta si es igual a la que muestra el emisor. Si se contesta que no, rechaza el paquete.

Esta validación ocurre antes de descifrar nada. Así, un atacante no puede mandar paquetes modificados para ir adivinando el contenido de un mensaje capturado a partir de las respuestas del receptor (ataque de oráculo de relleno sobre CBC).

Si todo es correcto, guarda el mensaje cifrado como archivo (`recibidos/<fecha>_<nombre>.cifrado`) y ejecuta los pasos en orden `[XTZ-32]`:

| Paso | Rúbrica | Implementación | Si falla |
|---|---|---|---|
| 9 | Validación BLAKE2 (5 pts) | Calcula el BLAKE2b del password cifrado recibido y lo compara con el enviado | "Comunicación alterada"; borra el archivo cifrado |
| 10 | Extracción (6 pts) | Descifra el password con la llave privada RSA y revisa que mida 32 bytes | Alerta y borra |
| 11 | Validación SHA-512 (5 pts) | Lee el archivo cifrado y compara su SHA-512 | "Error"; borra el archivo cifrado |
| 12 | Descifrado (6 pts) | Descifra el mensaje con Camellia y el password obtenido con la llave privada; guarda el resultado y elimina el archivo cifrado | Alerta y borra |
| 13 | Validación SHA-384 final (5 pts) | Compara el SHA-384 del archivo descifrado con el del original | "Vulneración"; borra el archivo descifrado |

Si todo es correcto, el receptor muestra **"SISTEMA LISTO: integridad confirmada"**. Si el contenido es un mensaje de texto de máximo 10 000 bytes, lo muestra en pantalla (cambiando por `?` los caracteres de control, para que el texto no pueda alterar la consola); si es más largo, solo avisa que quedó en el archivo. `[XTZ-16]` El resultado también se envía de regreso al emisor.

**Aclaración sobre el borrado del archivo cifrado `[XTZ-33]`.** La rúbrica indica que en el paso 10 se elimina el archivo cifrado. Sin embargo, el paso 11 necesita ese archivo para validar su SHA-512 y el paso 12 lo necesita para descifrar el mensaje. Por eso el equipo decidió **no borrarlo en el paso 10**: se elimina en cuanto deja de ser necesario, justo después de descifrar el mensaje (paso 12), o antes si alguna validación falla. La validación final SHA-384 se realiza sobre el archivo ya descifrado, como indicó el docente.

**Nombre del archivo.** El receptor solo conserva el nombre del archivo y descarta cualquier ruta (por ejemplo `..\..\archivo`), cambia por `_` los caracteres no permitidos, recorta los nombres muy largos sin perder la extensión y le agrega fecha y hora al inicio (`20261201-170534-872762_foto.png`). Así nadie puede escribir fuera de la carpeta `recibidos` ni sobrescribir un archivo recibido antes. `[XTZ-36]`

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
| `llave_emisor` | Llave pública RSA del emisor (PEM) |
| `firma` | Firma RSA-PSS del nombre, `sha512_cifrado` y `blake2_password` (base64) |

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
| XTZ-41 | cripto | `huella_llave` | Huella de 128 bits de la llave pública para compararla en las dos pantallas |
| XTZ-42 | cripto | `texto_firmado`, `firmar`, `firma_valida` | Firma digital RSA-PSS con SHA-256 |
| XTZ-10 | red | `PUERTO`, `TAMANO_BLOQUE`, `TAMANO_MAXIMO`, `TIEMPO_LIMITE`, `TIEMPO_MAXIMO_CONEXION`, `TIEMPO_ESPERA_RESPUESTA` | Puerto 5000, bloques de 64 KB, máximo 150 MB, 30 s de espera sin datos, 15 minutos por conexión y 2 minutos de espera por la respuesta |
| XTZ-11 | red | `recibir_todo` | Lee hasta que el otro lado termina de enviar, sin pasar del tamaño ni del tiempo máximo |
| XTZ-12 | red | `enviar_y_recibir` | Una conexión por intercambio: envía, cierra escritura y espera respuesta |
| XTZ-13 | red | `obtener_mac` | `ping` + `arp -a` para obtener la MAC de la contraparte |
| XTZ-14 | red | `obtener_mi_ip` | IP local del receptor para mostrarla en pantalla |
| XTZ-15 | red | `es_ip_valida` | Validación de la IP escrita por el usuario |
| XTZ-16 | red | `texto_para_consola` | Texto recibido por la red sin caracteres de control antes de mostrarlo |
| XTZ-20 | emisor | `a_base64` / `cambiar_un_byte` | Conversión a base64 y alteración de un bit (modo prueba) |
| XTZ-21 | emisor | `conectar_con_receptor` | Paso 1 |
| XTZ-22 | emisor | `capturar_contenido` | Paso 2 |
| XTZ-23 | emisor | `armar_paquete` | Pasos 3 a 6 |
| XTZ-43 | emisor | firma en `armar_paquete` | Firma del paquete con la llave privada del emisor |
| XTZ-24 | emisor | `alterar_paquete` | Modo prueba |
| XTZ-25 | emisor | `main` | Llaves del emisor y menú |
| XTZ-26 | emisor | `TAMANO_MAXIMO_ARCHIVO`, `pedir_ip`, `preguntar_si` | Límite de archivo y preguntas validadas al usuario |
| XTZ-27 | emisor | `pedir_llave` / `confirmar_huella` | Petición, validación y confirmación de la llave pública |
| XTZ-28 | emisor | `revisar_receptor` | Revisión de MAC y llave antes de cada envío |
| XTZ-30 | receptor | `CARPETA_RECIBIDOS`, `borrar` | Carpeta de recepción y eliminación de archivos |
| XTZ-31 | receptor | `recibir_paquete` | Validación del emisor, revisión de repetición y manejo de errores de descifrado |
| XTZ-32 | receptor | `procesar_paquete` | Pasos 9 a 13 |
| XTZ-33 | receptor | comentario del paso 10 | Borrado pospuesto del archivo cifrado (ver 3.5) |
| XTZ-34 | receptor | `atender` / `main` | Generación de llaves y atención de conexiones, de una en una, sin que el receptor se cierre |
| XTZ-35 | receptor | `leer_paquete` | Validación del formato del paquete |
| XTZ-36 | receptor | `limpiar_nombre` | Nombre de archivo seguro y único |
| XTZ-37 | receptor | `PAQUETES_RECIBIDOS` | Protección contra repetición de paquetes |
| XTZ-44 | receptor | `validar_emisor` | Validación de la firma y confirmación de la llave del emisor |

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
| Paquete falso armado por alguien que conoce la llave pública del receptor | El paquete debe estar firmado por el emisor cuya huella se confirmó | `[XTZ-44]` |
| Cambio del nombre o la extensión del archivo en el camino | El nombre va dentro de lo firmado | `[XTZ-43]`, `[XTZ-44]` |
| Paquetes modificados para adivinar un mensaje capturado (oráculo de relleno CBC) | La firma se valida antes de descifrar | `[XTZ-44]` |
| Password de un tamaño distinto al esperado | Después de descifrarlo, debe medir 32 bytes | `[XTZ-32]` |
| Ataque de tiempo al comparar hashes | Comparación en tiempo constante | `[XTZ-40]` |
| Conexión que no envía nada (congela al receptor) | Cada conexión tiene 30 s máximo de espera sin datos | `[XTZ-10]`, `[XTZ-34]` |
| Conexión que manda un byte cada pocos segundos para no soltarse nunca | Cada conexión dura máximo 15 minutos en total | `[XTZ-10]`, `[XTZ-11]` |
| Copia alterada de un paquete legítimo enviada antes que el original, para que el original se rechace como repetido | Un paquete solo cuenta como recibido si pasa todos los pasos | `[XTZ-37]` |
| Envío gigante para llenar la memoria | Máximo 150 MB por conexión | `[XTZ-11]` |
| Mensaje de texto enorme que congela la consola | Solo se muestran en pantalla los mensajes de máximo 10 000 bytes | `[XTZ-32]` |
| Mensaje con caracteres de control que borran la pantalla o escriben textos falsos | Se cambian por `?` antes de mostrarlo | `[XTZ-16]` |
| Conexión cortada a medio envío o cualquier error inesperado | Se descarta esa conexión y el receptor sigue escuchando | `[XTZ-34]` |
| Puerto ocupado por otro programa | Mensaje claro en vez de error | `[XTZ-34]` |
| Equipo sin red al iniciar | Se muestra `127.0.0.1` en vez de cerrar el programa | `[XTZ-14]` |

**Emisor**

| Amenaza | Validación | ID |
|---|---|---|
| IP mal escrita | Se vuelve a pedir hasta que sea una IPv4 válida | `[XTZ-15]`, `[XTZ-26]` |
| Llave pública falsa, débil o de un tipo no soportado | Debe ser RSA de 2048 bits o más; si no, se muestra el error sin cerrar el programa | `[XTZ-08]` |
| Hombre en medio (alguien entrega su propia llave) | El usuario compara la huella de la llave con la que muestra el receptor | `[XTZ-27]`, `[XTZ-41]` |
| Suplantación por ARP spoofing | Antes de cada envío se compara la MAC con la del paso 1; si no se puede leer, se avisa y se pregunta antes de enviar | `[XTZ-28]` |
| Reinicio del receptor (llaves nuevas) | Se pide la llave antes de cada envío y se confirma la huella nueva | `[XTZ-28]` |
| Mensaje vacío, archivo inexistente o de más de 100 MB | Se rechaza y se regresa al menú | `[XTZ-22]` |
| Opción no válida en el menú o en el modo prueba | Se avisa y no se envía nada | `[XTZ-24]`, `[XTZ-25]` |
| `ping` o `arp` que no responden | 5 segundos máximo por comando | `[XTZ-13]` |
| Receptor falso que responde con datos gigantes o muy lentos | Las mismas reglas de 150 MB y 15 minutos se aplican a lo que recibe el emisor | `[XTZ-11]` |
| Receptor falso que responde con caracteres de control o un texto enorme | Solo se muestran los primeros 1000 bytes de la respuesta, sin caracteres de control | `[XTZ-16]` |

**Límites conocidos.**
- La seguridad depende de que las personas comparen de verdad las huellas (la del receptor en el emisor y la del emisor en el receptor). Si alguien contesta `s` sin comparar, un tercero podría hacerse pasar por cualquiera de los dos.
- El receptor atiende una conexión a la vez. Un atacante que mande un byte cada pocos segundos puede tenerlo ocupado hasta 15 minutos por conexión, y mientras tanto el emisor real no puede enviar (negación de servicio). El equipo decidió aceptar este riesgo para que el código sea más fácil de entender y modificar: atender varias conexiones a la vez requiere hilos y candados para que no se mezclen los datos compartidos. En una red real esto se controla con un firewall, fuera del programa.
- La pregunta de la huella no tiene tiempo límite, y mientras nadie la contesta el receptor no atiende otras conexiones. Si nadie la contesta, el emisor deja de esperar a los 2 minutos.
- El SHA-384 del mensaje original viaja sin cifrar, porque así lo pide el paso 3. Quien espíe la red puede comprobar si el mensaje es uno que ya sospecha (por ejemplo "sí" o "no") calculando su SHA-384 y comparándolo. Tampoco va firmado (ver 3.4): un intermediario puede cambiarlo para provocar una alerta falsa de vulneración, pero nunca hacer que el receptor acepte un mensaje falso.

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

**Pruebas de las correcciones del code review** en una sola computadora (3 de diciembre de 2026). Después de las pruebas anteriores se agregaron la firma del emisor, los hilos en el receptor (máximo 5 conexiones), el tope de 15 minutos y la huella de 128 bits. Por eso las filas de arriba que hablan de 5 minutos o de 50 conexiones atendidas corresponden a la versión anterior. Estas pruebas se hicieron con el receptor real en el puerto 5000 y paquetes armados con las funciones del emisor:

| Prueba | Resultado esperado | Resultado |
|---|---|---|
| Paquete firmado, huella del emisor confirmada | Sistema listo | Correcto |
| El mismo paquete otra vez | Rechazado por repetición | Correcto |
| Las 3 alteraciones del modo prueba | Fallan BLAKE2, SHA-512 y SHA-384, cada una en su paso | Correcto |
| Nombre cambiado de `reporte.pdf` a `reporte.pdf.exe` | Firma no válida, paquete rechazado | Correcto |
| Bloque del mensaje cifrado alterado y SHA-512 recalculado (oráculo de relleno) | Firma no válida, rechazado antes de descifrar | Correcto |
| Paquete de un atacante firmado con su propia llave, huella no confirmada (`n`) | Paquete rechazado | Correcto |
| Envío del emisor legítimo después del atacante | Sistema listo sin volver a preguntar la huella | Correcto |
| Llave del emisor basura, campo `firma` faltante, nombre con caracteres inválidos | Paquete rechazado | Correcto |
| `mensaje.txt` de 20 000 bytes | Sistema listo, no se imprime en consola | Correcto |
| Conexión lenta abierta y luego un envío normal | El envío se atiende de inmediato | Correcto |
| 5 conexiones abiertas y una sexta | La sexta se cierra; al soltar las 5, el siguiente envío funciona | Correcto |
| Llave de un tipo no soportado | Error `ValueError`, sin cerrar el programa | Correcto |
| Nombre de 99 caracteres + `.pdf`, nombre de 150 caracteres terminado en `.`, nombre `...` | Conserva `.pdf`, sin punto final, `archivo` | Correcto |
| Equipo sin red al obtener la IP | Regresa `127.0.0.1` | Correcto |
| MAC que ya no se puede leer antes de un envío | Aviso; con `n` se cancela y con `s` continúa | Correcto |

**Pruebas de la versión final en red virtual con Docker** (4 de diciembre de 2026). Se repitió la red de contenedores con Python 3.10 y `cryptography` 51, con el código real de `src/` sin cambios: un receptor, un emisor y varios equipos atacantes, cada uno con su propia IP y MAC. Resultado: todas las pruebas pasaron y no hubo ningún error de Python. Estas pruebas se hicieron cuando el receptor todavía usaba hilos; las filas sobre conexiones simultáneas, límite por equipo y preguntas de huella pendientes corresponden a esa versión (ver la siguiente tabla).

| Prueba | Resultado esperado | Resultado |
|---|---|---|
| Emisor real: MAC del receptor y huellas | MAC capturada; la huella es igual en las dos pantallas | Correcto |
| Texto con acentos, ñ y emoji; archivo binario de 1 MB | Sistema listo; el archivo llega idéntico (SHA-256 igual) | Correcto |
| Las 3 alteraciones del modo prueba | Fallan BLAKE2, SHA-512 y SHA-384, cada una en su paso | Correcto |
| Emisor reiniciado (llave nueva) | Aviso de llave nueva en el receptor; al confirmar, sistema listo | Correcto |
| Paquete de un atacante con su propia llave, huella no confirmada | Rechazado | Correcto |
| Nombre cambiado a `reporte.pdf.exe`; bloque alterado con SHA-512 recalculado | Firma no válida, rechazado | Correcto |
| Firma faltante, firma que no es base64, llave del emisor basura, texto basura | Rechazado con su motivo (la llave basura: "la llave recibida no es valida") | Correcto |
| Mismo paquete enviado dos veces | El segundo se rechaza por repetición | Correcto |
| Nombres `../../evil.txt`, `..\..\evil2.txt`, `CON`, `...`, `a?b.txt` | Guardados dentro de `recibidos` con nombre limpio; nada fuera | Correcto |
| Conexión lenta abierta y luego pedir la llave | Respuesta inmediata | Correcto |
| Tercera conexión desde el mismo equipo | Se cierra; al soltar las otras 2, se vuelve a atender | Correcto |
| Un equipo con 2 conexiones abiertas y otro equipo pide la llave | Respuesta inmediata al segundo equipo | Correcto |
| 5 conexiones de 3 equipos y una sexta | La sexta se cierra | Correcto |
| Llave nueva esperando respuesta y el emisor confirmado envía otro paquete | Sistema listo de inmediato | Correcto |
| Otra llave nueva mientras hay una pregunta pendiente | Rechazado sin preguntar | Correcto |
| Mensaje con caracteres de control (borrar pantalla, color, retorno de carro) | Sistema listo; en pantalla salen como `?` | Correcto |

**Pruebas después de quitar los hilos del receptor** (6 de diciembre de 2026). Para que el código sea más fácil de entender y modificar, el receptor ahora atiende una conexión a la vez. Se probó con el receptor real en el puerto 5000 de una sola computadora, Python 3.12 y `cryptography` 51, con paquetes armados con las funciones del emisor:

| Prueba | Resultado esperado | Resultado |
|---|---|---|
| Pedir la llave pública | Llega la llave y se puede leer | Correcto |
| Copia con el SHA-384 alterado enviada antes que el paquete legítimo | Vulneración; después el legítimo se acepta (no cuenta como repetido) | Correcto |
| Paquete legítimo con acentos y ñ, huella del emisor confirmada | Sistema listo | Correcto |
| El mismo paquete otra vez | Rechazado por repetición | Correcto |
| Password cifrado alterado / mensaje cifrado alterado | Fallan BLAKE2 y SHA-512 | Correcto |
| Texto basura | Paquete rechazado | Correcto |
| Mensaje cifrado vacío con firma y hashes válidos | No se pudo descifrar, mensaje borrado | Correcto |
| Conexión cortada a medio envío y luego pedir la llave | El receptor sigue funcionando | Correcto |
| Paquete de un atacante con su propia llave, huella no confirmada (`n`) | Rechazado | Correcto |
| Nombre cambiado a `reporte.pdf.exe` | Firma no válida, rechazado | Correcto |
| Archivo binario del emisor legítimo después del atacante | Sistema listo sin volver a preguntar la huella | Correcto |
| Ctrl+C en el receptor; revisión de `recibidos` y del log | "Receptor cerrado"; solo los 2 archivos legítimos, ningún `.cifrado` sobrante, ningún error de Python | Correcto |

**Prueba del receptor sin hilos en red virtual con Docker** (6 de diciembre de 2026). Se armó una red de contenedores con Python 3.10, la versión mínima, y `cryptography` 51: un receptor, un emisor y un equipo atacante, cada uno con su propia IP y MAC. El emisor fue el programa real `emisor.py`, contestando el menú con entradas automáticas. Se usó el código de `src/` sin cambios. Resultado: todas las pruebas pasaron y no hubo ningún error de Python.

| Prueba | Resultado esperado | Resultado |
|---|---|---|
| Emisor real: MAC del receptor y huella | MAC igual a la real del contenedor; huella igual en las dos pantallas | Correcto |
| Texto con acentos, ñ y emoji | Sistema listo; el texto se muestra igual en el receptor | Correcto |
| Las 3 alteraciones del modo prueba desde el menú | Fallan BLAKE2, SHA-512 y SHA-384, cada una en su paso | Correcto |
| Envío de un archivo desde el menú | Sistema listo; llega idéntico (SHA-256 igual) | Correcto |
| Desde el equipo atacante: las 11 pruebas de la tabla anterior | Mismos resultados que en una sola computadora | Correcto |
| Conexión que no envía nada y luego otro equipo pide la llave | El receptor suelta la conexión a los 30.0 s y después responde | Correcto |
| Nombres `../../evil.txt`, `..\..\evil2.txt`, `CON`, `...`, `a?b.txt` | Guardados dentro de `recibidos` con nombre limpio; nada fuera | Correcto |

### 3.10 Manual de uso
1. Instalar dependencias: `pip install -r requirements.txt`
2. En la computadora receptora: `python src\receptor.py`. Anotar la IP y la huella que muestra. Si aparece el aviso del firewall de Windows, permitir el acceso en redes privadas.
3. En la computadora emisora: `python src\emisor.py`. Anotar la huella de la llave del emisor que muestra al arrancar y escribir la IP del receptor.
4. Comparar la huella que muestra el emisor con la del receptor. Si es igual, contestar `s`.
5. Elegir en el menú: `1` mensaje, `2` archivo, `3` modo prueba.
6. En el primer envío, el receptor muestra la huella de la llave del emisor. Si es igual a la del paso 3, contestar `s` en el receptor (antes de 2 minutos).
7. Los archivos recibidos quedan en la carpeta `recibidos`, con la fecha y hora al inicio del nombre.

---

## 4. Conclusiones

> Cada integrante redacta su propia conclusión explicando cómo establecer medidas de seguridad basadas en cada una de las vulnerabilidades estudiadas (rúbrica: 8 puntos).

### 4.1 Conclusión — Diana Ruth Gutiérrez Márquez
_Pendiente._

### 4.2 Conclusión — Alonso Herrera Benavides
_Pendiente._

### 4.3 Conclusión — Edson Leonardo Sánchez Montalvo
Este proyecto me dejó claro que una medida de seguridad solo tiene sentido si responde a una vulnerabilidad concreta. Por eso, para cada amenaza que estudiamos, en Hermes buscamos un control específico.

Contra la **intercepción del tráfico**, que amenaza la confidencialidad, la medida es el cifrado. Usamos cifrado híbrido: Camellia-256 cifra el contenido porque es rápido, y RSA-2048 con relleno OAEP protege el password, que es nuevo y aleatorio en cada envío. Así, aunque alguien capture el paquete completo, sin la llave privada del receptor no puede leer nada, y dos envíos del mismo archivo nunca se ven iguales.

Contra la **alteración de los datos** en el camino, la medida son las funciones hash. Cada parte del paquete tiene su propio hash: BLAKE2 para el password cifrado, SHA-512 para el mensaje cifrado y SHA-384 para el mensaje original. El receptor valida cada uno antes de dar el siguiente paso y, si alguno no coincide, borra el mensaje. Aprendí que un hash por sí solo no basta, porque quien altera el mensaje también puede recalcular el hash; por eso agregamos la **firma digital** RSA-PSS del emisor, que nadie puede reproducir sin su llave privada.

Contra la **suplantación de identidad** y el ataque de **hombre en medio**, en el que un tercero entrega su propia llave pública, la medida es verificar la identidad de cada lado. Cada programa muestra la huella de su llave para que las personas la comparen, y el emisor vuelve a revisar la dirección MAC del receptor antes de cada envío, lo que detecta un **ARP spoofing** en la red local. Aquí también entendí el papel del factor humano: si alguien acepta la huella sin compararla, ninguna medida técnica lo protege.

Contra la **repetición de mensajes**, conocida como replay, el receptor guarda el hash de cada paquete aceptado y rechaza los repetidos. Contra ataques más sutiles, como el **oráculo de relleno** sobre CBC o los **ataques de tiempo** al comparar hashes, la medida fue validar la firma antes de descifrar y comparar en tiempo constante. Y contra las **entradas maliciosas**, como nombres de archivo con rutas del tipo `..\..\`, paquetes malformados o caracteres de control, la medida fue no confiar en nada que llegue por la red: todo se valida antes de usarse, y ningún error cierra el programa.

Por último, aprendí que la seguridad también implica tomar decisiones. Contra la **negación de servicio** pusimos límites de tamaño y de tiempo a cada conexión, pero decidimos que el receptor atienda una conexión a la vez en lugar de usar hilos. Aceptamos un riesgo conocido a cambio de un código más simple, que cualquier integrante del equipo puede entender, revisar y modificar, y dejamos documentado ese riesgo y cómo se mitigaría con un firewall. Un sistema seguro no es el que tiene más controles, sino el que tiene los controles adecuados para sus amenazas, en varias capas, y que su equipo es capaz de entender y mantener.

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
