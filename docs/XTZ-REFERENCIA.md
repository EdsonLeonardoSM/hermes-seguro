# Referencia de documentación segura XTZ — Hermes

El código fuente no lleva comentarios que expliquen cómo funciona la seguridad del sistema. Cada bloque importante solo tiene un identificador corto `[XTZ-XX]`, y la explicación vive en este documento. Así, quien tenga acceso solo al código no recibe una guía del funcionamiento interno.

## `src/cripto.py` — algoritmos criptográficos

| ID | Función | Qué hace |
|---|---|---|
| XTZ-01 | `hash_sha384` | Calcula el SHA-384 (hexadecimal) del mensaje original. Lo usa el emisor (paso 3) y el receptor (paso 13) |
| XTZ-02 | `hash_sha512` | Calcula el SHA-512 del mensaje ya cifrado (pasos 5 y 11) |
| XTZ-03 | `hash_blake2` | Calcula el BLAKE2b del password cifrado con RSA (pasos 6 y 9) |
| XTZ-40 | `hashes_iguales` | Compara dos hashes con `hmac.compare_digest`, que tarda lo mismo sin importar en qué carácter difieren. Evita ataques de tiempo |
| XTZ-04 | `TAMANO_PASSWORD`, `generar_password` | Genera un password aleatorio de 32 bytes (256 bits) con `os.urandom`. Se crea uno nuevo en cada envío. El receptor usa `TAMANO_PASSWORD` para rechazar passwords de otro tamaño |
| XTZ-05 | `cifrar_camellia` | Cifra con Camellia-256 en modo CBC. Agrega relleno PKCS7 y un IV aleatorio de 16 bytes, que va pegado al inicio del resultado |
| XTZ-06 | `descifrar_camellia` | Separa el IV (primeros 16 bytes), descifra y quita el relleno PKCS7 |
| XTZ-07 | `generar_llaves_rsa` | Genera el par de llaves RSA de 2048 bits (exponente 65537) |
| XTZ-08 | `llave_publica_a_pem` / `pem_a_llave_publica` | Convierte la llave pública a texto PEM para mandarla por la red, y de regreso. Al leerla, rechaza llaves que no sean RSA o que midan menos de 2048 bits (`TAMANO_MINIMO_RSA`). Si el PEM no se puede leer o la librería no soporta el tipo de llave, lanza `ValueError("la llave recibida no es valida")`, para que el programa muestre un mensaje claro y no se cierre |
| XTZ-41 | `huella_llave` | Huella de la llave pública: primeros 32 caracteres (128 bits) del SHA-256 del PEM, en grupos de 4 (ej. `544F EFEE 5097 C28F 1A2B 3C4D 5E6F 7081`). Se muestra en las dos pantallas para compararla |
| XTZ-09 | `cifrar_rsa` / `descifrar_rsa` | Cifra el password con la llave pública y lo descifra con la privada. Usa relleno OAEP con SHA-256 |
| XTZ-42 | `RELLENO_FIRMA`, `texto_firmado`, `firmar`, `firma_valida` | Firma digital RSA-PSS con SHA-256. `texto_firmado` junta el SHA-512 del cifrado, el BLAKE2 del password cifrado y el nombre del archivo (separados por salto de línea); eso es lo que se firma. `firma_valida` regresa `True` o `False` |

Camellia se importa desde `cryptography.hazmat.decrepit`: desde la versión 47 de la librería, Camellia se movió a ese módulo.

## `src/red.py` — comunicación entre equipos

