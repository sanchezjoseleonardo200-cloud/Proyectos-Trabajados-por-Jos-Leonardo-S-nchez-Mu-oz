Algoritmo hacer_comer
	Escribir "¿Hay de comer en casa?(si/no):"
	leer comer
	
	si comer = "si" Entonces
		escribir "Prepare comida"
	SiNo
		si comer = "no" Entonces
			escribir "comprar comida"
		sino 
			escribir "error"
		FinSi
		
	FinSi
	
FinAlgoritmo
