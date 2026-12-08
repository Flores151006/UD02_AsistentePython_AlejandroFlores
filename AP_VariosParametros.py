def area_rectangulo(base, altura):
    """Devuelve el área de un rectángulo."""
    return base * altura


# --- Parámetro opcional (tiene un valor por defecto) ---
def precio_con_descuento(precio, descuento=10):
    """Si no se indica descuento, se aplica un 10%."""
    return precio - precio * descuento / 100


# --- Varios resultados ---
def dividir(dividendo, divisor):
    """Devuelve el cociente y el resto de una división entera."""
    if divisor == 0:
        return None, None   # evitamos el error de dividir entre 0
    cociente = dividendo // divisor
    resto = dividendo % divisor
    return cociente, resto


# --- *args: cualquier cantidad de valores ---
def sumar_todos(*numeros):
    """Suma todos los números que reciba. *numeros se recibe como una tupla."""
    total = 0
    for n in numeros:
        total = total + n
    return total


# --- **kwargs: cualquier cantidad de datos con nombre ---
def mostrar_ficha(**datos):
    """Muestra una ficha con los datos que reciba. **datos se recibe como diccionario."""
    print("=== FICHA ===")
    for clave in datos:
        print(f"  {clave}: {datos[clave]}")


# ------------------------------------------------------------
# Programa principal: pruebas
# ------------------------------------------------------------
print(f"Área de un rectángulo 4 x 3: {area_rectangulo(4, 3)}")
print(f"Área usando argumentos por nombre: {area_rectangulo(altura=10, base=2)}")

print(f"50 € con el descuento por defecto: {precio_con_descuento(50)} €")
print(f"50 € con un 25% de descuento: {precio_con_descuento(50, 25)} €")

cociente, resto = dividir(17, 5)
print(f"17 entre 5: cociente {cociente}, resto {resto}")
cociente, resto = dividir(8, 0)
print(f"8 entre 0: cociente {cociente}, resto {resto} (no se puede dividir entre 0)")

print(f"Suma de 1, 2, 3: {sumar_todos(1, 2, 3)}")
print(f"Suma de 10, 20, 30, 40, 50: {sumar_todos(10, 20, 30, 40, 50)}")
print(f"Suma sin números: {sumar_todos()}")

mostrar_ficha(nombre="Alejandro", curso="Programación IA", ciudad="Sevilla")
mostrar_ficha(producto="Teclado", precio=29.99)
