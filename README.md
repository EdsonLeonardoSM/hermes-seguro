# Hermes — Comunicación segura entre dos equipos

Hermes es un sistema en Python para enviar un **mensaje de texto o un archivo de cualquier tipo** de una computadora a otra dentro de la misma red, de forma cifrada y comprobando que llegue sin alteraciones.

Proyecto final de **Seguridad en Sistemas de Cómputo I** — Ingeniería en Sistemas Computacionales, 7.º A, Universidad Autónoma de Aguascalientes.
Docente: Arturo Ocampo Silva.

**Equipo:** Diana Ruth Gutiérrez Márquez · Alonso Herrera Benavides · Edson Leonardo Sánchez Montalvo

---

## Características
- Envío de mensajes escritos o archivos de cualquier extensión (PDF, imágenes, ZIP, etc.)
- Cifrado híbrido: **Camellia-256** para el contenido y **RSA-2048** para el password
- Tres hashes de integridad: **SHA-384** (mensaje original), **SHA-512** (mensaje cifrado) y **BLAKE2** (password cifrado)
- Captura de la **MAC address** del receptor
- El receptor valida cada hash; si algo no coincide, alerta y borra el mensaje
- **Modo prueba** en el emisor para alterar el paquete a propósito y ver las alertas
- **Validaciones** de todo lo que entra (paquetes, nombres de archivo, IP, llaves, archivos): ningún dato malformado cierra los programas
- **Huella de la llave pública** para confirmar que se habla con el receptor correcto, y revisión de la MAC antes de cada envío
- **Firma digital RSA-PSS del emisor**: el receptor solo acepta paquetes firmados por el emisor cuya huella confirmó
- Rechazo de paquetes repetidos (replay)
- El receptor atiende varias conexiones a la vez (máximo 2 por equipo y 5 en total): una conexión lenta no lo bloquea
- Interfaz de consola con menú

## Cómo funciona

```mermaid
sequenceDiagram
    participant E as Emisor
    participant R as Receptor
    R->>R: Genera llaves RSA (pública y privada)
    E->>E: Genera sus propias llaves RSA para firmar
    E->>E: Pide la IP y captura la MAC del receptor
    E->>R: Pide la llave pública
    R-->>E: Envía la llave pública
    E->>E: Valida la llave y compara su huella con la del receptor
    E->>E: SHA-384 del mensaje original
    E->>E: Cifra el mensaje con Camellia (password aleatorio)
    E->>E: Cifra el password con RSA (llave pública)
    E->>E: SHA-512 del mensaje cifrado y BLAKE2 del password cifrado
    E->>E: Firma el nombre y los dos hashes con su llave privada
    E->>R: Envía el paquete (con su llave pública y la firma)
    R->>R: Valida la firma y confirma la huella del emisor
    R->>R: Valida BLAKE2 → descifra password → valida SHA-512
    R->>R: Descifra el mensaje → valida SHA-384
    R-->>E: Resultado (sistema listo o alerta)
```

### Emisor
1. Pide la IP del receptor, captura su MAC y le pide su llave pública RSA
2. Captura un mensaje o un archivo
3. Calcula el SHA-384 del mensaje original
4. Genera un password aleatorio, cifra el mensaje con Camellia y cifra el password con RSA
5. Calcula el SHA-512 del mensaje cifrado
6. Calcula el BLAKE2 del password cifrado, firma el paquete y envía todo

### Receptor
0. Valida la firma del emisor y, la primera vez, pide confirmar la huella de su llave. Si algo falla: rechaza el paquete
1. Valida el BLAKE2 del password cifrado. Si no coincide: **comunicación alterada**, borra el mensaje
2. Descifra el password con su llave privada RSA
3. Valida el SHA-512 del mensaje cifrado. Si no coincide: error, borra el mensaje
4. Descifra el mensaje con Camellia y elimina el archivo cifrado
5. Valida el SHA-384 del mensaje descifrado. Si coincide: **sistema listo**; si no: **vulneración**, borra el mensaje

