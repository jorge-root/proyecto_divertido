
def funcionsum(A,B):
     resultadok = A + B
     return resultadok

total = funcionsum(2,5)
#print("la suma es ",total)

def funcionres(C,D):
     Result = C - D
     return Result
totalresta = funcionres(5,4)
#print ("la resta es",totalresta)

cadena1 = [1,2,3,4,5,6,7]

for i, n in enumerate(cadena1):
     enumerate = enumerate 
    # print(f"el numero actual es{i + 1} {n}")


def multt(E,F):
     PRODUCT = (E) * (F)
     return PRODUCT
RESULPRODUCT= multt(3,5)
#print("el producto es ", RESULPRODUCT)

def cociente(G,H):
     COCI= G/H
     return COCI
RESULTCOCI= cociente(8,4)
print("el cociente es " ,RESULTCOCI)

def request():
    final = input("da el dato 1 :")
    final2 = inpunt("da el dato 2 :")
    return final, final2

def mostrar_menu():
    print("\n--- 🎮 MENÚ DE Calculadora ---")
    print("1. Suma")
    print("2. Reta")
    print("3. Multiplicar")
    print("4. Divicion")

# Bucle principal del juego
while True:
    mostrar_menu()
    opcion = input("¿Qué quieres hacer? (Elige 1, 2 3 o 4): ")

    if opcion == "1":
        print("⚔️ ¡SUMA!")
        print(f"suma", request)
        

    elif opcion == "2":
        print("🎒 RESTA...")
    elif opcion == "3":
        print("👋 MULTIPLICACION!")
    elif opcion == "4":
        print("DIVICION")
         # <--- Esto rompe el bucle y cierra el menú
    else:
     
        print("❌ Opción no válida, intenta de nuevo.")
        break # <--- Esto rompe el bucle y cierra el menú




