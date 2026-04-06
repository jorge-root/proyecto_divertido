perosnaje1 = 0
clase1 = 0
nivel1 = 0

def pedir_nombre():
    personaje = input("dame el nombre de tu personaje: ")
    clase = input("elije la clase de tu personaje: ")
    nivel = int(input("elije tu nivel: "))

    return personaje,clase,nivel

def formar_ficha(n, c, lv):
    mensaje = f"CARACTERÍSTICAS: {n} el {c}, Nivel {lv}"
    return mensaje

def verificar_entrada(lv):
    if lv >= 10:
        return "¡Adelante, puedes pasar al calabozo! ⚔️"
    
    else: 
        return "Eres muy débil aún, vuelve cuando seas Nivel 10. 🛡️" 
    



perosnaje1, clase1, nivel1 = pedir_nombre()

ficha_final = formar_ficha(perosnaje1, clase1, nivel1)
nivel2 = verificar_entrada (nivel1)

print(f"tu ficha es:{nivel2} {ficha_final} ")
