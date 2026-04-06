opcion1= 0
c =0
e= 0

dif = 0

def funcion_dificultad ():
    dificultad = int(input("cual es el nivel de dificultad que quieres_1,2 o 3?:"))
    return dificultad

def selec_dificultad (opcion1):

    if opcion1 ==1:
        return "dificultan facil"
    elif opcion1 ==2:
        return "dificultad media"
    elif opcion1 == 3 :
        return "dificultad alta"
    else:
        return "esa dificultad no existe troll"
    


def calcular_tesoro(dif):
     if dif ==1:
         return 100
     elif dif == 2:
         return 200
     elif dif == 3:
         return 500
     else :
         return 0
     
      
    
q=funcion_dificultad()

dato1 = selec_dificultad (q)
dato2 = calcular_tesoro (q)

print (f"tu nivel de dificultad es: {dato1} y ganaste {dato2} puntos")


while True: # Esto significa "Repite esto para siempre"
    q = funcion_dificultad()

    # Si el usuario pone 0, salimos del juego
    if q == 0:
        print("¡Gracias por jugar! 👋")
        break # <--- El martillo que rompe el bucle

    dato1 = selec_dificultad(q)
    dato2 = calcular_tesoro(q)
    print(f"Dificultad: {dato1} | Oro: {dato2}")
