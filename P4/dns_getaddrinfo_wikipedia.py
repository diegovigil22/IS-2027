import socket

informacion = socket.getaddrinfo(
    "en.wikipedia.org", "www",
    socket.AF_INET, socket.SOCK_STREAM
)

familia, tipo, protocolo, nombre, direccion = informacion[0]

s = socket.socket(familia, tipo, protocolo)
s.settimeout(10)
s.connect(direccion)

peticion = (
    "GET / HTTP/1.0\r\n"
    "Host: en.wikipedia.org\r\n"
    "Connection: close\r\n"
    "\r\n"
)

s.sendall(peticion.encode())

respuesta = b""

while True:
    datos = s.recv(4096)

    if datos == b"":
        break

    respuesta += datos

s.close()

print(respuesta.decode())