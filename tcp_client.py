import socket

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect(('localhost', 12345))

client.send("Hello Server".encode())
response = client.recv(1024)

print("Server says:", response.decode())
client.close()
