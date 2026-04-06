
c = 0
d = 0
resultado = 0

def consegir_datos():
    ataque = int(input("que ataque quieres dar ? "))
    critico = int(input("¿cual es tu critico?: "))
    return ataque, critico

def calcular_total(a, b):
    resultado = a * b
    return resultado

c,d = consegir_datos ()
resultado = calcular_total(c, d)
#calcular_total (c,d)

print(f"💥 ¡El impacto total es de {resultado} puntos!")