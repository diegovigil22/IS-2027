import smtplib
import ssl
import getpass
import email.message, email.policy, email.utils

server = "smtp.gmail.com"
port = 587

username = input("Usuario de Gmail: ")
password = getpass.getpass("Contraseña de aplicación: ").replace(" ", "")
fromaddr = username
toaddr = input("Destinatario: ")

mensaje = email.message.EmailMessage()
mensaje["From"] = fromaddr
mensaje["To"] = toaddr
mensaje["Subject"] = "Prueba POP 6: recepción"
mensaje["Date"] = email.utils.formatdate(localtime=True)
mensaje["Message-ID"] = email.utils.make_msgid()
mensaje.set_content("Este correo es una prueba del ejercicio 16.")

s = smtplib.SMTP(server, port)
s.set_debuglevel(1)
s.starttls(context=ssl.create_default_context())
s.ehlo()

s.set_debuglevel(0)
codigo, respuesta = s.login(username, password)
print("Autenticación:", codigo, respuesta.decode())
s.set_debuglevel(1)

s.sendmail(fromaddr, toaddr, mensaje.as_bytes(policy=email.policy.SMTP))
s.quit()