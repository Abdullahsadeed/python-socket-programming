import socket
import threading
from datetime import datetime

HOST = "0.0.0.0"   # Listen on all interfaces
PORT = 9999
BUFFER_SIZE = 4096

server = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
server.bind((HOST, PORT))

print(f"[+] UDP Server listening on {HOST}:{PORT}")

clients = set()
lock = threading.Lock()


def handle_message(data, addr):
    message = data.decode("utf-8", errors="ignore")
    timestamp = datetime.now().strftime("%H:%M:%S")

    with lock:
        clients.add(addr)

    print(f"[{timestamp}] {addr[0]}:{addr[1]} -> {message}")

    response = (
        f"Server received your message at {timestamp}\n"
        f"Length: {len(data)} bytes\n"
        f"Echo: {message}"
    )

    server.sendto(response.encode(), addr)


while True:
    try:
        data, addr = server.recvfrom(BUFFER_SIZE)
        threading.Thread(
            target=handle_message,
            args=(data, addr),
            daemon=True
        ).start()

    except KeyboardInterrupt:
        print("\n[!] Server shutting down...")
        break
    except Exception as e:
        print(f"[!] Error: {e}")

server.close()