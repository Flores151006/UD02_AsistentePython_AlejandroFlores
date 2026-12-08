def media_lista(numeros):
    # Devuelve la media de una lista. Si la lista está vacía devuelve 0.
    if len(numeros) == 0:
        return 0
    suma = 0
    for numero in numeros:
        suma = suma + numero
    return suma / len(numeros)


def esta_en_lista(lista, elemento):
    # Devuelve True si el elemento está en la lista y False si no.
    for cosa in lista:
        if cosa == elemento:
            return True
    return False


def contar_palabras(texto):
    # Devuelve un diccionario con cuántas veces aparece cada palabra.
    contador = {}
    palabras = texto.lower().split()   # split() separa el texto en palabras
    for palabra in palabras:
        if palabra in contador:
            contador[palabra] = contador[palabra] + 1
        else:
            contador[palabra] = 1
    return contador


def aprobados(notas):
    # Recibe un diccionario {alumno: nota} y devuelve una lista con los aprobados.
    lista = []
    for alumno in notas:
        if notas[alumno] >= 5:
            lista.append(alumno)
    return lista


def mejor_nota(notas):
    # Devuelve el alumno con la nota más alta y su nota (dos resultados).
    mejor_alumno = ""
    mejor = -1
    for alumno in notas:
        if notas[alumno] > mejor:
            mejor = notas[alumno]
            mejor_alumno = alumno
    return mejor_alumno, mejor


# ------------------------------------------------------------
# Programa principal: pruebas
# ------------------------------------------------------------
numeros = [4, 8, 15, 16, 23, 42]
print(f"Lista: {numeros}")
print(f"Media: {round(media_lista(numeros), 2)}")
print(f"Media de una lista vacía: {media_lista([])}")
print(f"¿Está el 15? {esta_en_lista(numeros, 15)}")
print(f"¿Está el 99? {esta_en_lista(numeros, 99)}")

texto = "el perro y el gato y el pájaro"
print(f"\nPalabras de '{texto}':")
print(contar_palabras(texto))

notas = {"Ana": 7.5, "Luis": 4.0, "Marta": 9.2, "Jorge": 5.0}
print(f"\nNotas: {notas}")
print(f"Aprobados: {aprobados(notas)}")
alumno, nota = mejor_nota(notas)
print(f"Mejor nota: {alumno} con un {nota}")
