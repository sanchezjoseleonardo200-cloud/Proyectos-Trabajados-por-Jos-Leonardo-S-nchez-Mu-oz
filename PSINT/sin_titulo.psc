Algoritmo CjeroAutomatico
	definir saldo, monto, opcion como real
	definir continuar Como Logico
	
	
	saldo <- 100000
	continuar <- Verdadero
	
	Mientras continuar hacer 
		Limpiar Pantalla
		Escribir "1 Consultar salto disponible"
		Escribir  "2 Retirar dinero "
		Escribir  "3 Depositar dinero"
		escribir  "4 Salir"
		Escribir  "Seleciione una opcion (1-4):"
		Leer opcion
		
		Segun opcion hacer
			1: Escribir "Su saldo es:$,"saldo
				Escribir  "Prsione enter para continuar"
				Esperar Tecla
				
				
			2:1 escribir "Ingrese monto a retirar: "
				leer monto
				si monto > saldo
				

				
				
				
	
		FinSegun
	FinMientras
	
FinAlgoritmo
