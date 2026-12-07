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
   - 1.1 [Introducción de Diana Ruth Gutiérrez Márquez](#11-introducción-de-diana-ruth-gutiérrez-márquez)
   - 1.2 [Introducción de Alonso Herrera Benavides](#12-introducción-de-alonso-herrera-benavides)
   - 1.3 [Introducción de Edson Leonardo Sánchez Montalvo](#13-introducción-de-edson-leonardo-sánchez-montalvo)
2. [Objetivo](#2-objetivo)
   - 2.1 [Objetivo general](#21-objetivo-general)
   - 2.2 [Objetivos específicos](#22-objetivos-específicos)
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
   - 4.1 [Conclusión de Diana Ruth Gutiérrez Márquez](#41-conclusión-de-diana-ruth-gutiérrez-márquez)
   - 4.2 [Conclusión de Alonso Herrera Benavides](#42-conclusión-de-alonso-herrera-benavides)
   - 4.3 [Conclusión de Edson Leonardo Sánchez Montalvo](#43-conclusión-de-edson-leonardo-sánchez-montalvo)
5. [Bibliografía](#5-bibliografía)

---

## 1. Introducción

### 1.1 Introducción de Diana Ruth Gutiérrez Márquez

La criptografía constituye uno de los principales fundamentos de la seguridad informática moderna. Su aplicación se encuentra presente en actividades cotidianas como las operaciones bancarias, el almacenamiento de información, el inicio de sesión en plataformas digitales y el intercambio de archivos. Aunque estos procesos suelen realizarse de manera transparente para el usuario, detrás de ellos existen algoritmos y protocolos encargados de reducir la posibilidad de que la información sea consultada o alterada por personas no autorizadas.

Uno de los principales retos al desarrollar un sistema de comunicación segura consiste en encontrar un equilibrio entre la eficiencia, la protección de los datos y la confiabilidad de los mecanismos utilizados. Para resolver este problema, es posible recurrir a la criptografía híbrida, un modelo que combina diferentes tipos de cifrado para aprovechar sus características individuales. Asimismo, las funciones hash complementan este modelo al proporcionar mecanismos que permiten comprobar si la información ha sufrido modificaciones.

Bajo este planteamiento surge Hermes, un proyecto desarrollado con el propósito de aplicar los conocimientos adquiridos durante el curso de ciberseguridad en un entorno de comunicación real. Su funcionamiento se basa en el uso de Camellia como algoritmo de cifrado simétrico, RSA como mecanismo de protección de la contraseña y las funciones SHA-384, SHA-512 y BLAKE2 como herramientas de comprobación de integridad. Estos elementos trabajan de manera conjunta para establecer un proceso de envío, recepción y validación de información.

El desarrollo de Hermes permitió experimentar directamente con los procedimientos necesarios para construir una aplicación que incorpore mecanismos de seguridad informática. Más allá de conocer el funcionamiento individual de los algoritmos, el proyecto ayudó a comprender cómo integrarlos dentro de una misma arquitectura, cómo gestionar los errores durante la comunicación y cómo responder ante posibles alteraciones de los datos. De esta manera, se fortalecieron tanto los conocimientos teóricos de criptografía como las habilidades prácticas de programación y desarrollo de software seguro.

### 1.2 Introducción de Alonso Herrera Benavides

El crecimiento de las tecnologías de comunicación ha facilitado el intercambio de información entre dispositivos, permitiendo realizar actividades académicas, laborales y personales de manera más eficiente. Sin embargo, esta facilidad también ha generado nuevos riesgos relacionados con la exposición de datos, el acceso no autorizado y la manipulación de información. Incluso dentro de una red local, existen vulnerabilidades que pueden ser aprovechadas por terceros, por lo que resulta necesario implementar mecanismos que permitan proteger la información desde su origen hasta su destino.

A lo largo del curso de ciberseguridad estudiamos diferentes métodos criptográficos que permiten disminuir estos riesgos. Entre ellos se encuentran los algoritmos de cifrado simétrico y asimétrico, las funciones de resumen criptográfico y los mecanismos de verificación de información. La combinación de estas técnicas permite aprovechar las ventajas de cada una y establecer diferentes niveles de protección durante una comunicación.

Como resultado de los conocimientos adquiridos, desarrollamos Hermes, una aplicación orientada a la transferencia segura de mensajes y archivos entre equipos conectados a una misma red. El sistema utiliza el algoritmo Camellia para cifrar la información y RSA para proteger la contraseña utilizada durante dicho proceso. Además, incorpora las funciones SHA-384, SHA-512 y BLAKE2 para verificar la integridad de los datos en diferentes etapas de la transmisión y detectar posibles modificaciones.

La realización de este proyecto permitió comprender la importancia de incorporar medidas de seguridad desde el diseño de una aplicación. También representó una oportunidad para identificar posibles vulnerabilidades, implementar mecanismos de prevención y reconocer que la protección de la información requiere tanto de herramientas criptográficas confiables como de una correcta implementación de estas.

### 1.3 Introducción de Edson Leonardo Sánchez Montalvo

Hoy casi toda la información que compartimos viaja por una red: mensajes, documentos, fotos, contraseñas. Cuando dos computadoras se comunican, lo normal es que los datos pasen por equipos que no controlamos, como un router, un punto de acceso WiFi u otras computadoras de la misma red, y cualquiera de ellos podría leerlos o modificarlos sin que nos demos cuenta. Por eso la seguridad de la información se apoya en tres propiedades básicas: la **confidencialidad**, que solo el destinatario pueda leer el mensaje; la **integridad**, que el mensaje llegue exactamente como se envió; y la **autenticidad**, tener la certeza de con quién nos estamos comunicando.

Durante el curso estudiamos las herramientas que permiten garantizar estas propiedades: el cifrado simétrico, el cifrado asimétrico, las funciones hash y las firmas digitales, además de los ataques que buscan romperlas, como la intercepción, la suplantación de identidad o la repetición de mensajes. Cada herramienta resuelve una parte del problema, pero ninguna lo resuelve sola. El cifrado simétrico es rápido pero necesita que las dos partes compartan una llave; el asimétrico resuelve cómo compartirla, pero es lento para datos grandes; y un hash detecta cambios, pero no dice quién hizo el cambio.

En este proyecto desarrollamos **Hermes**, un sistema que combina estas herramientas para enviar mensajes y archivos entre dos computadoras de la misma red. El mensaje se cifra con Camellia, el password de ese cifrado se protege con RSA, y tres funciones hash distintas, SHA-384, SHA-512 y BLAKE2, permiten al receptor comprobar, paso por paso, que nada fue alterado en el camino. Si algo no coincide, el receptor alerta y borra el mensaje.

Para mí, lo más valioso de este proyecto fue pasar de la teoría a un sistema que funciona entre dos equipos reales. Al implementarlo nos dimos cuenta de que la seguridad no depende solo de elegir buenos algoritmos, sino también de validar todo lo que llega por la red, de pensar en cómo un atacante podría abusar de cada parte del programa y de mantener el código lo bastante simple para poder revisarlo y corregirlo.

---

## 2. Objetivo

### 2.1 Objetivo general

Desarrollar un sistema que permita enviar mensajes y archivos entre dos computadoras de una misma red de forma confidencial e íntegra. Para lograrlo se combinan el cifrado simétrico Camellia, el cifrado asimétrico RSA y las funciones hash SHA-384, SHA-512 y BLAKE2, aplicando lo visto durante el curso.

### 2.2 Objetivos específicos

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

- El cifrado simétrico con Camellia es rápido, pero las dos partes necesitan el mismo password.
- El cifrado asimétrico con RSA resuelve cómo compartir ese password sin enviarlo en claro.
- El mensaje se cifra con Camellia y solo el password, de 32 bytes, se cifra con RSA.

**Características:**

- Envío de mensajes escritos o de archivos de cualquier extensión, como PDF, imágenes o ZIP.
- Cifrado híbrido: Camellia-256 para el contenido y RSA-2048 para el password.
- Tres hashes de integridad: SHA-384 del mensaje original, SHA-512 del mensaje cifrado y BLAKE2 del password cifrado.
- Captura de la dirección MAC del receptor.
- El receptor valida cada hash; si algo no coincide, alerta y borra el mensaje.
- Modo prueba en el emisor para alterar el paquete a propósito y ver las alertas.
- Validación de todo lo que entra: paquetes, nombres de archivo, IP, llaves y archivos. Ningún dato mal formado cierra los programas.
- Huella de la llave pública para confirmar que se habla con el receptor correcto, y revisión de la MAC antes de cada envío.
- Firma digital RSA-PSS del emisor: el receptor solo acepta paquetes firmados por el emisor cuya huella confirmó.
- Rechazo de paquetes repetidos.
- Tiempos y tamaños máximos en cada conexión: ningún envío puede dejar al receptor esperando para siempre.
- Interfaz de consola con menú.

**Algoritmos utilizados:**

| Uso | Algoritmo | Detalle |
|---|---|---|
| Cifrar el mensaje | Camellia | Llave de 256 bits, modo CBC, IV aleatorio, relleno PKCS7 |
| Cifrar el password | RSA | 2048 bits, relleno OAEP con SHA-256 |
| Integridad del mensaje original | SHA-384 | Se calcula en el emisor y se valida al final en el receptor |
| Integridad del mensaje cifrado | SHA-512 | Incluye el IV |
| Integridad del password cifrado | BLAKE2b | Se valida antes de descifrar el password |
| Autenticidad del emisor | RSA-PSS | 2048 bits y SHA-256. Firma el nombre, el SHA-512 y el BLAKE2 |

### 3.2 Tecnologías utilizadas

| Tecnología | Uso |
|---|---|
| Python 3.10 o mayor | Lenguaje del sistema |
| cryptography 47.0 o mayor | Camellia, RSA, relleno PKCS7 y OAEP, firma RSA-PSS |
| hashlib, librería estándar | SHA-384, SHA-512 y BLAKE2b |
| socket, librería estándar | Comunicación TCP entre emisor y receptor por el puerto 5000 |
| subprocess con los comandos ping y arp | Captura de la dirección MAC de la contraparte |
| json y base64, librería estándar | Empaquetado de los datos que viajan por la red |

En la versión actual de cryptography, Camellia está en el módulo cryptography.hazmat.decrepit. Se movió ahí desde la versión 47, por eso se pide esa versión como mínima.

### 3.3 Arquitectura

| Módulo | Responsabilidad |
|---|---|
| src/cripto.py | Funciones criptográficas: hashes, Camellia, RSA y firma RSA-PSS |
| src/red.py | Envío y recepción por sockets, captura de MAC e IP local |
| src/emisor.py | Pasos 1 a 6 de la rúbrica y modo prueba |
| src/receptor.py | Pasos 9 a 13 de la rúbrica |

**Estructura del proyecto:**

| Archivo o carpeta | Contenido |
|---|---|
| src/cripto.py | Hashes, Camellia, RSA, firma y huella de la llave |
| src/red.py | Conexión por sockets, MAC, IP y límites de red |
| src/emisor.py | Programa del emisor |
| src/receptor.py | Programa del receptor |
| docs/DOCUMENTACION.md | Documento del proyecto en formato Markdown |
| docs/XTZ-REFERENCIA.md | Referencia de la documentación segura en formato Markdown |
| requirements.txt | Dependencias de Python: cryptography 47 o mayor |
| recibidos | Carpeta que crea el receptor para guardar los archivos recibidos |
| README.md | Descripción del proyecto, instalación y uso |

**Flujo de la comunicación:**

1. El receptor genera su par de llaves RSA de 2048 bits.
2. El emisor genera su propio par de llaves RSA de 2048 bits para firmar.
3. Paso 1: el emisor pide la IP del receptor, captura su MAC y le pide su llave pública.
4. El receptor responde con su llave pública en formato PEM.
5. El emisor valida la llave y se compara su huella con la que muestra el receptor.
6. Pasos 2 y 3: el emisor captura el mensaje o archivo y calcula el SHA-384 del original.
7. Paso 4: el emisor cifra el mensaje con Camellia usando un password aleatorio y cifra ese password con RSA usando la llave pública del receptor.
8. Pasos 5 y 6: el emisor calcula el SHA-512 del mensaje cifrado y el BLAKE2 del password cifrado.
9. El emisor firma el nombre y los dos hashes con su llave privada y envía el paquete junto con su llave pública y la firma.
10. El receptor valida la firma y confirma la huella del emisor.
11. Pasos 9 a 11: el receptor valida el BLAKE2, descifra el password y valida el SHA-512.
12. Pasos 12 y 13: el receptor descifra el mensaje y valida el SHA-384.
13. El receptor regresa el resultado al emisor: sistema listo o alerta.

Cada intercambio usa su propia conexión TCP: una para pedir la llave pública y otra para enviar el paquete. El receptor genera un par de llaves nuevo cada vez que se inicia; la llave privada solo existe en memoria y nunca se guarda en disco ni se envía. Al iniciar, el receptor muestra la **huella** de su llave pública para que el emisor la compare. Antes de cada envío, el emisor vuelve a pedir la llave, así que reiniciar el receptor no rompe la comunicación.

El emisor también genera su propio par de llaves RSA al iniciar y muestra su huella. Con su llave privada firma cada paquete, y el receptor confirma la huella de la llave del emisor en el primer envío. Así cada lado confirma la identidad del otro.

El receptor atiende las conexiones de una en una: termina con una antes de aceptar la siguiente. Cada conexión tiene un tiempo límite, así que ninguna puede bloquearlo para siempre. [XTZ-34]

### 3.4 Emisor

| Paso | Rúbrica | Implementación | ID |
|---|---|---|---|
| 1 | Intercambio y red, 8 puntos | Pide la IP del receptor y la vuelve a pedir si no es una IPv4 válida. Hace un ping para que el sistema resuelva la dirección por ARP y lee la MAC con arp -a seguido de la IP del receptor. Después solicita la llave pública RSA al receptor, revisa que sea RSA de al menos 2048 bits y pide confirmar que su huella es igual a la que muestra el receptor. | XTZ-13, XTZ-15, XTZ-21, XTZ-27 |
| 2 | Captura de contenido, 5 puntos | Permite escribir un mensaje, que no puede estar vacío, o indicar la ruta de un archivo de cualquier extensión que exista y pese máximo 100 MB. El archivo se lee en binario. | XTZ-22 |
| 3 | Hash del mensaje, 5 puntos | SHA-384 del contenido original. | XTZ-01 |
| 4 | Cifrado simétrico, 16 puntos | Se genera un password aleatorio de 256 bits. El mensaje se cifra con Camellia-256 en modo CBC con IV aleatorio y relleno PKCS7. El password se cifra con RSA-OAEP usando la llave pública recibida. | XTZ-04, XTZ-05, XTZ-09 |
| 5 | Hash del mensaje cifrado, 5 puntos | SHA-512 del mensaje cifrado, que incluye el IV. | XTZ-02 |
| 6 | Hash del password cifrado, 5 puntos | BLAKE2b del password cifrado. | XTZ-03 |

El password nunca se muestra en pantalla ni viaja sin cifrar. Se genera uno nuevo en cada envío, así que dos envíos del mismo archivo producen resultados cifrados distintos.

**Firma digital del emisor.** Después del paso 6, el emisor firma con su llave privada, usando RSA-PSS con SHA-256, el nombre del archivo, el SHA-512 del mensaje cifrado y el BLAKE2 del password cifrado. El paquete lleva la firma y la llave pública del emisor. Como el receptor revisa en los pasos 9 y 11 que esos hashes correspondan a los datos, la firma protege también el mensaje cifrado y el password cifrado. El SHA-384 no se firma a propósito: cambiarlo solo hace que el receptor rechace el mensaje, y así el modo prueba puede demostrar el paso 13. [XTZ-42] [XTZ-43]

**Revisión antes de cada envío.** El emisor vuelve a leer la MAC del receptor y la compara con la del paso 1; si cambió, cancela el envío porque alguien podría estar suplantando al receptor. Si en el paso 1 se obtuvo la MAC pero ahora no se puede leer, avisa y pregunta si se envía de todos modos. También vuelve a pedir la llave pública; si cambió, por ejemplo porque se reinició el receptor, pide confirmar la huella nueva. [XTZ-28]

**Modo prueba.** Para demostrar las validaciones del receptor, el emisor puede alterar el paquete antes de enviarlo: [XTZ-24]

- Alterar el password cifrado: falla la validación BLAKE2 del paso 9.
- Alterar el mensaje cifrado: falla la validación SHA-512 del paso 11.
- Alterar el hash SHA-384: falla la validación final del paso 13.

### 3.5 Receptor y validación

Al recibir el paquete, el receptor primero revisa su formato, como se explica en la sección 3.8. Después valida al emisor: [XTZ-44]

- Revisa que la firma sea válida. Si no lo es, rechaza el paquete, porque alguien cambió el nombre, los hashes o los datos cifrados.
- Si la llave del emisor es nueva, porque es el primer envío o porque el emisor se reinició, muestra su huella y pregunta si es igual a la que muestra el emisor. Si se contesta que no, rechaza el paquete.

Esta validación ocurre antes de descifrar nada. Así, un atacante no puede mandar paquetes modificados para ir adivinando el contenido de un mensaje capturado a partir de las respuestas del receptor. A este ataque se le conoce como oráculo de relleno sobre CBC.

Si todo es correcto, el receptor guarda el mensaje cifrado como archivo en la carpeta recibidos, con el nombre fecha_nombre.cifrado, y ejecuta los pasos en orden: [XTZ-32]

| Paso | Rúbrica | Implementación | Si falla |
|---|---|---|---|
| 9 | Validación BLAKE2, 5 puntos | Calcula el BLAKE2b del password cifrado recibido y lo compara con el enviado | Avisa “comunicación alterada” y borra el archivo cifrado |
| 10 | Extracción, 6 puntos | Descifra el password con la llave privada RSA y revisa que mida 32 bytes | Alerta y borra |
| 11 | Validación SHA-512, 5 puntos | Lee el archivo cifrado y compara su SHA-512 | Muestra “error” y borra el archivo cifrado |
| 12 | Descifrado, 6 puntos | Descifra el mensaje con Camellia y el password obtenido con la llave privada; guarda el resultado y elimina el archivo cifrado | Alerta y borra |
| 13 | Validación SHA-384 final, 5 puntos | Compara el SHA-384 del archivo descifrado con el del original | Avisa “vulneración” y borra el archivo descifrado |

Si todo es correcto, el receptor muestra **“SISTEMA LISTO: integridad confirmada”**. Si el contenido es un mensaje de texto de máximo 10 000 bytes, lo muestra en pantalla y cambia por ? los caracteres de control, para que el texto no pueda alterar la consola. Si es más largo, solo avisa que quedó en el archivo. El resultado también se envía de regreso al emisor. [XTZ-16]

**Aclaración sobre el borrado del archivo cifrado.** La rúbrica indica que en el paso 10 se elimina el archivo cifrado. Sin embargo, el paso 11 necesita ese archivo para validar su SHA-512 y el paso 12 lo necesita para descifrar el mensaje. Por eso el equipo decidió no borrarlo en el paso 10: se elimina en cuanto deja de ser necesario, justo después de descifrar el mensaje en el paso 12, o antes si alguna validación falla. La validación final SHA-384 se realiza sobre el archivo ya descifrado, como indicó el docente. [XTZ-33]

**Nombre del archivo.** El receptor solo conserva el nombre del archivo y descarta cualquier ruta, por ejemplo ..\\..\\archivo. Además cambia por _ los caracteres no permitidos, recorta los nombres muy largos sin perder la extensión y agrega la fecha y hora al inicio, por ejemplo 20261201-170534-872762_foto.png. Así nadie puede escribir fuera de la carpeta recibidos ni sobrescribir un archivo recibido antes. [XTZ-36]

Las comparaciones de hashes se hacen con hmac.compare_digest, que tarda lo mismo sin importar en qué carácter difieren los hashes. [XTZ-40]

### 3.6 Formato del paquete

El paquete viaja como JSON. Los datos binarios van en base64:

| Campo | Contenido |
|---|---|
| nombre | Nombre del archivo; si es texto, mensaje.txt |
| mensaje_cifrado | IV más el mensaje cifrado con Camellia, en base64 |
| password_cifrado | Password cifrado con RSA, en base64 |
| sha384_original | SHA-384 del mensaje original, en hexadecimal |
| sha512_cifrado | SHA-512 del mensaje cifrado, en hexadecimal |
| blake2_password | BLAKE2b del password cifrado, en hexadecimal |
| llave_emisor | Llave pública RSA del emisor en formato PEM |
| firma | Firma RSA-PSS del nombre, sha512_cifrado y blake2_password, en base64 |

### 3.7 Documentación segura

Para cumplir el punto 14 de la rúbrica, el código fuente **no contiene comentarios que expliquen el funcionamiento de la seguridad**. Cada bloque relevante tiene solo un identificador corto con la forma [XTZ-XX], y su explicación está en este documento y en el archivo docs/XTZ-REFERENCIA.md. Quien obtenga solo el código no recibe una guía de cómo están construidos los mecanismos de protección.

**Tabla de identificadores:**

| ID | Módulo | Elemento | Descripción |
|---|---|---|---|
| XTZ-01 | cripto | hash_sha384 | SHA-384 del mensaje original, pasos 3 y 13 |
| XTZ-02 | cripto | hash_sha512 | SHA-512 del mensaje cifrado, pasos 5 y 11 |
| XTZ-03 | cripto | hash_blake2 | BLAKE2b del password cifrado, pasos 6 y 9 |
| XTZ-04 | cripto | TAMANO_PASSWORD, generar_password | Password aleatorio de 32 bytes por envío |
| XTZ-05 | cripto | cifrar_camellia | Camellia-256-CBC, IV aleatorio de 16 bytes al inicio, relleno PKCS7 |
| XTZ-06 | cripto | descifrar_camellia | Separa el IV, descifra y quita el relleno |
| XTZ-07 | cripto | generar_llaves_rsa | Par de llaves RSA de 2048 bits, exponente 65537 |
| XTZ-08 | cripto | llave_publica_a_pem, pem_a_llave_publica | Conversión de la llave pública a texto PEM y de regreso; rechaza llaves que no sean RSA de 2048 bits o más |
| XTZ-09 | cripto | cifrar_rsa, descifrar_rsa | RSA con relleno OAEP y SHA-256 |
| XTZ-40 | cripto | hashes_iguales | Comparación de hashes en tiempo constante |
| XTZ-41 | cripto | huella_llave | Huella de 128 bits de la llave pública para compararla en las dos pantallas |
| XTZ-42 | cripto | texto_firmado, firmar, firma_valida | Firma digital RSA-PSS con SHA-256 |
| XTZ-10 | red | PUERTO, TAMANO_BLOQUE, TAMANO_MAXIMO, TIEMPO_LIMITE, TIEMPO_MAXIMO_CONEXION, TIEMPO_ESPERA_RESPUESTA | Puerto 5000, bloques de 64 KB, máximo 150 MB, 30 s de espera sin datos, 15 minutos por conexión y 2 minutos de espera por la respuesta |
| XTZ-11 | red | recibir_todo | Lee hasta que el otro lado termina de enviar, sin pasar del tamaño ni del tiempo máximo |
| XTZ-12 | red | enviar_y_recibir | Una conexión por intercambio: envía, cierra escritura y espera respuesta |
| XTZ-13 | red | obtener_mac | ping y arp -a para obtener la MAC de la contraparte |
| XTZ-14 | red | obtener_mi_ip | IP local del receptor para mostrarla en pantalla |
| XTZ-15 | red | es_ip_valida | Validación de la IP escrita por el usuario |
| XTZ-16 | red | texto_para_consola | Texto recibido por la red sin caracteres de control antes de mostrarlo |
| XTZ-20 | emisor | a_base64, cambiar_un_byte | Conversión a base64 y alteración de un bit para el modo prueba |
| XTZ-21 | emisor | conectar_con_receptor | Paso 1 |
| XTZ-22 | emisor | capturar_contenido | Paso 2 |
| XTZ-23 | emisor | armar_paquete | Pasos 3 a 6 |
| XTZ-43 | emisor | firma en armar_paquete | Firma del paquete con la llave privada del emisor |
| XTZ-24 | emisor | alterar_paquete | Modo prueba |
| XTZ-25 | emisor | main | Llaves del emisor y menú |
| XTZ-26 | emisor | TAMANO_MAXIMO_ARCHIVO, pedir_ip, preguntar_si | Límite de archivo y preguntas validadas al usuario |
| XTZ-27 | emisor | pedir_llave, confirmar_huella | Petición, validación y confirmación de la llave pública |
| XTZ-28 | emisor | revisar_receptor | Revisión de MAC y llave antes de cada envío |
| XTZ-30 | receptor | CARPETA_RECIBIDOS, borrar | Carpeta de recepción y eliminación de archivos |
| XTZ-31 | receptor | recibir_paquete | Validación del emisor, revisión de repetición y manejo de errores de descifrado |
| XTZ-32 | receptor | procesar_paquete | Pasos 9 a 13 |
| XTZ-33 | receptor | comentario del paso 10 | Borrado pospuesto del archivo cifrado, ver sección 3.5 |
| XTZ-34 | receptor | atender, main | Generación de llaves y atención de conexiones, de una en una, sin que el receptor se cierre |
| XTZ-35 | receptor | leer_paquete | Validación del formato del paquete |
| XTZ-36 | receptor | limpiar_nombre | Nombre de archivo seguro y único |
| XTZ-37 | receptor | PAQUETES_RECIBIDOS | Protección contra repetición de paquetes |
| XTZ-44 | receptor | validar_emisor | Validación de la firma y confirmación de la llave del emisor |

### 3.8 Validaciones de seguridad

Además de los pasos de la rúbrica, el sistema valida toda la información que recibe, ya sea del usuario o de la red. La regla es: **nada se usa sin revisarlo primero, y ningún error cierra el programa.**

**Receptor**

| Amenaza | Validación | ID |
|---|---|---|
| Paquete que no es JSON, al que le faltan o sobran campos, o que trae números en vez de texto | Se revisa el formato completo antes de guardar nada; si falla, se rechaza con alerta | XTZ-35 |
| Hashes falsos o mal formados | Cada hash debe ser hexadecimal con su largo exacto: 96 caracteres para SHA-384 y 128 para SHA-512 y BLAKE2 | XTZ-35 |
| Datos cifrados que no son base64 | Se decodifican en modo estricto con validate=True | XTZ-35 |
| Nombre de archivo malicioso: .., rutas, ?, CON o vacío | Se limpia el nombre y se le agrega fecha y hora | XTZ-36 |
| Repetición de un paquete capturado, conocida como replay | Se guarda el SHA-512 de cada paquete aceptado y se rechazan los repetidos | XTZ-37 |
| Paquete falso armado por alguien que conoce la llave pública del receptor | El paquete debe estar firmado por el emisor cuya huella se confirmó | XTZ-44 |
| Cambio del nombre o la extensión del archivo en el camino | El nombre va dentro de lo firmado | XTZ-43, XTZ-44 |
| Paquetes modificados para adivinar un mensaje capturado, conocido como oráculo de relleno CBC | La firma se valida antes de descifrar | XTZ-44 |
| Password de un tamaño distinto al esperado | Después de descifrarlo, debe medir 32 bytes | XTZ-32 |
| Ataque de tiempo al comparar hashes | Comparación en tiempo constante | XTZ-40 |
| Conexión que no envía nada y congela al receptor | Cada conexión tiene 30 s máximo de espera sin datos | XTZ-10, XTZ-34 |
| Conexión que manda un byte cada pocos segundos para no soltarse nunca | Cada conexión dura máximo 15 minutos en total | XTZ-10, XTZ-11 |
| Copia alterada de un paquete legítimo enviada antes que el original, para que el original se rechace como repetido | Un paquete solo cuenta como recibido si pasa todos los pasos | XTZ-37 |
| Envío gigante para llenar la memoria | Máximo 150 MB por conexión | XTZ-11 |
| Mensaje de texto enorme que congela la consola | Solo se muestran en pantalla los mensajes de máximo 10 000 bytes | XTZ-32 |
| Mensaje con caracteres de control que borran la pantalla o escriben textos falsos | Se cambian por ? antes de mostrarlo | XTZ-16 |
| Conexión cortada a medio envío o cualquier error inesperado | Se descarta esa conexión y el receptor sigue escuchando | XTZ-34 |
| Puerto ocupado por otro programa | Mensaje claro en vez de error | XTZ-34 |
| Equipo sin red al iniciar | Se muestra 127.0.0.1 en vez de cerrar el programa | XTZ-14 |

**Emisor**

| Amenaza | Validación | ID |
|---|---|---|
| IP mal escrita | Se vuelve a pedir hasta que sea una IPv4 válida | XTZ-15, XTZ-26 |
| Llave pública falsa, débil o de un tipo no soportado | Debe ser RSA de 2048 bits o más; si no, se muestra el error sin cerrar el programa | XTZ-08 |
| Hombre en medio: alguien entrega su propia llave | El usuario compara la huella de la llave con la que muestra el receptor | XTZ-27, XTZ-41 |
| Suplantación por ARP spoofing | Antes de cada envío se compara la MAC con la del paso 1; si no se puede leer, se avisa y se pregunta antes de enviar | XTZ-28 |
| Reinicio del receptor con llaves nuevas | Se pide la llave antes de cada envío y se confirma la huella nueva | XTZ-28 |
| Mensaje vacío, archivo inexistente o de más de 100 MB | Se rechaza y se regresa al menú | XTZ-22 |
| Opción no válida en el menú o en el modo prueba | Se avisa y no se envía nada | XTZ-24, XTZ-25 |
| ping o arp que no responden | 5 segundos máximo por comando | XTZ-13 |
| Receptor falso que responde con datos gigantes o muy lentos | Las mismas reglas de 150 MB y 15 minutos se aplican a lo que recibe el emisor | XTZ-11 |
| Receptor falso que responde con caracteres de control o un texto enorme | Solo se muestran los primeros 1000 bytes de la respuesta, sin caracteres de control | XTZ-16 |

**Límites conocidos**

- La seguridad depende de que las personas comparen de verdad las huellas: la del receptor en el emisor y la del emisor en el receptor. Si alguien contesta s sin comparar, un tercero podría hacerse pasar por cualquiera de los dos.
- El receptor atiende una conexión a la vez. Un atacante que mande un byte cada pocos segundos puede tenerlo ocupado hasta 15 minutos por conexión, y mientras tanto el emisor real no puede enviar; esto es una negación de servicio. El equipo decidió aceptar este riesgo para que el código sea más fácil de entender y modificar: atender varias conexiones a la vez requiere hilos y candados para que no se mezclen los datos compartidos. En una red real esto se controla con un firewall, fuera del programa.
- La pregunta de la huella no tiene tiempo límite, y mientras nadie la contesta el receptor no atiende otras conexiones. Si nadie la contesta, el emisor deja de esperar a los 2 minutos.
- El SHA-384 del mensaje original viaja sin cifrar, porque así lo pide el paso 3. Quien espíe la red puede comprobar si el mensaje es uno que ya sospecha, por ejemplo “sí” o “no”, calculando su SHA-384 y comparándolo. Tampoco va firmado, como se explica en la sección 3.4: un intermediario puede cambiarlo para provocar una alerta falsa de vulneración, pero nunca hacer que el receptor acepte un mensaje falso.
- El nombre del archivo viaja sin cifrar en el campo nombre del paquete. Quien espíe la red no puede leer el contenido, pero sí ve cómo se llama el archivo, por ejemplo calificaciones_finales.xlsx, y a veces el nombre ya revela de qué trata. Como el nombre va dentro de la firma, nadie puede cambiarlo sin que el receptor lo detecte. Cifrarlo junto con el mensaje obligaría a cambiar el emisor, el receptor y la firma, y la rúbrica no lo pide.

### 3.9 Pruebas realizadas

Las pruebas se hicieron en una sola computadora, en dos computadoras de la misma red y en una red virtual con Docker. En la red virtual cada contenedor tenía su propia IP y MAC, y se usó Python 3.10, que es la versión mínima, con el código real de src sin cambios. Solo se incluyen las pruebas que aplican a la versión final del sistema.

#### Pruebas generales

**Envío de mensajes y archivos**

| Prueba | Resultado esperado | Resultado |
|---|---|---|
| Mensaje de texto con acentos, ñ y emoji | Sistema listo, texto idéntico | Correcto |
| Texto de 500 000 caracteres | Sistema listo, texto idéntico | Correcto |
| mensaje.txt de 20 000 bytes | Sistema listo, no se imprime en consola | Correcto |
| Mensaje con caracteres de control: borrar pantalla, color, retorno de carro | Sistema listo; en pantalla salen como ? | Correcto |
| Archivos de 1 MB, vacío, con ñ en el nombre y de exactamente 100 MB | Llegan idénticos, con el mismo SHA-256 | Correcto |
| Archivo de 100 MB en una sola computadora | Sistema listo | Correcto, 3.5 s |
| Envío entre dos computadoras de la misma red | Sistema listo | Correcto |
| Las 3 alteraciones del modo prueba | Fallan BLAKE2, SHA-512 y SHA-384, cada una en su paso, y el mensaje se borra | Correcto |

**Paquetes manipulados y nombres de archivo**

| Prueba | Resultado esperado | Resultado |
|---|---|---|
| 51 paquetes manipulados: formato, hashes, base64, cifrado, password, nombres de archivo | Cada uno rechazado con su alerta, o guardado con nombre limpio dentro de recibidos | Correcto |
| JSON que es lista, texto basura, bytes no UTF-8, JSON anidado 100 000 niveles | Paquete rechazado, el receptor sigue funcionando | Correcto |
| Campo nombre numérico, campo faltante, campo extra | Paquete rechazado | Correcto |
| Hash que no es hexadecimal, datos que no son base64 | Paquete rechazado | Correcto |
| Password válido de 16 bytes en vez de 32 | Alerta de tamaño, mensaje borrado | Correcto |
| Nombres vacío, .., a?b.txt, ..\\..\\evil.txt, CON, a:b.txt | Se guardan dentro de recibidos con nombre limpio | Correcto |
| Nombre de 99 caracteres más .pdf, nombre de 150 caracteres terminado en punto, nombre ... | Conserva .pdf, sin punto final, archivo | Correcto |
| Búsqueda de archivos escritos fuera de recibidos | Ninguno | Correcto |

**Firma digital y llaves**

| Prueba | Resultado esperado | Resultado |
|---|---|---|
| Bloque del mensaje cifrado alterado y SHA-512 recalculado, oráculo de relleno | Firma no válida, rechazado antes de descifrar | Correcto |
| Llave del emisor basura, campo firma faltante, firma que no es base64 | Paquete rechazado | Correcto |
| Emisor reiniciado con llave nueva | Aviso de llave nueva en el receptor; al confirmar, sistema listo | Correcto |
| Receptor reiniciado con el emisor abierto | Aviso de llave nueva; con la huella confirmada, envío correcto | Correcto |
| Llave pública de 1024 bits, que no es RSA o PEM basura en el emisor | Llave rechazada | Correcto |
| Llave de un tipo no soportado | Error ValueError, sin cerrar el programa | Correcto |
| Huella no confirmada con n en el emisor | El emisor no continúa | Correcto |

**Red y conexiones**

| Prueba | Resultado esperado | Resultado |
|---|---|---|
| Otro equipo toma la IP del receptor con otra MAC, ARP spoofing | El emisor detecta el cambio de MAC y cancela | Correcto |
| MAC que ya no se puede leer antes de un envío | Aviso; con n se cancela y con s continúa | Correcto |
| 50 conexiones al mismo tiempo, escaneo de puertos y conexión cortada con RST | El receptor responde a todas y sigue funcionando | Correcto |
| Envío de 150 MB más 1 byte, y de exactamente 150 MB | El primero se corta; el segundo se lee y se rechaza | Correcto |
| Receptores falsos: llave de 1024 bits, llave que no es RSA, basura, vacío, 200 MB, goteo, sin respuesta, respuesta binaria | Llave rechazada, corte por tamaño o tiempo, o error; el emisor no se cae | Correcto |
| Programa receptor cerrado y reabierto, laptop receptora apagada y prendida | Error, regreso al menú, aviso de llave nueva y envío correcto al confirmar la huella | Correcto |
| Segundo receptor con el puerto ocupado | Mensaje “No se pudo abrir el puerto 5000” | Correcto |
| Equipo sin red al obtener la IP | Regresa 127.0.0.1 | Correcto |

**Uso del emisor**

| Prueba | Resultado esperado | Resultado |
|---|---|---|
| IPs inválidas como 999.1.1.1, abc o vacía; IP sin receptor, sin equipo o fuera de la red | Se vuelve a pedir o “No se pudo conectar” | Correcto |
| Mensaje vacío, opción no válida en el menú | Error y regreso al menú | Correcto |
| Archivo de 100 MB más 1 byte, carpeta, archivo inexistente, archivo sin permiso | Error y regreso al menú | Correcto |
| Fin de entrada y Ctrl+C en cada pregunta del emisor; Ctrl+C en el receptor | “Emisor cerrado” o “Receptor cerrado”, sin errores | Correcto |
| Revisión final de los logs y de recibidos | Ningún error de Python, ningún .cifrado sobrante | Correcto |

#### Pruebas de la versión final

En la versión final el receptor atiende una conexión a la vez, así que se repitieron las pruebas principales con el código final. Primero en una sola computadora, con el receptor real en el puerto 5000, Python 3.12, cryptography 51 y paquetes armados con las funciones del emisor:

| Prueba | Resultado esperado | Resultado |
|---|---|---|
| Pedir la llave pública | Llega la llave y se puede leer | Correcto |
| Copia con el SHA-384 alterado enviada antes que el paquete legítimo | Vulneración; después el legítimo se acepta y no cuenta como repetido | Correcto |
| Paquete legítimo con acentos y ñ, huella del emisor confirmada | Sistema listo | Correcto |
| El mismo paquete otra vez | Rechazado por repetición | Correcto |
| Password cifrado alterado y mensaje cifrado alterado | Fallan BLAKE2 y SHA-512 | Correcto |
| Texto basura | Paquete rechazado | Correcto |
| Mensaje cifrado vacío con firma y hashes válidos | No se pudo descifrar, mensaje borrado | Correcto |
| Conexión cortada a medio envío y luego pedir la llave | El receptor sigue funcionando | Correcto |
| Paquete de un atacante con su propia llave, huella no confirmada con n | Rechazado | Correcto |
| Nombre cambiado a reporte.pdf.exe | Firma no válida, rechazado | Correcto |
| Archivo binario del emisor legítimo después del atacante | Sistema listo sin volver a preguntar la huella | Correcto |
| Ctrl+C en el receptor; revisión de recibidos y del log | “Receptor cerrado”; solo los 2 archivos legítimos, ningún .cifrado sobrante, ningún error de Python | Correcto |

Después en la red virtual con Docker, con Python 3.10 y cryptography 51: un receptor, un emisor y un equipo atacante. El emisor fue el programa real emisor.py, contestando el menú con entradas automáticas. Todas las pruebas pasaron y no hubo ningún error de Python.

| Prueba | Resultado esperado | Resultado |
|---|---|---|
| Emisor real: MAC del receptor y huella | MAC igual a la real del contenedor; huella igual en las dos pantallas | Correcto |
| Texto con acentos, ñ y emoji | Sistema listo; el texto se muestra igual en el receptor | Correcto |
| Las 3 alteraciones del modo prueba desde el menú | Fallan BLAKE2, SHA-512 y SHA-384, cada una en su paso | Correcto |
| Envío de un archivo desde el menú | Sistema listo; llega idéntico, con el mismo SHA-256 | Correcto |
| Desde el equipo atacante: las pruebas de la tabla anterior | Mismos resultados que en una sola computadora | Correcto |
| Conexión que no envía nada y luego otro equipo pide la llave | El receptor suelta la conexión a los 30.0 s y después responde | Correcto |
| Nombres ../../evil.txt, ..\\..\\evil2.txt, CON, ..., a?b.txt | Guardados dentro de recibidos con nombre limpio; nada fuera | Correcto |

### 3.10 Manual de uso

**Requisitos:**

- Python 3.10 o superior en las dos computadoras.
- Dos computadoras en la misma red, por ejemplo el mismo WiFi o el hotspot de un celular.

**Instalación:** en cada computadora, abrir una terminal dentro de la carpeta hermes-seguro e instalar las dependencias con el comando pip install -r requirements.txt

**Uso:**

1. Receptor, primero: python src/receptor.py. Muestra su IP y la huella de su llave pública, y se queda esperando. Anotar la IP y la huella. Si aparece el aviso del firewall de Windows, permitir el acceso en redes privadas.
2. Emisor: python src/emisor.py. Al arrancar muestra la huella de su propia llave; anotarla. Después escribir la IP del receptor.
3. Primera huella: el emisor muestra la huella del receptor. Compararla con la que aparece en la pantalla del receptor y, si es igual, contestar s en el emisor.
4. Elegir en el menú: 1 para enviar un mensaje de texto, 2 para enviar un archivo, que se puede arrastrar a la terminal, o 3 para el modo prueba, que altera el password cifrado, el mensaje cifrado o el hash SHA-384 para ver cómo responde el receptor.
5. Segunda huella, solo en el primer envío: el receptor muestra la huella del emisor. Compararla con la del paso 2 y contestar s en el receptor. Hay 2 minutos antes de que el emisor deje de esperar.
6. El resultado aparece en las dos pantallas. Los archivos recibidos quedan en la carpeta recibidos del receptor, con la fecha y hora al inicio del nombre.

**Diferencias según el sistema operativo:**

- Windows: funcionan tanto src/receptor.py como src\\receptor.py. Es el sistema en el que se probó con dos computadoras.
- Mac y Linux: normalmente los comandos son python3 y pip3 en lugar de python y pip.
- Linux reciente, como Ubuntu o Debian: pip install puede mostrar el error externally-managed-environment. En ese caso primero se crea un entorno virtual con python3 -m venv .venv, se activa con source .venv/bin/activate y después se instala con pip install -r requirements.txt.
- Captura de la MAC: el programa usa los comandos ping y arp. Algunos sistemas no traen arp instalado o lo muestran en otro formato; en ese caso el emisor muestra “MAC del receptor: no encontrada” y sigue funcionando, pero no puede revisar si la MAC cambia antes de cada envío.

**Problemas comunes:**

| Problema | Qué hacer |
|---|---|
| No conecta | Revisar que las dos computadoras estén en la misma red. Algunas redes escolares bloquean la comunicación entre equipos; en ese caso usar el hotspot de un celular. |
| “La llave del receptor cambió” | El receptor se reinició y generó llaves nuevas. Comparar la huella nueva y contestar s. |
| “No se pudo abrir el puerto 5000” | Ya hay un receptor abierto en esa computadora. Cerrarlo primero. |
| “La MAC del receptor cambió” | Otro equipo está respondiendo en esa IP. Revisar la red antes de enviar. |
| “No se pudo revisar la MAC del receptor” | ping o arp no respondieron. Se puede enviar de todos modos con s o cancelar. |
| “La llave del emisor cambió”, en el receptor | El emisor se reinició y generó llaves nuevas. Comparar la huella nueva y contestar s. |
| Error externally-managed-environment al instalar | Crear y activar un entorno virtual como se explica arriba y volver a instalar. |

---

## 4. Conclusiones

### 4.1 Conclusión de Diana Ruth Gutiérrez Márquez

El desarrollo de Hermes permitió comprender que la seguridad informática no consiste únicamente en proteger la información mediante algoritmos de cifrado, sino en identificar los diferentes riesgos que pueden presentarse durante una comunicación y establecer mecanismos para prevenirlos. A través de este proyecto fue posible aplicar los conocimientos adquiridos durante el curso y entender cómo distintas herramientas criptográficas pueden complementarse dentro de un mismo sistema.

La implementación del cifrado híbrido mediante Camellia-256 y RSA-2048 permitió establecer un mecanismo de protección de la información frente a la intercepción del tráfico. Por otra parte, el uso de las funciones hash BLAKE2, SHA-512 y SHA-384, en conjunto con las firmas digitales RSA-PSS, permitió incorporar mecanismos para detectar modificaciones y verificar la autenticidad de los mensajes recibidos.

Otro aspecto importante fue reconocer que las amenazas no se limitan al contenido de los mensajes. Ataques como la suplantación de identidad, el hombre en medio, la repetición de paquetes y la manipulación de entradas también representan riesgos que deben considerarse durante el desarrollo de una aplicación. Por esta razón, se incorporaron mecanismos de verificación de identidad, validación de paquetes, comparación en tiempo constante y restricciones sobre los datos recibidos.

Finalmente, este proyecto me permitió entender la importancia de implementar una estrategia de seguridad por capas, en la cual diferentes mecanismos de protección trabajan de manera conjunta. También comprendí que ningún sistema está completamente libre de vulnerabilidades y que resulta fundamental reconocer sus limitaciones, evaluar los riesgos existentes y documentar las posibles mejoras. Hermes representó una oportunidad para fortalecer mis conocimientos y desarrollar una perspectiva más amplia sobre la construcción de sistemas informáticos seguros.

### 4.2 Conclusión de Alonso Herrera Benavides

La realización de este proyecto representó una experiencia importante para mi formación, ya que me permitió trasladar los conceptos estudiados durante el curso de ciberseguridad a una aplicación funcional. Durante el desarrollo de Hermes comprendí que existe una diferencia considerable entre conocer el funcionamiento de un algoritmo criptográfico y saber implementarlo correctamente dentro de un sistema de comunicación.

Uno de los principales aprendizajes fue identificar que cada herramienta cumple una función diferente. Mientras que el cifrado protege la privacidad de la información, las funciones hash permiten detectar modificaciones y las firmas digitales contribuyen a comprobar la autenticidad del emisor y la integridad de los datos. La integración de estas tecnologías permitió construir un sistema con diferentes mecanismos de protección, evitando depender exclusivamente de un solo algoritmo.

Asimismo, el proyecto me permitió desarrollar una forma de pensar más orientada a la prevención de vulnerabilidades. Durante la programación fue necesario considerar situaciones que normalmente podrían pasar desapercibidas, y para cada una buscamos una medida concreta. Ante la **recepción de archivos con nombres maliciosos**, como rutas del tipo ..\\..\\ que intentan escribir fuera de la carpeta de destino, el receptor limpia el nombre, descarta cualquier ruta y le agrega la fecha y hora, de modo que ningún archivo puede salir de la carpeta recibidos ni sobrescribir otro. Frente a los **paquetes duplicados**, que un atacante podría capturar y volver a enviar, el receptor guarda el hash de cada paquete aceptado y rechaza los que ya habían llegado. Contra las **conexiones prolongadas**, que buscan dejar al receptor esperando para siempre, se pusieron límites de tiempo y de tamaño a cada conexión. Y ante los **intentos de suplantación de identidad**, el emisor firma cada paquete con su llave privada y las dos partes comparan la huella de la llave pública del otro antes de confiar en ella.

Otras vulnerabilidades también tuvieron su propia medida. Para los **paquetes con formato inválido o datos manipulados**, el receptor revisa cada campo antes de usarlo y cualquier error se maneja sin cerrar el programa. Para la **alteración del mensaje en el camino**, cada parte del paquete tiene su propio hash y el receptor borra el mensaje si alguno no coincide. Para los **caracteres de control** que podrían alterar la consola, el texto recibido se limpia antes de mostrarlo. Esto me ayudó a comprender la importancia de validar las entradas, controlar los errores y considerar escenarios en los que un usuario pudiera intentar utilizar el sistema de manera incorrecta o malintencionada.

También aprendí que el desarrollo de software seguro implica encontrar un equilibrio entre la protección, el rendimiento y la complejidad del código. Algunas decisiones tomadas durante la implementación respondieron a la necesidad de mantener una aplicación comprensible y fácil de modificar, reconociendo las limitaciones que esto puede generar.

En conclusión, Hermes no solamente permitió reforzar mis conocimientos sobre criptografía y seguridad en redes, sino también mejorar mis habilidades de análisis, programación y resolución de problemas. Considero que los aprendizajes obtenidos serán útiles en futuros proyectos, ya que me permitirán incorporar la seguridad como un elemento fundamental desde las primeras etapas del desarrollo, en lugar de tratarla como una característica adicional al finalizar una aplicación.

### 4.3 Conclusión de Edson Leonardo Sánchez Montalvo

Este proyecto me dejó claro que una medida de seguridad solo tiene sentido si responde a una vulnerabilidad concreta. Por eso, para cada amenaza que estudiamos, en Hermes buscamos un control específico.

Contra la **intercepción del tráfico**, que amenaza la confidencialidad, la medida es el cifrado. Usamos cifrado híbrido: Camellia-256 cifra el contenido porque es rápido, y RSA-2048 con relleno OAEP protege el password, que es nuevo y aleatorio en cada envío. Así, aunque alguien capture el paquete completo, sin la llave privada del receptor no puede leer nada, y dos envíos del mismo archivo nunca se ven iguales.

Contra la **alteración de los datos** en el camino, la medida son las funciones hash. Cada parte del paquete tiene su propio hash: BLAKE2 para el password cifrado, SHA-512 para el mensaje cifrado y SHA-384 para el mensaje original. El receptor valida cada uno antes de dar el siguiente paso y, si alguno no coincide, borra el mensaje. Aprendí que un hash por sí solo no basta, porque quien altera el mensaje también puede recalcular el hash; por eso agregamos la **firma digital** RSA-PSS del emisor, que nadie puede reproducir sin su llave privada.

Contra la **suplantación de identidad** y el ataque de **hombre en medio**, en el que un tercero entrega su propia llave pública, la medida es verificar la identidad de cada lado. Cada programa muestra la huella de su llave para que las personas la comparen, y el emisor vuelve a revisar la dirección MAC del receptor antes de cada envío, lo que detecta un **ARP spoofing** en la red local. Aquí también entendí el papel del factor humano: si alguien acepta la huella sin compararla, ninguna medida técnica lo protege.

Contra la **repetición de mensajes**, conocida como replay, el receptor guarda el hash de cada paquete aceptado y rechaza los repetidos. Contra ataques más sutiles, como el **oráculo de relleno** sobre CBC o los **ataques de tiempo** al comparar hashes, la medida fue validar la firma antes de descifrar y comparar en tiempo constante. Y contra las **entradas maliciosas**, como nombres de archivo con rutas del tipo ..\\..\\, paquetes malformados o caracteres de control, la medida fue no confiar en nada que llegue por la red: todo se valida antes de usarse, y ningún error cierra el programa.

Por último, aprendí que la seguridad también implica tomar decisiones. Contra la **negación de servicio** pusimos límites de tamaño y de tiempo a cada conexión, pero decidimos que el receptor atienda una conexión a la vez en lugar de usar hilos. Aceptamos un riesgo conocido a cambio de un código más simple, que cualquier integrante del equipo puede entender, revisar y modificar, y dejamos documentado ese riesgo y cómo se mitigaría con un firewall. Un sistema seguro no es el que tiene más controles, sino el que tiene los controles adecuados para sus amenazas, en varias capas, y que su equipo es capaz de entender y mantener.

---

## 5. Bibliografía

Matsui, M., Nakajima, J., & Moriai, S. (2004). A description of the Camellia encryption algorithm. RFC 3713. Internet Engineering Task Force. https://www.rfc-editor.org/rfc/rfc3713

Moriarty, K., Kaliski, B., Jonsson, J., & Rusch, A. (2016). PKCS #1: RSA cryptography specifications version 2.2. RFC 8017. Internet Engineering Task Force. https://www.rfc-editor.org/rfc/rfc8017

National Institute of Standards and Technology. (2015). Secure Hash Standard. FIPS PUB 180-4. https://doi.org/10.6028/NIST.FIPS.180-4

Saarinen, M.-J., & Aumasson, J.-P. (2015). The BLAKE2 cryptographic hash and message authentication code. RFC 7693. Internet Engineering Task Force. https://www.rfc-editor.org/rfc/rfc7693

Plummer, D. C. (1982). An Ethernet address resolution protocol. RFC 826. Internet Engineering Task Force. https://www.rfc-editor.org/rfc/rfc826

Stallings, W. (2017). Cryptography and network security: Principles and practice. 7th ed. Pearson.

Python Cryptographic Authority. (s. f.). cryptography. Recuperado el 26 de noviembre de 2026, de https://cryptography.io/

Python Software Foundation. (s. f.). hashlib: Secure hashes and message digests. Recuperado el 26 de noviembre de 2026, de https://docs.python.org/3/library/hashlib.html

Python Software Foundation. (s. f.). hmac: Keyed-hashing for message authentication. Recuperado el 1 de diciembre de 2026, de https://docs.python.org/3/library/hmac.html

Python Software Foundation. (s. f.). socket: Low-level networking interface. Recuperado el 26 de noviembre de 2026, de https://docs.python.org/3/library/socket.html
