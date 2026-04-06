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

perosnaje1, clase1, nivel1 = pedir_nombre()

ficha_final = formar_ficha(perosnaje1, clase1, nivel1)


print(f"tu ficha es: {ficha_final} ")




