import socket
import threading
import sys

SERVER_HOST = input("Enter IP Server (default 127.0.0.1): ").strip() or '127.0.0.1'
SERVER_PORT = 9999
SERVER_ADDR = (SERVER_HOST, SERVER_PORT)

username = input("Masukkan username kamu: ").strip()

client_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
client_socket.settimeout(None)

# Kirim username ke server untuk register
client_socket.sendto(username.encode(), SERVER_ADDR)

def receive_messages():
    while True:
        try:
            data, _ = client_socket.recvfrom(1024)
            print(f"\n{data.decode()}")
            print("Kamu: ", end='', flush=True)
        except Exception as e:
            print(f"\n[CLIENT] Connection Lost: {e}")
            break

# Thread penerima pesan
recv_thread = threading.Thread(target=receive_messages, daemon=True)
recv_thread.start()

print(f"\n[CLIENT] Connected to server {SERVER_HOST}:{SERVER_PORT} AS '{username}'")
print("Press 'Enter' to send Message, type 'exit' to leave the chatroom.\n")

while True:
    try:
        msg = input("You: ")
        if msg.lower() == 'exit':
            print("You left the chatroom.")
            client_socket.close()
            sys.exit()
        if msg.strip():
            client_socket.sendto(msg.encode(), SERVER_ADDR)
    except (KeyboardInterrupt, EOFError):
        print("\nLeave.")
        client_socket.close()
        sys.exit()