import os
import hashlib
import secrets

def hashing_with_salt(password):
    password_in_bytes = b'password'
    salt = os.urandom(32)
    salted_password = salt + password_in_bytes
    hashed_password = hashlib.sha256(salted_password).digest()
    return hashed_password, salt

def verification_hashing(new_pw, salt, actual_pw):
    password_in_bytes = b'new_pw'
    salted_password = salt + password_in_bytes
    hashed_password = hashlib.sha256(salted_password).digest()
    return hashed_password, actual_pw

def generate_token():
    auth_token = secrets.token_bytes(32)
    hex_token = auth_token.hex().upper()
    formatted_token = f'0x{hex_token}'
    return formatted_token

