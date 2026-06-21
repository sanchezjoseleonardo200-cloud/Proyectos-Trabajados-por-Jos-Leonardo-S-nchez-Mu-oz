Algoritmo Compras_En_Tienda
	total <- 0
	
    Repetir
        Escribir "Ingrese nombre del producto: "
        Leer producto
		
        Escribir "Ingrese precio: "
        Leer precio
		
        total <- total + precio
		
        Escribir "¿Desea agregar otro producto? (si/no): "
        Leer continuar
		
    Hasta Que continuar = "no"
	
    Escribir "Total de la compra: ", total
	
    Si total > 100000 Entonces
        Escribir "Tiene descuento"
    SiNo
        Escribir "No tiene descuento"
    FinSi 
FinAlgoritmo
