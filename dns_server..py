import socket

# DNS records customized for Spandana
records = {
    "library.spandana.local": "192.168.25.250",
    "portal.spandana.local": "192.168.25.251",
    "lab.spandana.local": "192.168.25.252",
    "mail.spandana.local": "192.168.25.253",
    "25mvcs er0252.spandana.local": "192.168.25.254"
}

s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

s.bind(("127.0.0.1", 7100))

print("DNS Server running for Spandana")
print("Roll Number: 25MVCSER0252")

while True:
    data, addr = s.recvfrom(1024)

    name = data.decode().strip().lower()
    ip = records.get(name, "Domain not found")

    print("Domain received:", name)
    print("IP address:", ip)

    s.sendto(ip.encode(), addr)