import socket

SERVER_IP = "127.0.0.1"
SERVER_PORT = 9999

with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as client:
    client.settimeout(5)

    client.sendto(b"AAABBBCCC", (SERVER_IP, SERVER_PORT))

    try:
        data, addr = client.recvfrom(4096)
        print(f"Server ({addr[0]}:{addr[1]}): {data.decode()}")
    except socket.timeout:
        print("Server did not respond.")