# Referencia de documentación segura XTZ — Hermes

## Índice

1. [Propósito](#1-propósito)
2. [src/cripto.py: algoritmos criptográficos](#2-srccriptopy-algoritmos-criptográficos)
3. [src/red.py: comunicación entre equipos](#3-srcredpy-comunicación-entre-equipos)
4. [src/emisor.py: pasos 1 a 6](#4-srcemisorpy-pasos-1-a-6)
   - 4.1 [Contenido del paquete JSON](#41-contenido-del-paquete-json)
5. [src/receptor.py: pasos 9 a 13](#5-srcreceptorpy-pasos-9-a-13)

---

## 1. Propósito

El código fuente no lleva comentarios que expliquen cómo funciona la seguridad del sistema. Cada bloque importante solo tiene un identificador corto con la forma [XTZ-XX], y la explicación está en este documento. Así, quien tenga acceso solo al código no recibe una guía del funcionamiento interno.

---

## 2. src/cripto.py: algoritmos criptográficos

| ID | Función | Qué hace |
|---|---|---|
| XTZ-01 | hash_sha384 | Calcula el SHA-384 en hexadecimal del mensaje original. Lo usan el emisor en el paso 3 y el receptor en el paso 13. |
| XTZ-02 | hash_sha512 | Calcula el SHA-512 del mensaje ya cifrado, en los pasos 5 y 11. |
| XTZ-03 | hash_blake2 | Calcula el BLAKE2b del password cifrado con RSA, en los pasos 6 y 9. |
| XTZ-40 | hashes_iguales | Compara dos hashes con hmac.compare_digest, que tarda lo mismo sin importar en qué carácter difieren. Evita ataques de tiempo. |
| XTZ-04 | TAMANO_PASSWORD, generar_password | Genera un password aleatorio de 32 bytes, es decir 256 bits, con os.urandom. Se crea uno nuevo en cada envío. El receptor usa TAMANO_PASSWORD para rechazar passwords de otro tamaño. |
| XTZ-05 | cifrar_camellia | Cifra con Camellia-256 en modo CBC. Agrega relleno PKCS7 y un IV aleatorio de 16 bytes, que va pegado al inicio del resultado. |
| XTZ-06 | descifrar_camellia | Separa el IV, que son los primeros 16 bytes, descifra y quita el relleno PKCS7. |
| XTZ-07 | generar_llaves_rsa | Genera el par de llaves RSA de 2048 bits con exponente 65537. |
| XTZ-08 | llave_publica_a_pem, pem_a_llave_publica | Convierte la llave pública a texto PEM para mandarla por la red, y de regreso. Al leerla, rechaza llaves que no sean RSA o que midan menos de 2048 bits, según TAMANO_MINIMO_RSA. Si el PEM no se puede leer o la librería no soporta el tipo de llave, lanza ValueError con el mensaje “la llave recibida no es valida”, para que el programa muestre un aviso claro y no se cierre. |
| XTZ-41 | huella_llave | Huella de la llave pública: los primeros 32 caracteres del SHA-256 del PEM, que equivalen a 128 bits, en grupos de 4. Por ejemplo: 544F EFEE 5097 C28F 1A2B 3C4D 5E6F 7081. Se muestra en las dos pantallas para compararla. |
| XTZ-09 | cifrar_rsa, descifrar_rsa | Cifra el password con la llave pública y lo descifra con la privada. Usa relleno OAEP con SHA-256. |
| XTZ-42 | RELLENO_FIRMA, texto_firmado, firmar, firma_valida | Firma digital RSA-PSS con SHA-256. texto_firmado junta, separados por salto de línea, el SHA-512 del cifrado, el BLAKE2 del password cifrado y el nombre del archivo; eso es lo que se firma. firma_valida regresa True o False. |

Camellia se importa desde cryptography.hazmat.decrepit, porque desde la versión 47 de la librería se movió a ese módulo.

---

## 3. src/red.py: comunicación entre equipos

| ID | Función | Qué hace |
|---|---|---|
| XTZ-10 | PUERTO, TAMANO_BLOQUE, TAMANO_MAXIMO, TIEMPO_LIMITE, TIEMPO_MAXIMO_CONEXION, TIEMPO_ESPERA_RESPUESTA | Puerto TCP 5000 y lectura en bloques de 64 KB. Máximo 150 MB por conexión y 30 segundos de espera sin recibir datos. Cada conexión dura máximo 15 minutos, es decir 900 segundos, que alcanzan para 100 MB en redes lentas. El emisor espera la respuesta hasta 2 minutos, para dar tiempo de confirmar su huella en el receptor. |
| XTZ-11 | recibir_todo | Lee de la conexión hasta que el otro lado termina de enviar. Si llegan más de TAMANO_MAXIMO bytes, corta con ValueError; si la conexión pasa de TIEMPO_MAXIMO_CONEXION, corta con TimeoutError. Lo usan el receptor y el emisor. |
| XTZ-12 | enviar_y_recibir | Abre una conexión, envía los datos, avisa que terminó y espera la respuesta como máximo TIEMPO_ESPERA_RESPUESTA. Cada intercambio usa su propia conexión. |
| XTZ-13 | obtener_mac | Hace un ping para que el sistema resuelva la IP por ARP y luego lee la MAC con arp -a seguido de la IP. Cada comando tiene 5 segundos máximo. Regresa la MAC en minúsculas con guiones, o None si no la encuentra. Solo funciona si los equipos están en la misma red local. |
| XTZ-14 | obtener_mi_ip | Muestra la IP local del receptor para que el emisor sepa a cuál conectarse. No envía datos a internet. Si el equipo no tiene red, regresa 127.0.0.1 en vez de cerrar el programa. |
| XTZ-15 | es_ip_valida | Revisa con el módulo ipaddress que el texto sea una IPv4 válida, es decir, 4 números de 0 a 255. |
| XTZ-16 | texto_para_consola | Convierte a texto lo que llegó por la red y cambia por ? los caracteres de control, salvo el salto de línea y el tabulador. Así un mensaje no puede borrar la pantalla ni escribir textos falsos. La usan el receptor para el mensaje recibido y el emisor para la llave y la respuesta del receptor. |

---

## 4. src/emisor.py: pasos 1 a 6

| ID | Función | Qué hace |
|---|---|---|
| XTZ-26 | TAMANO_MAXIMO_ARCHIVO, pedir_ip, preguntar_si | Límite de 100 MB por archivo. pedir_ip repite la pregunta hasta recibir una IP válida. preguntar_si hace una pregunta de sí o no. |
| XTZ-20 | a_base64, cambiar_un_byte | Convierte bytes a texto base64 para el paquete JSON. cambiar_un_byte altera un bit y solo se usa en el modo prueba. |
| XTZ-27 | pedir_llave, confirmar_huella | Pide la llave pública con el mensaje PEDIR_LLAVE y la valida. confirmar_huella muestra la huella y pregunta si es igual a la del receptor. |
| XTZ-21 | conectar_con_receptor | Paso 1: pide la IP, captura la MAC, pide la llave pública y la confirma con la huella. Si la huella no coincide, no continúa. |
| XTZ-28 | revisar_receptor | Antes de cada envío vuelve a leer la MAC y la compara con la del paso 1. Si cambió, cancela. Si en el paso 1 había MAC y ahora no se pudo leer, avisa y pregunta si se envía de todos modos. También vuelve a pedir la llave; si cambió, pide confirmar la huella nueva. |
| XTZ-22 | capturar_contenido | Paso 2: lee un mensaje escrito, que no puede estar vacío, o un archivo de cualquier extensión que exista y pese máximo 100 MB. |
| XTZ-23 | armar_paquete | Pasos 3 a 6: SHA-384, cifrado Camellia, cifrado RSA del password, SHA-512 y BLAKE2. Regresa el paquete a enviar. |
| XTZ-43 | firma dentro de armar_paquete | Después del paso 6, firma con la llave privada del emisor el nombre, el SHA-512 y el BLAKE2 usando texto_firmado. El SHA-384 no se firma a propósito: cambiarlo solo puede hacer que el receptor rechace el paquete, nunca que acepte uno falso, y así el modo prueba puede demostrar el paso 13. |
| XTZ-24 | alterar_paquete | Modo prueba: altera el password cifrado, el mensaje cifrado o el SHA-384 para demostrar las alertas del receptor. Con una opción no válida cancela el envío. |
| XTZ-25 | main | Genera las llaves RSA del emisor, nuevas en cada arranque, y muestra su huella. Muestra el menú del emisor. Cualquier error de red, de archivo o de validación se muestra y regresa al menú sin cerrar el programa. |

### 4.1 Contenido del paquete JSON

| Campo | Formato |
|---|---|
| nombre | Texto |
| mensaje_cifrado | Base64 |
| password_cifrado | Base64 |
| sha384_original | Hexadecimal |
| sha512_cifrado | Hexadecimal |
| blake2_password | Hexadecimal |
| llave_emisor | PEM |
| firma | Base64 |

---

## 5. src/receptor.py: pasos 9 a 13

El identificador XTZ-45 ya no se usa: correspondía a los hilos del receptor, que se quitaron el 6 de diciembre de 2026 para simplificar el código. La razón se explica en la sección 3.8 de la documentación del proyecto.

| ID | Función | Qué hace |
|---|---|---|
| XTZ-30 | CARPETA_RECIBIDOS, borrar | Carpeta donde se guardan los archivos recibidos y función para eliminarlos. |
| XTZ-35 | LARGO_HASHES, CAMPOS, leer_paquete | Valida el paquete antes de tocar el disco: que sea JSON, que tenga exactamente los 8 campos, que todos sean texto válido, que cada hash sea hexadecimal con su largo correcto de 96 o 128 caracteres, que los datos cifrados y la firma sean base64 válido y que la llave del emisor sea RSA de 2048 bits o más. |
| XTZ-36 | limpiar_nombre | Quita cualquier ruta del nombre y cambia por _ los caracteres que no sean letras, números, punto, guion o guion bajo. Corta el nombre a 100 caracteres y la extensión a 20 sin perderla, y le agrega fecha y hora al inicio. Así no se sale de recibidos, no hay nombres prohibidos de Windows y no se sobrescriben archivos. |
| XTZ-37 | PAQUETES_RECIBIDOS | Guarda el SHA-512 de cada paquete aceptado. Si llega uno repetido, se rechaza. Es la protección contra repetición. Solo se guarda cuando el paquete pasa todos los pasos: así, una copia alterada de un paquete legítimo que llegue primero no bloquea al legítimo. |
| XTZ-44 | llave_emisor_confirmada, validar_emisor | Antes del paso 9 revisa que la firma sea válida con la llave que trae el paquete. Si esa llave no es la que ya se confirmó, muestra su huella y pregunta si es igual a la que muestra el emisor; si se contesta que no, rechaza el paquete. Así nadie puede mandar un paquete falso ni cambiar el nombre o los datos cifrados de uno real. Como esto pasa antes de descifrar, tampoco se puede usar el receptor para adivinar el contenido de un mensaje capturado. |
| XTZ-31 | recibir_paquete | Llama a leer_paquete, valida al emisor, revisa repetición, arma las rutas y ejecuta los pasos. Si algo falla al descifrar o al escribir el archivo, con ValueError u OSError, borra todo y alerta. |
| XTZ-32 | procesar_paquete, TAMANO_MAXIMO_EN_CONSOLA | Guarda el archivo cifrado y ejecuta los pasos 9 a 13 en orden. Compara hashes con hashes_iguales y revisa que el password descifrado mida 32 bytes. Si pasa el paso 13, agrega el paquete a PAQUETES_RECIBIDOS. Si es un mensaje de texto de máximo 10 000 bytes, lo muestra en pantalla limpio con texto_para_consola; si es más largo, solo avisa que se guardó. |
| XTZ-33 | comentario en el paso 10 | Borrado pospuesto del archivo cifrado. La rúbrica pide eliminarlo en el paso 10, pero el paso 11 lo necesita para validar su SHA-512 y el paso 12 para descifrar el mensaje. Por eso se borra justo después de descifrar en el paso 12, o antes si alguna validación falla. La validación final SHA-384 del paso 13 se hace sobre el archivo ya descifrado, como indicó el maestro. |
| XTZ-34 | atender, main | main genera las llaves, muestra la huella y la IP, avisa si el puerto está ocupado y atiende las conexiones de una en una. atender pone el tiempo límite a cada conexión y entrega la llave o procesa el paquete. Si una conexión falla por cualquier motivo, main muestra el error y sigue escuchando: el receptor no se cierra. |
