import socket

HOST = "www.google.com"
PORT = 80

request = (
    "GET / HTTP/1.1\r\n"
    "Host: www.google.com\r\n"
    "Connection: close\r\n"
    "\r\n"
)

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client:
    client.connect((HOST, PORT))
    client.sendall(request.encode())

    response = b""

    while True:
        data = client.recv(4096)
        if not data:
            break
        response += data

print(response.decode(errors="replace"))