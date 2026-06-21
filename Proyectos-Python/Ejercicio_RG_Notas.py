# Lista 
estudiantes = []



def registrar_estudiante():
    print("\n--- REGISTRO DE ESTUDIANTE ---")

    identificacion = input("Ingrese la identificación del estudiante: ")
    nombre = input("Ingrese el nombre completo: ")

    
    nota1 = float(input("Ingrese la nota 1: "))
    nota2 = float(input("Ingrese la nota 2: "))
    nota3 = float(input("Ingrese la nota 3: "))

    promedio = (nota1 + nota2 + nota3) / 3

    if promedio >= 3.0:
        estado = "Aprobado"
    else:
        estado = "Reprobado"

    estudiante = (identificacion, nombre, promedio, estado)

    estudiantes.append(estudiante)

    print(f"Estudiante {nombre} registrado correctamente.\n")



def mostrar_resumen():
    print("\n--- RESUMEN DE ESTUDIANTES REGISTRADOS ---")

    
    if len(estudiantes) == 0:
        print("No hay estudiantes registrados en el sistema.")
    else:
        for est in estudiantes:
            print("-----------------------------------------")
            print("Identificación:", est[0])
            print("Nombre:        ", est[1])
            print("Promedio Final:", round(est[2], 2))
            print("Estado:        ", est[3])
        print("-----------------------------------------")
    print()


##Mneu
opcion = 0

while opcion != 3:
    print("===================================")
    print("   SISTEMA DE REGISTRO ACADÉMICO   ")
    print("===================================")
    print("1. Registrar estudiante y notas")
    print("2. Mostrar resumen de estudiantes")
    print("3. Salir")
    print("===================================")

    opcion = int(input("Seleccione una opción: "))

    if opcion == 1:
        registrar_estudiante()

    elif opcion == 2:
        mostrar_resumen()

    elif opcion == 3:
        print("Saliendo del sistema académico...")

    else:
        print("Opción inválida. Intente de nuevo.")