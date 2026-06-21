Algoritmo CajeroAutomatico
    Definir saldo, monto, opcion Como real
    Definir continuar Como Logico
    
    
    saldo <- 1000000 
    continuar <- Verdadero
    
    Mientras continuar Hacer
        Limpiar Pantalla
        Escribir "=== CAJERO AUTOMÁTICO ==="
        Escribir "1. Consultar Saldo"
        Escribir "2. Retirar Dinero"
        Escribir "3. Depositar Dinero"
        Escribir "4. Salir"
        Escribir "Seleccione una opción (1-4): "
        Leer opcion
		
        
        Segun opcion Hacer
            1:
                Escribir "Su saldo actual es: $", saldo
                Escribir "Presione Enter para continuar..."
                Esperar Tecla
            2:
                Escribir "Ingrese el monto a retirar: "
                leer monto
                Si monto > saldo Entonces
                    Escribir "Fondos insuficientes. Su saldo es de: $", saldo
                Sino
                    Si monto <= 0 Entonces
                        Escribir "Monto no válido."
                    Sino
                        saldo <- saldo - monto
                        Escribir "Retiro exitoso. Retire su dinero."
                        Escribir "Nuevo saldo: $", saldo
                    FinSi
                FinSi
                Escribir "Presione Enter para continuar..."
                Esperar Tecla
            3:
                Escribir "Ingrese el monto a depositar: "
                Leer monto
                Si monto <= 0 Entonces
                    Escribir "Monto no válido."
                Sino
                    saldo <- saldo + monto
                    Escribir "Depósito exitoso."
                    Escribir "Nuevo saldo: $", saldo
                FinSi
                Escribir "Presione Enter para continuar..."
                Esperar Tecla
            4:
                Escribir "Gracias por usar nuestros servicios. ¡Buen día!"
                continuar <- Falso
            De Otro Modo:
                Escribir "Opción inválida. Intente de nuevo."
                Escribir "Presione Enter para continuar..."
                Esperar Tecla
				
				
				
        FinSegun
    FinMientras
FinAlgoritmo