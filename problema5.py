def calcular_horas(horas):
    return sum(horas)


recursos = []

for i in range(4):
    print(f"\nRecurso {i + 1}")
    nombre = input("Ingrese el nombre: ")

    horas = []
    dias = ["Lunes", "Martes", "Miércoles", "Jueves", "Viernes"]

    for dia in dias:
        cantidad = float(input(f"Ingrese las horas del {dia}: "))
        horas.append(cantidad)

    recursos.append([nombre, horas])


print("\n--- RESULTADOS ---")

for recurso in recursos:
    nombre = recurso[0]
    horas = recurso[1]

    total = calcular_horas(horas)

    if total > 40:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario estándar"

    print(f"Recurso: {nombre}")
    print(f"Total de horas: {total}")
    print(f"Clasificación: {clasificacion}")
    print("----------------------")
    