salida = 0
salida1 = 0

def menu():
    salida = int (input ("da primer dato: "))
    salida1 = int (input ("dame le dato dos: "))
    return salida,salida1

resultado = menu ()
print("el dato es : ",resultado)
