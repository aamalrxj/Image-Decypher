import os, base64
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

def encrypt_image(path_in, path_out, password):
    salt = os.urandom(16)
    key = derive_key(password, salt)
    f = Fernet(key)
    with open(path_in, "rb") as fp:
        data = fp.read()
    encrypted = f.encrypt(data)
    with open(path_out, "wb") as fp:
        fp.write(salt + encrypted)  # prepend salt
    print("Encrypted and saved as", path_out)

if __name__ == "__main__":
    img_in = input("Image to encrypt: ")
    img_out = input("Save encrypted as: ")
    pwd = getpass("Enter password: ")
    encrypt_image(img_in, img_out, pwd)
