import socket
import json
import pandas as pd
import numpy as np

# Worker IP addresses
WORKERS = [
    ("127.0.0.1", 5001),
    ("127.0.0.1", 5002),
    ("127.0.0.1", 5003),
    ("127.0.0.1", 5004)
]

df = pd.read_csv("rating.csv")
ratings = df["Rating"].tolist()

# Split dataset into chunks (workers + master)
TOTAL_DEVICES = len(WORKERS) + 1
chunks = np.array_split(ratings, TOTAL_DEVICES)

# Master processes its chunk
master_chunk = chunks[0]
total_sum = sum(master_chunk)
total_count = len(master_chunk)

print("Master processed its chunk")

# Send to workers
for (ip, port), chunk in zip(WORKERS, chunks[1:]):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.connect((ip, port))

    clean_chunk = [int(x) for x in chunk]

    # Send data
    s.sendall(json.dumps(clean_chunk).encode())
    s.shutdown(socket.SHUT_WR)  # VERY IMPORTANT

    # Receive response
    data = json.loads(s.recv(1024).decode())
    total_sum += data["sum"]
    total_count += data["count"]

    s.close()



# Final average
global_avg = total_sum / total_count
print("Global Average Rating =", round(global_avg, 2))
