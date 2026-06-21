##Cajero Automatico

saldo = 1000000.0  
4

def consultar_saldo():
    print("\n--- CONSULTA DE SALDO ---")

    print(f"Su saldo disponible actual es: ${round(saldo, 2)}")
    print("-------------------------\n")



def realizar_deposito():
    global saldo  

    print("\n--- REALIZAR DEPÓSITO ---")
    monto_deposito = float(input("Ingrese la cantidad de dinero a depositar: $"))

    if monto_deposito > 0:
        saldo += monto_deposito 
        print(f"¡Depósito exitoso! Se han abonado ${monto_deposito} a su cuenta.")
    else:
        print("Error: El monto a depositar debe ser mayor a cero.")
    print("-------------------------\n")


def realizar_retiro():
    global saldo  

    print("\n--- REALIZAR RETIRO ---")
    monto_retiro = float(input("Ingrese la cantidad de dinero a retirar: $"))

    
    if monto_retiro <= 0:
        print("Error: El monto a retirar debe ser mayor a cero.")


    elif monto_retiro > saldo:
        print("Transacción rechazada: Fondos insuficientes.")
        print(f"Su saldo disponible es menor al monto solicitado.")


    else:
        saldo -= monto_retiro  
        print(f"¡Retiro exitoso! Por favor retire su dinero.")
        print(f"Se han descontado ${monto_retiro} de su cuenta.")
    print("-------------------------\n")


opcion = 0


while opcion != 4:
    print("===================================")
    print("     CAJERO AUTOMÁTICO BANCARIO    ")
    print("===================================")
    print("1. Consultar saldo")
    print("2. Realizar depósito")
    print("3. Efectuar retiro")
    print("4. Salir")
    print("===================================")

    opcion = int(input("Seleccione una opción: "))

    if opcion == 1:
        consultar_saldo()

    elif opcion == 2:
        realizar_deposito()

    elif opcion == 3:
        realizar_retiro()

    elif opcion == 4:
        print("Gracias por utilizar nuestros servicios financieros. ¡Feliz día!")

    else:
        print("Opción inválida. Por favor, seleccione una opción del 1 al 4.\n")