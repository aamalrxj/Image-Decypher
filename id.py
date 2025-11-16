import base64
from getpass import getpass
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives import hashes
from cryptography.fernet import Fernet

def derive_key(password, salt, iterations=200_000):
    kdf = PBKDF2HMAC(
        algorithm=hashes.SHA256(),
        length=32,
        salt=salt,
        iterations=iterations,
    )
    return base64.urlsafe_b64encode(kdf.derive(password.encode()))

def decrypt_image(path_in, path_out, password):
    with open(path_in, "rb") as fp:
        content = fp.read()
    salt, encrypted = content[:16], content[16:]
    key = derive_key(password, salt)
    f = Fernet(key)
    decrypted = f.decrypt(encrypted)
    with open(path_out, "wb") as fp:
        fp.write(decrypted)
    print("Decrypted and saved as", path_out)

if __name__ == "__main__":
    enc_in = input("Encrypted image: ")
    dec_out = input("Save decrypted as: ")
    pwd = getpass("Enter password: ")
    decrypt_image(enc_in, dec_out, pwd)
