opcion1= 0
dato1 = 0
q= 0
c =0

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
    
q=funcion_dificultad()

dato1 = selec_dificultad (q)

print (f"tu nivel de dificultad es: {dato1}")

       








