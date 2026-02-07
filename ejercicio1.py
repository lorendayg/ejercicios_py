ventas=[
    ("Ana","Enero","Laptop",2,15000),
    ("Luis","Enero","Mouse",10,250),
    ("Ana","Febrero","Laptop",1,15000),
    ("Luis","Febrero","Teclado",5,800),
    ("Ana","Enero","Mouse",3,250)
]
# 1) Total de ingresos por empleado
total_empleado = {}

# 2) Productos únicos vendidos
productos_unicos = set()

# 3) Total de ingresos por mes
total_mes = {}

for venta in ventas:

    empleado = venta[0]
    mes = venta[1]
    producto = venta[2]
    cantidad = venta[3]
    precio = venta[4]

    dinero = cantidad * precio

    # ---- sumar por empleado ----
    if empleado not in total_empleado:
        total_empleado[empleado] = 0
    total_empleado[empleado] += dinero

    # ---- productos únicos ----
    productos_unicos.add(producto)

    # ---- sumar por mes ----
    if mes not in total_mes:
        total_mes[mes] = 0
    total_mes[mes] += dinero


# 4) Empleado con mayores ingresos
mayor_empleado = ""
mayor_ingreso = 0

for empleado, ingreso in total_empleado.items():
    if ingreso > mayor_ingreso:
        mayor_ingreso = ingreso
        mayor_empleado = empleado


print("Total por empleado:", total_empleado)
print("Productos únicos:", productos_unicos)
print("Total por mes:", total_mes)
print("Empleado con más ingresos:", mayor_empleado, mayor_ingreso)



    



