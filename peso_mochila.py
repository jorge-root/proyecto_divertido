

cantidad = 0
peso_unitario = 0
peso_total = 0

def pesar_objetos ():
    numeroobjetos = float(input("cuantos objetos llevas? "))
    pesodeobjetos = float(input("cuanto pesa cada uno? "))
    return numeroobjetos, pesodeobjetos

def calcular_mochila(a,b):
    calculo = a * b
    return calculo

DATO1,DATO2 = pesar_objetos()

peso_total = calcular_mochila (DATO1,DATO2)

print(f"el peso total de tu mochila es: {peso_total}")







