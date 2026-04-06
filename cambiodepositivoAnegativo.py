


R=0
def datos ():
    K=int(input("da un dato"))
    return K



def funcion (R):

    if R <= 0:
        resultado=abs(R)
        print(f"entro al if {resultado}")

    else:
        resultado= R

        print (f"entro al else {resultado}")
        return resultado

R=datos()
funcion(R)