> El archivo cifrado se elimina cuando ya no se necesita (después de descifrar el mensaje), no antes, porque la validación SHA-512 y el descifrado lo usan.

## Algoritmos
| Uso | Algoritmo | Detalle |
|---|---|---|
| Cifrar el mensaje | Camellia | Llave de 256 bits, modo CBC, IV aleatorio, relleno PKCS7 |
| Cifrar el password | RSA | 2048 bits, relleno OAEP con SHA-256 |
| Integridad del original | SHA-384 | |
| Integridad del cifrado | SHA-512 | |
| Integridad del password cifrado | BLAKE2b | |
| Autenticidad del emisor | RSA-PSS | 2048 bits, SHA-256. Firma el nombre, el SHA-512 y el BLAKE2 |

## Requisitos
- Python 3.10 o superior
- Dos computadoras en la **misma red** (mismo WiFi o hotspot del celular)

## Instalación (PowerShell)
```powershell
git clone https://github.com/<usuario>/hermes-seguro.git
cd hermes-seguro
pip install -r requirements.txt
```

## Uso
1. **En la computadora receptora** (primero):
   ```powershell
   python src\receptor.py
   ```
   Muestra su IP y la **huella** de su llave pública, y se queda esperando. Si Windows pregunta por el firewall, permitir el acceso en **redes privadas**.
2. **En la computadora emisora:**
   ```powershell
   python src\emisor.py
   ```
   Al arrancar muestra la **huella de la llave del emisor**. Escribir la IP del receptor, comparar la huella con la que muestra el receptor (si es igual, contestar `s`) y elegir una opción del menú:
   - `1` Enviar mensaje de texto
   - `2` Enviar archivo (se puede arrastrar el archivo a la terminal)
   - `3` Modo prueba: altera el password cifrado, el mensaje cifrado o el hash SHA-384 para ver cómo responde el receptor
3. **En el primer envío**, el receptor muestra la huella de la llave del emisor. Compararla con la que muestra el emisor y, si es igual, contestar `s` en el receptor (hay 2 minutos antes de que el emisor deje de esperar).

Los archivos recibidos quedan en la carpeta `recibidos\`, con la fecha y hora al inicio del nombre.

### Problemas comunes
- **No conecta:** revisar que las dos computadoras estén en la misma red. Algunas redes escolares bloquean la comunicación entre equipos; en ese caso usar el hotspot de un celular.
- **"La llave del receptor cambió":** el receptor se reinició y generó llaves nuevas. Comparar la huella nueva y contestar `s`.
- **"No se pudo abrir el puerto 5000":** ya hay un receptor abierto en esa computadora. Cerrarlo primero.
- **"La MAC del receptor cambió":** otro equipo está respondiendo en esa IP. Revisar la red antes de enviar.
- **"No se pudo revisar la MAC del receptor":** `ping` o `arp` no respondieron. Se puede enviar de todos modos (`s`) o cancelar.
- **"La llave del emisor cambió" (en el receptor):** el emisor se reinició y generó llaves nuevas. Comparar la huella nueva y contestar `s`.
- **"Hay otra llave de emisor esperando confirmación":** el receptor tiene una pregunta de huella sin contestar. Contestarla en el receptor y volver a enviar.

## Estructura
```
hermes-seguro/
├── src/
│   ├── cripto.py      Hashes, Camellia, RSA, firma y huella de la llave
│   ├── red.py         Conexión por sockets, MAC, IP y límites de red
│   ├── emisor.py      Programa del emisor
│   └── receptor.py    Programa del receptor
├── docs/
│   ├── DOCUMENTACION.md   Documento del proyecto
│   └── XTZ-REFERENCIA.md  Referencia de la documentación segura
└── requirements.txt
```

## Documentación
El código está documentado de forma segura con identificadores `[XTZ-XX]`. Su explicación está en [docs/XTZ-REFERENCIA.md](docs/XTZ-REFERENCIA.md), y el documento completo del proyecto en [docs/DOCUMENTACION.md](docs/DOCUMENTACION.md).
