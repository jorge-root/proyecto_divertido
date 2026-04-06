

   
numero_elegido = 0
opcion = 0


def solicitud_de_numero():
    numero = int(input("dame un numero: "))
    return numero


def menu_dos_opciones():
    opciones = int(input("elige una opcion:\n1.- descendente\n2.- ascendente\n"))
    return opciones


def seleccion(numero_elegido, opcion):

    if opcion == 1:  # descendente
        if numero_elegido >= 0:
            while numero_elegido >= 0:
                print(numero_elegido)
                numero_elegido -= 1
        else:
            while numero_elegido <= 0:
                print(numero_elegido)
                numero_elegido += 1

    elif opcion == 2:  # ascendente
        if numero_elegido >= 0:
            contador = 0
            while contador <= numero_elegido:
                print(contador)
                contador += 1
        else:
            contador = 0
            while contador >= numero_elegido:
                print(contador)
                contador -= 1
    
   

# 🔥 AQUÍ CONECTAMOS TODO (ESTO TE FALTABA)

numero_elegido = solicitud_de_numero()
opcion = menu_dos_opciones()

seleccion(numero_elegido, opcion)
solicitud_de_numero()

