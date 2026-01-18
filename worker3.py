import socket
import json

HOST = "0.0.0.0"
PORT = 5003

while True:
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.bind((HOST, PORT))
    server.listen()

    print("Worker waiting...")

    conn, addr = server.accept()
    print("Connected:", addr)

    # Receive full data
    buffer = b""
    while True:
        part = conn.recv(4096)
        if not part:
            break
        buffer += part

    ratings = json.loads(buffer.decode())

    print("Received", len(ratings), "ratings")

    # Compute partial
    partial_sum = sum(ratings)
    partial_count = len(ratings)

    # Send response
    response = json.dumps({"sum": partial_sum, "count": partial_count})
    conn.send(response.encode())

    conn.close()
    server.close()
