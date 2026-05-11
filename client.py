import socket
client = socket.socket()
client.connect(('localhost', 12345))
client.send('Hello Server'.encode())
response = client.recv(1024)
print(response.decode())
client.close()