| ID | Función | Qué hace |
|---|---|---|
| XTZ-10 | `PUERTO`, `TAMANO_BLOQUE`, `TAMANO_MAXIMO`, `TIEMPO_LIMITE`, `TIEMPO_MAXIMO_CONEXION`, `TIEMPO_ESPERA_RESPUESTA` | Puerto TCP 5000, lectura de 64 KB, máximo 150 MB por conexión, 30 segundos de espera máxima sin recibir datos, 15 minutos (900 s) de duración máxima por conexión (alcanza para 100 MB en redes lentas) y 2 minutos de espera del emisor por la respuesta (da tiempo de confirmar la huella del emisor) |
| XTZ-11 | `recibir_todo` | Lee de la conexión hasta que el otro lado termina de enviar. Si llegan más de `TAMANO_MAXIMO` bytes, corta con `ValueError`; si la conexión pasa de `TIEMPO_MAXIMO_CONEXION`, corta con `TimeoutError`. Lo usan el receptor y el emisor |
| XTZ-12 | `enviar_y_recibir` | Abre una conexión, envía los datos, avisa que terminó y espera la respuesta (máximo `TIEMPO_ESPERA_RESPUESTA`). Cada intercambio usa su propia conexión |
| XTZ-13 | `obtener_mac` | Hace un `ping` para que Windows resuelva la IP por ARP y luego lee la MAC con `arp -a <ip>`. Cada comando tiene 5 segundos máximo. Regresa la MAC en minúsculas con guiones, o `None`. Solo funciona si los equipos están en la misma red local |
| XTZ-14 | `obtener_mi_ip` | Muestra la IP local del receptor para que el emisor sepa a cuál conectarse. No envía datos a internet. Si el equipo no tiene red, regresa `127.0.0.1` en vez de cerrar el programa |
| XTZ-15 | `es_ip_valida` | Revisa que el texto sea una IPv4 válida (4 números de 0 a 255) con el módulo `ipaddress` |
| XTZ-16 | `texto_para_consola` | Convierte a texto lo que llegó por la red y cambia por `?` los caracteres de control (salvo salto de línea y tabulador), para que un mensaje no pueda borrar la pantalla ni escribir textos falsos. La usan el receptor (mensaje recibido) y el emisor (llave y respuesta del receptor) |

## `src/emisor.py` — pasos 1 a 6

| ID | Función | Qué hace |
|---|---|---|
| XTZ-26 | `TAMANO_MAXIMO_ARCHIVO`, `pedir_ip`, `preguntar_si` | Límite de 100 MB por archivo. `pedir_ip` repite la pregunta hasta recibir una IP válida. `preguntar_si` hace una pregunta de sí/no |
| XTZ-20 | `a_base64` / `cambiar_un_byte` | Convierte bytes a texto base64 para el paquete JSON. `cambiar_un_byte` altera un bit (solo se usa en el modo prueba) |
| XTZ-27 | `pedir_llave` / `confirmar_huella` | Pide la llave pública (mensaje `PEDIR_LLAVE`) y la valida. `confirmar_huella` muestra la huella y pregunta si es igual a la del receptor |
| XTZ-21 | `conectar_con_receptor` | Paso 1: pide la IP, captura la MAC, pide la llave pública y la confirma con la huella. Si la huella no coincide, no continúa |
| XTZ-28 | `revisar_receptor` | Antes de cada envío: vuelve a leer la MAC y la compara con la del paso 1 (si cambió, cancela; si en el paso 1 había MAC y ahora no se pudo leer, avisa y pregunta si se envía de todos modos). Vuelve a pedir la llave; si cambió, pide confirmar la huella nueva |
| XTZ-22 | `capturar_contenido` | Paso 2: lee un mensaje escrito (no vacío) o un archivo de cualquier extensión (debe existir y pesar máximo 100 MB) |
| XTZ-23 | `armar_paquete` | Pasos 3 a 6: SHA-384, cifrado Camellia, cifrado RSA del password, SHA-512 y BLAKE2. Regresa el paquete a enviar |
| XTZ-43 | (firma en `armar_paquete`) | Después del paso 6, firma con la llave privada del emisor el nombre, el SHA-512 y el BLAKE2 (`texto_firmado`). El SHA-384 no se firma a propósito: cambiarlo solo puede hacer que el receptor rechace el paquete, nunca que acepte uno falso, y así el modo prueba puede demostrar el paso 13 |
| XTZ-24 | `alterar_paquete` | Modo prueba: altera el password cifrado, el mensaje cifrado o el SHA-384 para demostrar las alertas del receptor. Con una opción no válida cancela el envío |
| XTZ-25 | `main` | Genera las llaves RSA del emisor (nuevas en cada arranque) y muestra su huella. Menú del emisor. Cualquier error (red, archivo, validación) se muestra y regresa al menú sin cerrar el programa |

### Contenido del paquete (JSON)
`nombre`, `mensaje_cifrado` (base64), `password_cifrado` (base64), `sha384_original`, `sha512_cifrado`, `blake2_password`, `llave_emisor` (PEM) y `firma` (base64).

## `src/receptor.py` — pasos 9 a 13

