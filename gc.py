from cryptography.fernet import Fernet

key = Fernet.generate_key()
with open("image.key", "wb") as f:
    f.write(key)

print("Encryption key saved in image.key.")
