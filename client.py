import socket

SERVER_HOST = "13.126.18.223"
SERVER_PORT = 20028

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client:
    client.settimeout(10)
    client.connect((SERVER_HOST, SERVER_PORT))
    client.sendall(b"Test packet from client")
    reply = client.recv(1024)
    print("Server reply:", reply.decode("utf-8", errors="replace"))