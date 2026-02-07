inventario = [
    {"producto": "Laptop", "categoria": "Electrónica", "stock": 5},
    {"producto": "Mouse", "categoria": "Electrónica", "stock": 25},
    {"producto": "Silla", "categoria": "Muebles", "stock": 2},
    {"producto": "Escritorio", "categoria": "Muebles", "stock": 0}
]

# categoría - lista de productos
productos_por_categoria = {}
# conjunto de productos agotados
agotados = set()
#productos con stock < 5 (primero lista, luego tupla)
bajo_stock = []

for item in inventario:
    producto = item["producto"]
    categoria = item["categoria"]
    stock = item["stock"]

    #productos por categoría
    if categoria not in productos_por_categoria:
        productos_por_categoria[categoria] = []
    productos_por_categoria[categoria].append(producto)

    #agotados
    if stock == 0:
        agotados.add(producto)

    #stock menor a 5 
    if stock < 5:
        bajo_stock.append(producto)

# convertir a tupla
bajo_stock = tuple(bajo_stock)

#total por categoría
total_categoria = {}
for categoria, lista_productos in productos_por_categoria.items():
    total_categoria[categoria] = len(lista_productos)


print("Productos por categoría:", productos_por_categoria)
print("Productos agotados:", agotados)
print("Productos con stock < 5:", bajo_stock)
print("Total por categoría:", total_categoria)
