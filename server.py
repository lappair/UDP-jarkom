import socket
import threading

HOST = '0.0.0.0'
PORT = 9999

server_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
server_socket.bind((HOST, PORT))

clients = {}  # {addr: username}

print(f"[SERVER] UDP Server running in port {PORT}...")

def broadcast(message, exclude_addr=None):
    for addr in list(clients.keys()):
        if addr != exclude_addr:
            try:
                server_socket.sendto(message.encode(), addr)
            except:
                del clients[addr]

def handle_messages():
    while True:
        try:
            data, addr = server_socket.recvfrom(1024)
            message = data.decode()

            # Client baru join
            if addr not in clients:
                username = message.strip()
                clients[addr] = username
                print(f"[SERVER] {username} ({addr[0]}:{addr[1]}) joined")
                server_socket.sendto("welcome to the chatroom".encode(), addr)
                broadcast(f"{addr[0]}:{addr[1]} > joined", exclude_addr=addr)

            # Client kirim pesan
            else:
                username = clients[addr]
                print(f"[SERVER] {addr[0]}:{addr[1]} > {message}")
                broadcast(f"{addr[0]}:{addr[1]} > {message}", exclude_addr=addr)

        except Exception as e:
            print(f"[SERVER] Error: {e}")

handle_messages()