# Referencia de documentación segura XTZ — Hermes

El código fuente no lleva comentarios que expliquen cómo funciona la seguridad del sistema. Cada bloque importante solo tiene un identificador corto `[XTZ-XX]`, y la explicación vive en este documento. Así, quien tenga acceso solo al código no recibe una guía del funcionamiento interno.

## `src/cripto.py` — algoritmos criptográficos

| ID | Función | Qué hace |
|---|---|---|
| XTZ-01 | `hash_sha384` | Calcula el SHA-384 (hexadecimal) del mensaje original. Lo usa el emisor (paso 3) y el receptor (paso 13) |
| XTZ-02 | `hash_sha512` | Calcula el SHA-512 del mensaje ya cifrado (pasos 5 y 11) |
| XTZ-03 | `hash_blake2` | Calcula el BLAKE2b del password cifrado con RSA (pasos 6 y 9) |
| XTZ-04 | `generar_password` | Genera un password aleatorio de 32 bytes (256 bits) con `os.urandom`. Se crea uno nuevo en cada envío |
| XTZ-05 | `cifrar_camellia` | Cifra con Camellia-256 en modo CBC. Agrega relleno PKCS7 y un IV aleatorio de 16 bytes, que va pegado al inicio del resultado |
| XTZ-06 | `descifrar_camellia` | Separa el IV (primeros 16 bytes), descifra y quita el relleno PKCS7 |
| XTZ-07 | `generar_llaves_rsa` | Genera el par de llaves RSA de 2048 bits (exponente 65537) |
| XTZ-08 | `llave_publica_a_pem` / `pem_a_llave_publica` | Convierte la llave pública a texto PEM para mandarla por la red, y de regreso |
| XTZ-09 | `cifrar_rsa` / `descifrar_rsa` | Cifra el password con la llave pública y lo descifra con la privada. Usa relleno OAEP con SHA-256 |

Camellia se importa desde `cryptography.hazmat.decrepit`: desde la versión 47 de la librería, Camellia se movió a ese módulo.

## `src/red.py` — comunicación entre equipos

| ID | Función | Qué hace |
|---|---|---|
| XTZ-10 | `PUERTO`, `TAMANO_BLOQUE` | Puerto TCP 5000 y tamaño de lectura de 64 KB |
| XTZ-11 | `recibir_todo` | Lee de la conexión hasta que el otro lado termina de enviar |
| XTZ-12 | `enviar_y_recibir` | Abre una conexión, envía los datos, avisa que terminó y espera la respuesta. Cada intercambio usa su propia conexión |
| XTZ-13 | `obtener_mac` | Hace un `ping` para que Windows resuelva la IP por ARP y luego lee la MAC con `arp -a <ip>`. Solo funciona si los equipos están en la misma red local |
| XTZ-14 | `obtener_mi_ip` | Muestra la IP local del receptor para que el emisor sepa a cuál conectarse. No envía datos a internet |

## `src/emisor.py` — pasos 1 a 6

| ID | Función | Qué hace |
|---|---|---|
| XTZ-20 | `a_base64` / `cambiar_un_byte` | Convierte bytes a texto base64 para el paquete JSON. `cambiar_un_byte` altera un bit (solo se usa en el modo prueba) |
| XTZ-21 | `conectar_con_receptor` | Paso 1: pide la IP, captura la MAC y pide la llave pública (mensaje `PEDIR_LLAVE`) |
| XTZ-22 | `capturar_contenido` | Paso 2: lee un mensaje escrito o un archivo de cualquier extensión |
| XTZ-23 | `armar_paquete` | Pasos 3 a 6: SHA-384, cifrado Camellia, cifrado RSA del password, SHA-512 y BLAKE2. Regresa el paquete a enviar |
| XTZ-24 | `alterar_paquete` | Modo prueba: altera el password cifrado, el mensaje cifrado o el SHA-384 para demostrar las alertas del receptor |
| XTZ-25 | `main` | Menú del emisor |

### Contenido del paquete (JSON)
`nombre`, `mensaje_cifrado` (base64), `password_cifrado` (base64), `sha384_original`, `sha512_cifrado`, `blake2_password`.

## `src/receptor.py` — pasos 9 a 13

| ID | Función | Qué hace |
|---|---|---|
| XTZ-30 | `CARPETA_RECIBIDOS`, `borrar` | Carpeta donde se guardan los archivos recibidos y función para eliminarlos |
| XTZ-31 | `recibir_paquete` | Lee el JSON, limpia el nombre del archivo (evita rutas como `..\..\`) y, si algo falla al descifrar, borra todo y alerta |
| XTZ-32 | `procesar_paquete` | Guarda el archivo cifrado y ejecuta los pasos 9 a 13 en orden |
| XTZ-33 | (comentario en el paso 10) | Borrado pospuesto del archivo cifrado: ver la aclaración de abajo |
| XTZ-34 | `main` | Genera las llaves RSA, muestra la IP y atiende conexiones: entrega la llave pública o procesa paquetes |

## Aclaración XTZ-33: cuándo se borra el archivo cifrado
La rúbrica dice que en el **paso 10** se descifra el password y se elimina el archivo cifrado. Pero el **paso 11** necesita ese archivo para validar su SHA-512, y el **paso 12** lo necesita para descifrar el mensaje.

**Decisión del equipo:** el archivo cifrado **no se borra en el paso 10**. Se borra en cuanto ya no hace falta: justo después de descifrar el mensaje (paso 12). Si alguna validación falla antes, se borra en ese momento. La validación final (SHA-384, paso 13) se hace sobre el archivo ya descifrado, como indicó el maestro.
