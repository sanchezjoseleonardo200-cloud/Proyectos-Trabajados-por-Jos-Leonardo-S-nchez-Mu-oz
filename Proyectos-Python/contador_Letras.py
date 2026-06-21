## SISTEMA DE CONTADOR DE PALABRAS


def contar_palabras(texto):
    lista_palabras = texto.split()

    cantidad = len(lista_palabras)
    print("--- CONTAR PALABRAS ----")
    print(f"El texto contienen: {cantidad} palabras.")
    print("----------------------------------")


def contar_caracteres(texto):
    total_con_espacios = len(texto)

    texto_sin_espacios = texto.replace(" ","")
    total_sin_espacios = len(texto_sin_espacios)

    print("---CONTEO DE CARACTERES---")
    print(f"Toatal (con espacios en blanco): {total_con_espacios}")
    print("/--------/")

        
def contar_vocales(texto):
    texto_minuscula = texto.lower()

    vocales = "aeiouáéíóú"
    contador = 0

    for letra in texto_minuscula:
        if letra in vocales:
            contador += 1
    print("---CONTEO DE VOCALES---")
    print(f"El numero total de vocales en el texto es: {contador} ")
    print("------------------------------\n")

ejecutando_programa = True
while ejecutando_programa:
        print("=====================================")
        print("             ANALIZAR TEXTO          ")
        print("=====================================")
        frase = input("Ingrese la frase o texto a analizar:\n>")
        
        if frase.strip() == "":
            print("Error: No ha ingresado ningun texto. Intente de nuevo \n>")
            continue
    
        opcion = 0
        while opcion !=4:
            print(f"\n[ texto actual: \"{frase}\"]")
            print("1 contar cantidad de palabras")
            print("2 Contar cantidad de caracteres")
            print("3 Contar numero de vocales")
            print("4. Analizar otra frase / salir")
            print("===================================")

            opcion = int(input("Seleccione uns opcion: "))

            if opcion == 1:
                contar_palabras(frase)
            elif opcion == 2:
                contar_caracteres(frase)
            elif opcion == 3:
                contar_vocales(frase)
            elif opcion ==4:
                print("Saliendo del sistema..")
            ejecutando_programa = False
