import dns.resolver

respuesta = dns.resolver.query('apple.com')

for registro in respuesta:
    print(registro.address)