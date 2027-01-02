import socket

s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

while True:
    name = input("Enter domain (or exit): ").strip()

    if name.lower() == "exit":
        break

    s.sendto(name.encode(), ("127.0.0.1", 7100))

    response, addr = s.recvfrom(1024)
    print("IP Address:", response.decode())

s.close()