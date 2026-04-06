
#Si el usuario mete texto → vuelve a pedir número
#Si mete número negativo → mostrar:
#👉 “Ingresa un número válido”
#Solo salir cuando el número sea correcto



##
intentos_fallidos = 0

while True:
    entrada = input("Dame el número para iniciar el conteo regresivo: ")
    
    try:
        # Paso 1: Validar que sea un número
        
        numero = int(entrada)
        
        # Si llega aquí, el número es válido y salimos de la validación
        break
        
    except ValueError:
        # Paso 2: Contar errores si mete texto
        intentos_fallidos += 1
        
        print(f"Error #{intentos_fallidos}: '{entrada}' no es un número.")
        if entrada <0:
            print("numero negativo")


# Paso 3: Hacer la regresión (fuera del while de validación)
print("\n--- Iniciando cuenta regresiva ---")
while numero >= 0:
    print(numero)
    numero -= 1  # Aquí es donde ocurre la magia de la regresión


while True:
    numero=input("dame el numero que quieres contar: ")
    try:
        numero=int(numero)
        #llamar a una funcion donde contine el ciclo
        funcion(numero)
        break
    except:
        print("no es un numero")
