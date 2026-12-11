import base64
from cryptography.hazmat.primitives.kdf.argon2 import Argon2id
salt = b"My Supermarket Security"
#print(salt)
def encrypt(password):
    pwd = password.encode()
    kdf = Argon2id(
        salt=salt,
        length=32,
        iterations=1,
        lanes=4,
        memory_cost=2**21
    )
    key = base64.urlsafe_b64encode(kdf.derive(pwd))
    return key.decode()
    #print(key)

#print(encrypt('root'))
