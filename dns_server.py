import socket

client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

HOST = "127.0.0.1"
PORT = 5000

client_socket.connect((HOST, PORT))

domain = input("Enter domain name: ")

client_socket.send(domain.encode())

ip_address = client_socket.recv(1024).decode()

print("IP Address:", ip_address)

client_socket.close()