# Problema 5 - Horas trabajadas de un equipo durante la semana

# Matriz con los recursos y las horas trabajadas de lunes a viernes
empleados = [
    ["Carlos", 8, 8, 8, 8, 8],
    ["Laura", 9, 8, 9, 8, 9],
    ["Andrés", 7, 8, 7, 8, 8],
    ["Diana", 10, 9, 10, 8, 9]
]

# Recorrer la matriz
for empleado in empleados:
    nombre = empleado[0]
    total = sum(empleado[1:])

    # Clasificar la jornada
    if total > 40:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario Estándar"

    # Mostrar resultados
    print("Nombre:", nombre)
    print("Total de horas:", total)
    print("Clasificación:", clasificacion)
    print("------------------------")
