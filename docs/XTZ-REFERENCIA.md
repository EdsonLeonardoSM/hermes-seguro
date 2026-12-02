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
| XTZ-08 | `llave_publica_a_pem` / `pem_a_llave_publica` | Convierte la llave pública a texto PEM para mandarla por la red, y de regreso. Al leerla, rechaza llaves que no sean RSA o que midan menos de 2048 bits (`TAMANO_MINIMO_RSA`) |
| XTZ-41 | `huella_llave` | Huella de la llave pública: primeros 16 caracteres del SHA-256 del PEM, en grupos de 4 (ej. `544F EFEE 5097 C28F`). Se muestra en las dos pantallas para compararla |
| XTZ-09 | `cifrar_rsa` / `descifrar_rsa` | Cifra el password con la llave pública y lo descifra con la privada. Usa relleno OAEP con SHA-256 |

Camellia se importa desde `cryptography.hazmat.decrepit`: desde la versión 47 de la librería, Camellia se movió a ese módulo.

## `src/red.py` — comunicación entre equipos

| ID | Función | Qué hace |
|---|---|---|
| XTZ-10 | `PUERTO`, `TAMANO_BLOQUE`, `TAMANO_MAXIMO`, `TIEMPO_LIMITE`, `TIEMPO_MAXIMO_CONEXION` | Puerto TCP 5000, lectura de 64 KB, máximo 150 MB por conexión, 30 segundos de espera máxima sin recibir datos y 5 minutos (300 s) de duración máxima por conexión |
| XTZ-11 | `recibir_todo` | Lee de la conexión hasta que el otro lado termina de enviar. Si llegan más de `TAMANO_MAXIMO` bytes, corta con `ValueError`; si la conexión pasa de `TIEMPO_MAXIMO_CONEXION`, corta con `TimeoutError`. Lo usan el receptor y el emisor |
| XTZ-12 | `enviar_y_recibir` | Abre una conexión, envía los datos, avisa que terminó y espera la respuesta. Cada intercambio usa su propia conexión |
| XTZ-13 | `obtener_mac` | Hace un `ping` para que Windows resuelva la IP por ARP y luego lee la MAC con `arp -a <ip>`. Cada comando tiene 5 segundos máximo. Regresa la MAC en minúsculas con guiones, o `None`. Solo funciona si los equipos están en la misma red local |
| XTZ-14 | `obtener_mi_ip` | Muestra la IP local del receptor para que el emisor sepa a cuál conectarse. No envía datos a internet |
| XTZ-15 | `es_ip_valida` | Revisa que el texto sea una IPv4 válida (4 números de 0 a 255) con el módulo `ipaddress` |

## `src/emisor.py` — pasos 1 a 6

| ID | Función | Qué hace |
|---|---|---|
| XTZ-26 | `TAMANO_MAXIMO_ARCHIVO`, `pedir_ip`, `preguntar_si` | Límite de 100 MB por archivo. `pedir_ip` repite la pregunta hasta recibir una IP válida. `preguntar_si` hace una pregunta de sí/no |
| XTZ-20 | `a_base64` / `cambiar_un_byte` | Convierte bytes a texto base64 para el paquete JSON. `cambiar_un_byte` altera un bit (solo se usa en el modo prueba) |
| XTZ-27 | `pedir_llave` / `confirmar_huella` | Pide la llave pública (mensaje `PEDIR_LLAVE`) y la valida. `confirmar_huella` muestra la huella y pregunta si es igual a la del receptor |
| XTZ-21 | `conectar_con_receptor` | Paso 1: pide la IP, captura la MAC, pide la llave pública y la confirma con la huella. Si la huella no coincide, no continúa |
| XTZ-28 | `revisar_receptor` | Antes de cada envío: vuelve a leer la MAC y la compara con la del paso 1 (si cambió, cancela). Vuelve a pedir la llave; si cambió, pide confirmar la huella nueva |
| XTZ-22 | `capturar_contenido` | Paso 2: lee un mensaje escrito (no vacío) o un archivo de cualquier extensión (debe existir y pesar máximo 100 MB) |
| XTZ-23 | `armar_paquete` | Pasos 3 a 6: SHA-384, cifrado Camellia, cifrado RSA del password, SHA-512 y BLAKE2. Regresa el paquete a enviar |
| XTZ-24 | `alterar_paquete` | Modo prueba: altera el password cifrado, el mensaje cifrado o el SHA-384 para demostrar las alertas del receptor. Con una opción no válida cancela el envío |
| XTZ-25 | `main` | Menú del emisor. Cualquier error (red, archivo, validación) se muestra y regresa al menú sin cerrar el programa |

### Contenido del paquete (JSON)
`nombre`, `mensaje_cifrado` (base64), `password_cifrado` (base64), `sha384_original`, `sha512_cifrado`, `blake2_password`.

## `src/receptor.py` — pasos 9 a 13

| ID | Función | Qué hace |
|---|---|---|
| XTZ-30 | `CARPETA_RECIBIDOS`, `borrar` | Carpeta donde se guardan los archivos recibidos y función para eliminarlos |
| XTZ-35 | `LARGO_HASHES`, `CAMPOS`, `leer_paquete` | Valida el paquete antes de tocar el disco: que sea JSON, que tenga exactamente los 6 campos, que todos sean texto, que cada hash sea hexadecimal con su largo correcto (96 o 128) y que los datos cifrados sean base64 válido |
| XTZ-36 | `limpiar_nombre` | Quita cualquier ruta del nombre, cambia por `_` los caracteres que no sean letras, números, `.`, `-` o `_`, lo corta a 100 caracteres y le agrega fecha y hora al inicio. Así no se sale de `recibidos`, no hay nombres prohibidos de Windows y no se sobrescriben archivos |
| XTZ-37 | `PAQUETES_RECIBIDOS` | Guarda el SHA-512 de cada paquete aceptado. Si llega uno repetido, se rechaza (protección contra repetición) |
| XTZ-31 | `recibir_paquete` | Llama a `leer_paquete`, revisa repetición, arma las rutas y ejecuta los pasos. Si algo falla al descifrar, borra todo y alerta |
| XTZ-32 | `procesar_paquete` | Guarda el archivo cifrado y ejecuta los pasos 9 a 13 en orden. Compara hashes con `hashes_iguales` y revisa que el password descifrado mida 32 bytes |
| XTZ-33 | (comentario en el paso 10) | Borrado pospuesto del archivo cifrado: ver la aclaración de abajo |
| XTZ-34 | `atender` / `main` | `main` genera las llaves, muestra la huella y la IP, y avisa si el puerto está ocupado. `atender` pone el tiempo límite a cada conexión y entrega la llave o procesa el paquete. Cualquier error de una conexión se muestra y el receptor sigue funcionando |

## Aclaración XTZ-33: cuándo se borra el archivo cifrado
La rúbrica dice que en el **paso 10** se descifra el password y se elimina el archivo cifrado. Pero el **paso 11** necesita ese archivo para validar su SHA-512, y el **paso 12** lo necesita para descifrar el mensaje.

**Decisión del equipo:** el archivo cifrado **no se borra en el paso 10**. Se borra en cuanto ya no hace falta: justo después de descifrar el mensaje (paso 12). Si alguna validación falla antes, se borra en ese momento. La validación final (SHA-384, paso 13) se hace sobre el archivo ya descifrado, como indicó el maestro.
