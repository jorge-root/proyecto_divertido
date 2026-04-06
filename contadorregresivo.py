
#Si el usuario mete texto → vuelve a pedir número
#Si mete número negativo → mostrar:
#👉 “Ingresa un número válido”
#Solo salir cuando el número sea correcto


variable1 =0


def usuarioask ():
    respuesta = int (input(" hasta que numero quieres contar?"))
    return respuesta


variable1 = usuarioask()


while  variable1  >= 0:
    
    print(f"tu numero es: {variable1}")
    variable1 -=1



   

   



    









   
