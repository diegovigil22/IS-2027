import dns.resolver

respuesta = dns.resolver.query("gmail.com", "MX")
servidores = []

for registro in respuesta:
    servidores.append((registro.preference, str(registro.exchange)))

servidores.sort()

for preferencia, nombre in servidores:
    direcciones = dns.resolver.query(nombre)

    for registro in direcciones:
        print(preferencia, nombre, registro.address)