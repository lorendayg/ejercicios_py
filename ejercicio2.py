asistencia = [
    ("Matematicas","Juan","2024-09-01"),
    ("Matematicas","Ana","2024-09-01"),
    ("Fisica","Juan","2024-09-01"),
    ("Matematicas","Juan","2024-09-02"),
    ("Fisica","Ana","2024-09-02")
]
#Crear un diccionario donde cada asignatura tenga un conjunto de alumnos que asistieron.
materias={}
for registro in asistencia:
    asignatura = registro [0]
    alumno = registro [1]
    fecha = registro [2]
    if asignatura not in materias:
        materias[asignatura] = set()
    materias[asignatura].add(alumno)
#Calcular cuántos días distintos asistió cada alumno.
dias_por_alumno = {}

for registro in asistencia:
    alumno = registro[1]
    fecha = registro[2]
    
    if alumno not in dias_por_alumno:
        dias_por_alumno[alumno] = set()
    dias_por_alumno[alumno].add(fecha)     

alumnos_por_asignatura = {}

for registro in asistencia:
    asignatura = registro [0]
    alumno = registro[1]
    
    if asignatura not in alumnos_por_asignatura:
        alumnos_por_asignatura[asignatura] = set()
    alumnos_por_asignatura[asignatura].add(alumno)  

contador_asistencias = {} 
for registro in asistencia:
    alumno = registro[1]

    if alumno not in contador_asistencias:
        contador_asistencias[alumno] = 0

    contador_asistencias[alumno] += 1 
#Identificar al alumno con mayor número de asistencias totales.
mayor_alumno = ""
mayor_numero = 0

for alumno, total in contador_asistencias.items():
    if total > mayor_numero:
        mayor_numero = total
        mayor_alumno = alumno
for alumno, fechas in dias_por_alumno.items():
    print(alumno, len(fechas))

print("Materias y alumnos:", alumnos_por_asignatura)

print("Dias distintos por alumno:")
for alumno, fechas in dias_por_alumno.items():
    print(alumno, len(fechas))

print("Alumno con mas asistencia:", mayor_alumno, mayor_numero)



