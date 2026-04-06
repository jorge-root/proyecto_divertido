motor1 = 0
motor2 = 0
motor3 = 0
total = 0

def reviarmotores():
    l1= float(input("cuantos litros hay en el Motor A? "))
    l2= float(input("cuantos litros hay en el Motor A? "))
    l3= float(input("cuantos litros hay en el Motor A? "))
    return l1, l2, l3

def sumar (a,b,c):
    suma= a + b+ c
    return suma


motor1, motor2, motor3 = reviarmotores ()
total = sumar( motor1 , motor2 , motor3 )
print(f" el conbustible total es: {total}")


