def es_par(numero):
    """Devuelve True si el número es par y False si es impar."""
    return numero % 2 == 0


def cuadrado(numero):
    """Devuelve el número multiplicado por sí mismo."""
    return numero * numero


def contar_vocales(texto):
    """Cuenta cuántas vocales tiene un texto (con o sin tilde)."""
    contador = 0
    for letra in texto.lower():
        if letra in "aeiouáéíóú":
            contador = contador + 1
    return contador


def precio_con_iva(precio):
    """Devuelve el precio con el 21% de IVA."""
    return precio * 1.21


def es_mayor_de_edad(edad):
    """Devuelve True si la edad es 18 o más."""
    return edad >= 18


# ------------------------------------------------------------
# Programa principal: pruebas con diferentes datos
# ------------------------------------------------------------
for n in [4, 7, 0]:
    print(f"¿{n} es par? {es_par(n)}")

print(f"El cuadrado de 5 es {cuadrado(5)}")
print(f"El cuadrado de -3 es {cuadrado(-3)}")

print(f"'Hola mundo' tiene {contar_vocales('Hola mundo')} vocales")
print(f"'Programación' tiene {contar_vocales('Programación')} vocales")

print(f"100 € con IVA son {round(precio_con_iva(100), 2)} €")

# Prueba con un dato pedido al usuario (con validación)
while True:
    try:
        edad = int(input("Escribe tu edad: "))
        if edad < 0:
            print("La edad no puede ser negativa.")
        else:
            break
    except ValueError:
        print("Tienes que escribir un número entero.")

if es_mayor_de_edad(edad):
    print(f"Con {edad} años eres mayor de edad.")
else:
    print(f"Con {edad} años eres menor de edad.")
