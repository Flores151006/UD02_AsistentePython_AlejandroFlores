import random


def saludar():
    """Muestra un saludo. No recibe nada y no devuelve nada."""
    print("¡Hola! Bienvenido al programa de funciones sin parámetros.")


def mostrar_linea():
    """Dibuja una línea separadora."""
    print("-" * 40)


def tirar_dado():
    """Devuelve un número aleatorio del 1 al 6."""
    return random.randint(1, 6)


def pedir_nombre():
    """Pide el nombre al usuario y lo devuelve (sin dejarlo vacío)."""
    nombre = input("¿Cómo te llamas? ").strip()
    while nombre == "":
        nombre = input("El nombre no puede estar vacío. ¿Cómo te llamas? ").strip()
    return nombre


def numero_pi():
    """Devuelve una aproximación del número pi."""
    return 3.14159


# ------------------------------------------------------------
# Programa principal: pruebas de las funciones
# ------------------------------------------------------------
saludar()
mostrar_linea()

nombre = pedir_nombre()
print(f"Encantado, {nombre}.")
mostrar_linea()

print(f"Tiro el dado 3 veces: {tirar_dado()}, {tirar_dado()}, {tirar_dado()}")
print(f"El número pi vale aproximadamente {numero_pi()}")
mostrar_linea()
