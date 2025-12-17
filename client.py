import socket 
import threading 
from cryptography.fernet import Fernet 
 
# Create a client socket 
client = socket.socket(socket.AF_INET, socket.SOCK_STREAM) 
client.connect(('127.0.0.1', 55555)) 
 
# Get nickname 
nickname = input("Choose your nickname: ") 
 
# Global cipher variable 
cipher = None 
 
# Receive messages from server 
def receive(): 
    global cipher 
    while True: 
        try: 
            message = client.recv(1024) 
 
            # First step: receive the encryption key 
            if message == b'NICK': 
                client.send(nickname.encode('utf-8')) 
            elif message == b'KEY': 
                key = client.recv(1024) 
                cipher = Fernet(key) 
                print("\n[Encryption key received from server!]\n") 
            else: 
                if cipher: 
                    try: 
                        # Try decrypting the message 
                        decrypted_message = cipher.decrypt(message).decode('utf-8') 
                        print(f"\n[Encrypted Message Received]: {message.decode('utf-8', errors='ignore')}") 
                        print(f"[Decrypted Message]: {decrypted_message}") 
                    except: 
                        pass 
        except: 
            print("An error occurred!") 
            client.close() 
            break 
 
# Send messages to server 
def write(): 
    global cipher 
    while True: 
        message = f"{nickname}: {input('')}" 
        if cipher: 
            encrypted_message = cipher.encrypt(message.encode('utf-8')) 
            print(f"[Encrypted Message Sent]: {encrypted_message.decode('utf-8', errors='ignore')}") 
            client.send(encrypted_message) 
 
# Start threads 
receive_thread = threading.Thread(target=receive) 
receive_thread.start() 
 
write_thread = threading.Thread(target=write) 
write_thread.start()
