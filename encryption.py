from Crypto.Cipher import AES 
import base64 
 
def pad(text): 
    while len(text) % 16 != 0: 
        text += ' ' 
    return text 
 
def encrypt_message(key, message): 
    message = pad(message) 
    cipher = AES.new(key, AES.MODE_ECB) 
    encrypted = cipher.encrypt(message.encode('utf-8')) 
    return base64.b64encode(encrypted).decode('utf-8') 
 
def decrypt_message(key, encrypted_message): 
    cipher = AES.new(key, AES.MODE_ECB) 
    decrypted = cipher.decrypt(base64.b64decode(encrypted_message)).decode('utf-8') 
    return decrypted.strip()