import socket

HOST = '0.0.0.0'
PORT = 5000


server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

try:
    server_socket.bind((HOST, PORT))
    server_socket.listen(5)
    print(f"[*] Server listening on {HOST}:{PORT}")

    while True:
        print("\n[*] Waiting for client connection...")
        conn, addr = server_socket.accept()
        print(f"[+] Client connected from: {addr}")

        with conn:
            while True:
                data = conn.recv(1024)


                if not data:
                    print("[-] Client disconnected")
                    break


                print(" Received bytes:", data)
                print("Received text:", data.decode('utf-8', errors='replace'))

               
                reply_msg = b"ACK: Data received successfully!\n"
                conn.sendall(reply_msg)

except OSError as e:
    print("[!] Server Error:", e)

finally:
    server_socket.close()
    print("[*] Server closed.")