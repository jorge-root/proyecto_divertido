variable1 = 0
a = 0
passw = 0

def solicitud_pass():
    clave1 = input("introduce tu contraseña: ")
    return clave1

def comparacion_pass(a):
    if a == "python1":
        return " login ok"
    else:
        return "passowrd incorrecto"
    
    
    


clave2 = solicitud_pass()
comparation = comparacion_pass (clave2)

print(f" hola ,{clave2},{comparation}")