| ID | Función | Qué hace |
|---|---|---|
| XTZ-30 | `CARPETA_RECIBIDOS`, `borrar` | Carpeta donde se guardan los archivos recibidos y función para eliminarlos |
| XTZ-35 | `LARGO_HASHES`, `CAMPOS`, `leer_paquete` | Valida el paquete antes de tocar el disco: que sea JSON, que tenga exactamente los 8 campos, que todos sean texto válido, que cada hash sea hexadecimal con su largo correcto (96 o 128), que los datos cifrados y la firma sean base64 válido y que la llave del emisor sea RSA de 2048 bits o más |
| XTZ-36 | `limpiar_nombre` | Quita cualquier ruta del nombre, cambia por `_` los caracteres que no sean letras, números, `.`, `-` o `_`, corta el nombre a 100 caracteres y la extensión a 20 (sin perderla) y le agrega fecha y hora al inicio. Así no se sale de `recibidos`, no hay nombres prohibidos de Windows y no se sobrescriben archivos |
| XTZ-37 | `PAQUETES_RECIBIDOS` | Guarda el SHA-512 de cada paquete aceptado. Si llega uno repetido, se rechaza (protección contra repetición) |
| XTZ-44 | `llave_emisor_confirmada`, `PREGUNTA`, `validar_emisor` | Antes del paso 9: revisa que la firma sea válida con la llave que trae el paquete. Si esa llave no es la que ya se confirmó, muestra su huella y pregunta si es igual a la que muestra el emisor; si se contesta que no, rechaza el paquete. `PREGUNTA` permite una sola pregunta a la vez: si llega otra llave nueva mientras hay una pendiente, se rechaza sin preguntar. La pregunta se hace fuera de `CANDADO`, así que el emisor ya confirmado sigue enviando aunque nadie conteste. Así nadie puede mandar un paquete falso ni cambiar el nombre o los datos cifrados de uno real, y como esto pasa antes de descifrar, tampoco se puede usar el receptor para adivinar el contenido de un mensaje capturado |
| XTZ-31 | `recibir_paquete` | Llama a `leer_paquete`, revisa repetición, valida al emisor, arma las rutas y ejecuta los pasos. Si algo falla al descifrar, borra todo y alerta |
| XTZ-32 | `procesar_paquete`, `TAMANO_MAXIMO_EN_CONSOLA` | Guarda el archivo cifrado y ejecuta los pasos 9 a 13 en orden. Compara hashes con `hashes_iguales` y revisa que el password descifrado mida 32 bytes. Si es un mensaje de texto de máximo 10 000 bytes, lo muestra en pantalla (limpio con `texto_para_consola`); si es más largo, solo avisa que se guardó |
| XTZ-33 | (comentario en el paso 10) | Borrado pospuesto del archivo cifrado: ver la aclaración de abajo |
| XTZ-45 | `MAXIMO_CONEXIONES`, `MAXIMO_POR_IP`, `CUPOS`, `CANDADO`, `CONEXIONES_POR_IP`, `tomar_cupo`, `soltar_cupo` | Cada conexión se atiende en su propio hilo, con máximo 5 a la vez (`CUPOS`) y máximo 2 por equipo (`CONEXIONES_POR_IP`); las demás se cierran. `tomar_cupo` revisa los dos límites antes de lanzar el hilo y `soltar_cupo` libera el lugar al terminar. Recibir los datos sí pasa en paralelo, pero la validación de paquetes (firma y pasos 9 a 13) pasa de uno en uno (`CANDADO`), para que la consola no se mezcle |
| XTZ-34 | `atender` / `atender_en_hilo` / `main` | `main` genera las llaves, muestra la huella y la IP, avisa si el puerto está ocupado y lanza un hilo por conexión. `atender` pone el tiempo límite a cada conexión y entrega la llave o procesa el paquete. `atender_en_hilo` muestra cualquier error de una conexión y libera su cupo; el receptor sigue funcionando |

## Aclaración XTZ-33: cuándo se borra el archivo cifrado
La rúbrica dice que en el **paso 10** se descifra el password y se elimina el archivo cifrado. Pero el **paso 11** necesita ese archivo para validar su SHA-512, y el **paso 12** lo necesita para descifrar el mensaje.

**Decisión del equipo:** el archivo cifrado **no se borra en el paso 10**. Se borra en cuanto ya no hace falta: justo después de descifrar el mensaje (paso 12). Si alguna validación falla antes, se borra en ese momento. La validación final (SHA-384, paso 13) se hace sobre el archivo ya descifrado, como indicó el maestro.
