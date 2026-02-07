partidas = [
    ("Alex", "Bosque", 120),
    ("Luis", "Desierto", 90),
    ("Alex", "Bosque", 150),
    ("Ana", "Ciudad", 200),
    ("Luis", "Bosque", 110)
]

#total de puntos por jugador
puntos_por_jugador = {}

# para promedio: contador de partidas por jugador
partidas_por_jugador = {}

#conjunto de mapas jugados
mapas = set()

#puntos totales por mapa
puntos_por_mapa = {}

for partida in partidas:
    jugador = partida[0]
    mapa = partida[1]
    puntos = partida[2]

    #total por jugador
    if jugador not in puntos_por_jugador:
        puntos_por_jugador[jugador] = 0
    puntos_por_jugador[jugador] += puntos

    #contador para promedio
    if jugador not in partidas_por_jugador:
        partidas_por_jugador[jugador] = 0
    partidas_por_jugador[jugador] += 1

    #mapas jugados
    mapas.add(mapa)

    #total por mapa
    if mapa not in puntos_por_mapa:
        puntos_por_mapa[mapa] = 0
    puntos_por_mapa[mapa] += puntos


#promedio por jugador
promedio_por_jugador = {}
for jugador in puntos_por_jugador:
    promedio_por_jugador[jugador] = puntos_por_jugador[jugador] / partidas_por_jugador[jugador]


#mapa con más puntos totales
mapa_mas_puntos = ""
max_puntos = 0

for mapa, total in puntos_por_mapa.items():
    if total > max_puntos:
        max_puntos = total
        mapa_mas_puntos = mapa


print("Total puntos por jugador:", puntos_por_jugador)
print("Mapas jugados:", mapas)
print("Promedio puntos por jugador:", promedio_por_jugador)
print("Mapa con más puntos:", mapa_mas_puntos, max_puntos)
