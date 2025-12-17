import socket 
import threading 
from cryptography.fernet import Fernet 
 
# Generate or load encryption key 
key = Fernet.generate_key() 
cipher = Fernet(key) 
 
# Store clients 
clients = [] 
nicknames = [] 
 
# Broadcast message to all connected clients 
def broadcast(message): 
    for client in clients: 
        client.send(message) 
 
# Handle messages from a single client 
def handle(client): 
    while True: 
        try: 
            # Receive encrypted message from client 
            encrypted_message = client.recv(1024) 
            decrypted_message = cipher.decrypt(encrypted_message).decode('utf-8') 
 
            print(f"\n[Encrypted Message Received]: {encrypted_message.decode('utf-8', errors='ignore')}") 
            print(f"[Decrypted Message]: {decrypted_message}") 
 
            broadcast(encrypted_message)  # Send encrypted message to all clients 
        except: 
            index = clients.index(client) 
            clients.remove(client) 
            client.close() 
            nickname = nicknames[index] 
            nicknames.remove(nickname) 
            break 
 
# Receive / accept connections 
def receive(): 
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM) 
    server.bind(('127.0.0.1', 55555)) 
    server.listen() 
 
    print("Server is running and listening...") 
 
    while True: 
        client, address = server.accept() 
        print(f"Connected with {str(address)}") 
 
        client.send(b'NICK') 
 
        nickname = client.recv(1024).decode('utf-8') 
        nicknames.append(nickname) 
        clients.append(client) 
 
        print(f"Nickname of the client is {nickname}") 
 
        # Send encryption key to client 
        client.send(b'KEY') 
        client.send(key) 
 
        print(f"Encryption key sent to {nickname}") 
 
        thread = threading.Thread(target=handle, args=(client,)) 
        thread.start() 
 
receive()
