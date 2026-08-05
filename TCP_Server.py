import socket
import threading

HOST = "0.0.0.0"
PORT = 6462
BUFFER_SIZE = 1024


def handle_client(client_socket, client_address):
    print(f"[+] {client_address[0]}:{client_address[1]} connected")

    with client_socket:
        try:
            while True:
                data = client_socket.recv(BUFFER_SIZE)

                # Client disconnected
                if not data:
                    break

                message = data.decode("utf-8", errors="replace")
                print(f"[{client_address[0]}:{client_address[1]}] {message}")

                client_socket.sendall(b"ACK")

        except ConnectionResetError:
            print(f"[-] {client_address[0]} disconnected unexpectedly")

        except Exception as e:
            print(f"[!] Error with {client_address}: {e}")

    print(f"[-] {client_address[0]}:{client_address[1]} disconnected")


def main():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    # Allows quick restart of the server
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

    server.bind((HOST, PORT))
    server.listen()

    print(f"[*] Listening on {HOST}:{PORT}")

    try:
        while True:
            client_socket, client_address = server.accept()

            thread = threading.Thread(
                target=handle_client,
                args=(client_socket, client_address),
                daemon=True
            )
            thread.start()

    except KeyboardInterrupt:
        print("\n[*] Server shutting down...")

    finally:
        server.close()


if __name__ == "__main__":
    main()