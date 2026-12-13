import slixmpp
import logging
import getpass
import os
import ssl


class MyBot(slixmpp.ClientXMPP):
    def __init__(self, jid, password):
        super().__init__(jid, password)

        self.add_event_handler(
            "session_start",
            self.callback_para_session_start
        )
        self.add_event_handler(
            "message",
            self.callback_para_message
        )
        self.add_event_handler(
            "chatstate_composing",
            self.callback_para_composing
        )
        self.add_event_handler(
            "chatstate_paused",
            self.callback_para_paused
        )
        self.add_event_handler(
            "chatstate_active",
            self.callback_para_active
        )
        self.add_event_handler(
            "chatstate_inactive",
            self.callback_para_inactive
        )

    async def callback_para_session_start(self, event):
        print("Sesión iniciada!")
        self.send_presence()
        await self.get_roster()
        print("Roster recibido.")

    async def callback_para_message(self, event):
        recibido = event["body"]

        print(
            f"Recibido un mensaje de tipo {event['type']} "
            f"de {event['from']}"
        )
        print(f"Que dice: {recibido}")

        if event["type"] == "chat" and recibido:
            if recibido.startswith("="):
                expresion = recibido[1:].strip()

                try:
                    resultado = eval(expresion)
                    respuesta = str(resultado)
                except Exception:
                    respuesta = "No puedo calcular esa expresión."
            else:
                respuesta = f"¿{recibido}?"

            msg = self.Message()
            msg["to"] = event["from"]
            msg["type"] = "chat"
            msg["body"] = respuesta
            msg["chat_state"] = "active"
            msg.send()
            
    async def callback_para_composing(self, event):
        print(f"{event['from'].bare} está escribiendo...")

    async def callback_para_paused(self, event):
        print(f"{event['from'].bare} ha parado de escribir")

    async def callback_para_active(self, event):
        print(f"{event['from'].bare} está activo")

    async def callback_para_inactive(self, event):
        print(f"{event['from'].bare} está inactivo")


if __name__ == "__main__":
    logging.basicConfig(
        level=logging.INFO,
        format="%(levelname)-8s %(message)s"
    )

    jid = "bot@ingserv01"
    ip = "localhost"
    port = 5222

    clave = os.environ.get("CLAVEBOT")
    if clave is None:
        clave = getpass.getpass("Contraseña del bot: ")

    cert_file = "../etc/prosody/certs/ingserv01.crt"

    ssl_context = ssl.create_default_context()
    ssl_context.load_verify_locations(cert_file)
    ssl_context.check_hostname = False

    client = MyBot(jid, clave)
    client.register_plugin("xep_0085")
    client.ssl_context = ssl_context

    client.connect((ip, port))
    client.process(forever=True)