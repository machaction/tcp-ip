import socket

HOST = '0.0.0.0'
PORT = 5000

# TCP Socket তৈরি
server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
# Port reuse অন করা (তাড়াতাড়ি রিস্টার্টের জন্য)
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

                # Client ডিসকানেক্ট করলে বা খালি ডেটা পাঠালে
                if not data:
                    print("[-] Client disconnected")
                    break

                # রিসিভ করা ডেটা প্রিন্ট
                print("[+] Received bytes:", data)
                print("[+] Received text:", data.decode('utf-8', errors='replace'))

                # Client-কে Acknowledgment (ACK) রিপ্লাই পাঠানো
                reply_msg = b"ACK: Data received successfully!\n"
                conn.sendall(reply_msg)

except OSError as e:
    print("[!] Server Error:", e)

finally:
    server_socket.close()
    print("[*] Server closed.")