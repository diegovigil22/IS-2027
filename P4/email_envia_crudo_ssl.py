import socket
import sys
import ssl
import base64
import getpass
import email.message, email.policy, email.utils

def RecvReply(lector, codigo):
    while True:
        respuesta = lector.readline()
        if not respuesta:
            sys.exit("El servidor cerró la conexión.")

        print(respuesta.decode(errors="replace").strip())
        if respuesta[:3] != codigo:
            sys.exit("Error: se esperaba el código " + codigo.decode())

        if respuesta[3:4] != b"-":
            break

server = "smtp.gmail.com"
port = 587

username = input("Usuario de Gmail: ")
fromaddr = username
# fromaddr = "anonimo@example.com"
toaddr = input("Destinatario: ")

s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
s.settimeout(15)
s.connect((server, port))
lector = s.makefile("rb")
RecvReply(lector, b"220")

saludo = f"EHLO {socket.gethostname()}\r\n".encode()
s.sendall(saludo)
RecvReply(lector, b"250")

s.sendall(b"STARTTLS\r\n")
RecvReply(lector, b"220")

lector.close()
context = ssl.create_default_context()
sc = context.wrap_socket(s, server_hostname=server)
lector = sc.makefile("rb")

sc.sendall(saludo)
RecvReply(lector, b"250")

password = getpass.getpass("Contraseña de aplicación: ").replace(" ", "")

sc.sendall(b"AUTH LOGIN\r\n")
RecvReply(lector, b"334")

sc.sendall(base64.b64encode(username.encode("ascii")) + b"\r\n")
RecvReply(lector, b"334")

sc.sendall(base64.b64encode(password.encode("utf8")) + b"\r\n")
RecvReply(lector, b"235")

sc.sendall(f"MAIL FROM:<{fromaddr}>\r\n".encode())
RecvReply(lector, b"250")

sc.sendall(f"RCPT TO:<{toaddr}>\r\n".encode())
RecvReply(lector, b"250")

sc.sendall(b"DATA\r\n")
RecvReply(lector, b"354")

mensaje = email.message.EmailMessage()
mensaje["To"] = toaddr
mensaje["From"] = fromaddr
mensaje["Subject"] = "Prueba SMTP con Gmail"
mensaje["Date"] = email.utils.formatdate(localtime=True)
mensaje["Message-ID"] = email.utils.make_msgid()
mensaje.set_content("Este correo es una prueba del ejercicio 11.")

message = mensaje.as_bytes(policy=email.policy.SMTP) + b".\r\n"
sc.sendall(message)
RecvReply(lector, b"250")

sc.sendall(b"QUIT\r\n")
RecvReply(lector, b"221")
lector.close()
sc.close()