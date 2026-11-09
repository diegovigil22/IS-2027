import poplib
import ssl
import getpass

server = "pop.gmail.com"
username = input("Usuario de Gmail: ")
password = getpass.getpass("Contraseña de aplicación: ").replace(" ", "")

pop3_mail = poplib.POP3_SSL(server, context=ssl.create_default_context())
pop3_mail.set_debuglevel(2)

pop3_mail.user(username)
pop3_mail.set_debuglevel(0)
pop3_mail.pass_(password)
pop3_mail.set_debuglevel(2)

cantidad, tamaño = pop3_mail.stat()
print("Mensajes disponibles:", cantidad)

if cantidad > 0:
    print(pop3_mail.retr(1))
else:
    print("No hay mensajes disponibles por POP.")

pop3_mail.quit()