logs = [
    ("192.168.1.1", "/home", "Chrome"),
    ("192.168.1.2", "/login", "Firefox"),
    ("192.168.1.1", "/dashboard", "Chrome"),
    ("192.168.1.3", "/home", "Edge"),
    ("192.168.1.2", "/home", "Firefox")
]

#conjunto de URLs visitadas
urls_por_ip = {}

#cuántas veces fue visitada
visitas_por_url = {}

# 3)cuántas veces aparece
uso_navegador = {}

for log in logs:
    ip = log[0]
    url = log[1]
    navegador = log[2]

    # IP - set(URLs) 
    if ip not in urls_por_ip:
        urls_por_ip[ip] = set()
    urls_por_ip[ip].add(url)

    #URL - contador
    if url not in visitas_por_url:
        visitas_por_url[url] = 0
    visitas_por_url[url] += 1

    #navegador - contador
    if navegador not in uso_navegador:
        uso_navegador[navegador] = 0
    uso_navegador[navegador] += 1


# navegador más usado
navegador_mas_usado = ""
max_uso = 0

for nav, total in uso_navegador.items():
    if total > max_uso:
        max_uso = total
        navegador_mas_usado = nav


# lista ordenada de IPs únicas
ips_unicas = sorted(urls_por_ip.keys())


print("URLs por IP:", urls_por_ip)
print("Visitas por URL:", visitas_por_url)
print("Navegador más usado:", navegador_mas_usado, max_uso)
print("IPs únicas ordenadas:", ips_unicas)
