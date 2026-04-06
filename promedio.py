calificacion1 = 0
calificacion2 = 0
calificacion3 = 0
total = 0

x = 0
d=0
f =0
def calificaciones():
    A = float(input(" dame la calificacion 1 : "))
    B = float(input(" dame la calificacion 2 : "))
    C = float(input(" dame la calificacion 3 : "))
    
    return A, B, C

def sumacalificacion (a, b ,c):
    suma = a + b + c 
    return suma


def divicionde (sumando):
    promedio = sumando / 3
    return promedio


# --- AQUÍ ESTÁ EL ENVÍO DE PAQUETES (CORRECTO) ---

# 1. Atrapamos las 3 calificaciones que lanza la función
# (Las guardamos en x, d, f que definiste arriba)
x, d, f = calificaciones() 

# 2. Le enviamos esas cajas a la función de suma y atrapamos el TOTAL
total_suma = sumacalificacion(x, d, f)

# 3. Le enviamos el TOTAL a la función de división y atrapamos el PROMEDIO
resultado_final = divicionde(total_suma)

# Ahora solo lo imprimimos
print(f"tu promedio es:  {resultado_final}")
