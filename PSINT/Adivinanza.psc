Algoritmo Adivinanza
	Definir numero, intento Como Entero
	
    numero <- 7
	
    Escribir "Adivine el número"
    Leer intento
	
    Mientras intento <> numero Hacer
        Si intento < numero Entonces
            Escribir "El número es mayor"
        SiNo
            Escribir "El número es menor"
        FinSi
		
        Leer intento
    FinMientras
	
    Escribir "Correcto"
	
FinAlgoritmo
