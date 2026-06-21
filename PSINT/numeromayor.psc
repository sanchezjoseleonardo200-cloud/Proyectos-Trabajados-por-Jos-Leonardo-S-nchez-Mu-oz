Algoritmo Mostrar_numero_mayor
	finir num, mayor, i Como Entero
	
    Para i <- 1 Hasta 5 Hacer
        Escribir "Ingrese un número: "
        Leer num
		
        Si i = 1 Entonces
            mayor <- num
        SiNo
            Si num > mayor Entonces
                mayor <- num
            FinSi
        FinSi
    FinPara
	
    Escribir "El número mayor es: ", mayor
FinAlgoritmo
