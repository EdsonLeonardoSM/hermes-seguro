import hashlib
import hmac
import os

from cryptography.hazmat.decrepit.ciphers.algorithms import Camellia
from cryptography.hazmat.primitives import hashes, padding, serialization
from cryptography.hazmat.primitives.asymmetric import padding as padding_rsa
from cryptography.hazmat.primitives.asymmetric import rsa
from cryptography.hazmat.primitives.ciphers import Cipher, modes


# [XTZ-01]
def hash_sha384(datos):
    return hashlib.sha384(datos).hexdigest()


# [XTZ-02]
def hash_sha512(datos):
    return hashlib.sha512(datos).hexdigest()


# [XTZ-03]
def hash_blake2(datos):
    return hashlib.blake2b(datos).hexdigest()


# [XTZ-40]
def hashes_iguales(hash_calculado, hash_recibido):
    return hmac.compare_digest(hash_calculado, hash_recibido)


# [XTZ-04]
TAMANO_PASSWORD = 32


def generar_password():
    return os.urandom(TAMANO_PASSWORD)


# [XTZ-05]
def cifrar_camellia(password, datos):
    iv = os.urandom(16)
    rellenador = padding.PKCS7(128).padder()
    datos_rellenos = rellenador.update(datos) + rellenador.finalize()
    cifrador = Cipher(Camellia(password), modes.CBC(iv)).encryptor()
    return iv + cifrador.update(datos_rellenos) + cifrador.finalize()


# [XTZ-06]
def descifrar_camellia(password, datos_cifrados):
    iv = datos_cifrados[:16]
    cuerpo = datos_cifrados[16:]
    descifrador = Cipher(Camellia(password), modes.CBC(iv)).decryptor()
    datos_rellenos = descifrador.update(cuerpo) + descifrador.finalize()
    quitador = padding.PKCS7(128).unpadder()
    return quitador.update(datos_rellenos) + quitador.finalize()


# [XTZ-07]
def generar_llaves_rsa():
    llave_privada = rsa.generate_private_key(public_exponent=65537, key_size=2048)
    return llave_privada, llave_privada.public_key()


# [XTZ-08]
def llave_publica_a_pem(llave_publica):
    return llave_publica.public_bytes(
        encoding=serialization.Encoding.PEM,
        format=serialization.PublicFormat.SubjectPublicKeyInfo,
    )


TAMANO_MINIMO_RSA = 2048


def pem_a_llave_publica(pem):
    llave = serialization.load_pem_public_key(pem)
    if not isinstance(llave, rsa.RSAPublicKey):
        raise ValueError("la llave recibida no es RSA")
    if llave.key_size < TAMANO_MINIMO_RSA:
        raise ValueError(f"la llave RSA mide {llave.key_size} bits, minimo {TAMANO_MINIMO_RSA}")
    return llave


# [XTZ-41]
def huella_llave(pem):
    huella = hashlib.sha256(pem).hexdigest()[:16].upper()
    return " ".join(huella[i:i + 4] for i in range(0, 16, 4))


# [XTZ-09]
RELLENO_RSA = padding_rsa.OAEP(
    mgf=padding_rsa.MGF1(algorithm=hashes.SHA256()),
    algorithm=hashes.SHA256(),
    label=None,
)


def cifrar_rsa(llave_publica, datos):
    return llave_publica.encrypt(datos, RELLENO_RSA)


def descifrar_rsa(llave_privada, datos_cifrados):
    return llave_privada.decrypt(datos_cifrados, RELLENO_RSA)
