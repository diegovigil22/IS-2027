import socket
import sys
import email.message, email.policy, email.utils

def RecvReply(s, codigo):
    respuesta = s.recv(1024)
    print(respuesta.decode().strip())

    if respuesta[:3] != codigo:
        print("Error: se esperaba el código", codigo.decode())
        sys.exit(1)

server = "relay.uniovi.es"
port = 25
fromaddr = "UO302166@uniovi.es"
toaddr = fromaddr
# toaddr = "diegovigilr@gmail.com"
subject = "Prueba SMTP"
# data = "Este correo es una prueba del ejercicio 7."
data = "Este correo es una prueba del ejercicio 8."

s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
s.connect((server, port))
RecvReply(s, b"220")

s.sendall(f"HELO {socket.gethostname()}\r\n".encode())
RecvReply(s, b"250")

s.sendall(f"MAIL FROM:<{fromaddr}>\r\n".encode())
RecvReply(s, b"250")

s.sendall(f"RCPT TO:<{toaddr}>\r\n".encode())
RecvReply(s, b"250")

s.sendall(b"DATA\r\n")
RecvReply(s, b"354")

# message = (
#    f"To: {toaddr}\r\n"
#    f"From: {fromaddr}\r\n"
#    f"Subject: {subject}\r\n"
#    "\r\n"
#    f"{data}\r\n"
#    ".\r\n"
#)

mensaje = email.message.EmailMessage()
mensaje['To'] = toaddr
mensaje['From'] = fromaddr
mensaje['Subject'] = subject
mensaje['Date'] = email.utils.formatdate(localtime=True)
mensaje['Message-ID'] = email.utils.make_msgid()
mensaje.set_content(data)

with open("logoatc.gif", "rb") as f:
    gif = f.read()

mensaje.add_attachment(gif, "image", "gif", filename="atc.gif")

message = mensaje.as_bytes(policy=email.policy.SMTP) + b".\r\n"
s.sendall(message)
RecvReply(s, b"250")

s.sendall(b"QUIT\r\n")
RecvReply(s, b"221")

s.close()