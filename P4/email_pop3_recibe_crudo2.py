import socket
import ssl
import sys
import getpass

def RecvReply(lector):
    respuesta = lector.readline(1024)
    print(respuesta.decode(errors="replace").strip())

    if respuesta[:3] != b"+OK":
        sys.exit("Error: se esperaba +OK")

    return respuesta

def MuestraCabeceras(sc, lector, numero):
    sc.sendall(f"RETR {numero}\r\n".encode())
    RecvReply(lector)

    lineas = []
    while True:
        linea = lector.readline()

        if not linea:
            sys.exit("La conexión se cerró antes del fin del mensaje.")

        if linea == b".\r\n":
            break

        lineas.append(linea)

    print("Mensaje", numero)
    for linea in lineas:
        if linea == b"\r\n":
            break
        if linea.startswith(b"From:") or linea.startswith(b"Subject:"):
            print(linea.decode(errors="replace").strip())

server = "pop.gmail.com"
port = 995
username = input("Usuario de Gmail: ")
password = getpass.getpass("Contraseña de aplicación: ").replace(" ", "")

s = socket.socket()
s.settimeout(30)
s.connect((server, port))
context = ssl.create_default_context()
sc = context.wrap_socket(s, server_hostname=server)
lector = sc.makefile("rb")

RecvReply(lector)
sc.sendall(f"USER {username}\r\n".encode())
RecvReply(lector)
sc.sendall(f"PASS {password}\r\n".encode())
RecvReply(lector)

sc.sendall(b"STAT\r\n")
respuesta = RecvReply(lector)
cantidad = int(respuesta.split()[1])
print("Mensajes disponibles:", cantidad)

if cantidad > 0:
    for numero in range(1, cantidad + 1):
        MuestraCabeceras(sc, lector, numero)
else:
    print("No hay mensajes disponibles por POP.")

sc.sendall(b"QUIT\r\n")
RecvReply(lector)
lector.close()
sc.close()