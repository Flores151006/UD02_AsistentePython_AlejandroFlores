def doble_normal(x):
    return x * 2

doble = lambda x: x * 2


sumar = lambda a, b: a + b
es_par = lambda numero: numero % 2 == 0
precio_con_iva = lambda precio: precio * 1.21
celsius_a_fahrenheit = lambda celsius: celsius * 9 / 5 + 32
area_triangulo = lambda base, altura: base * altura / 2


# ------------------------------------------------------------
# Programa principal: pruebas
# ------------------------------------------------------------
print(f"Doble de 7 con función normal: {doble_normal(7)}")
print(f"Doble de 7 con lambda: {doble(7)}")
print(f"3 + 4 = {sumar(3, 4)}")
print(f"100 € con IVA son {round(precio_con_iva(100), 2)} €")
print(f"Área de un triángulo de base 6 y altura 4: {area_triangulo(6, 4)}")

# Usamos una lambda dentro de un bucle
print("\n¿Qué números son pares?")
numeros = [3, 8, 11, 20, 7]
for numero in numeros:
    print(f"{numero} -> {es_par(numero)}")

# Tabla de temperaturas usando la lambda
print("\nTabla de temperaturas:")
for celsius in [0, 10, 20, 30, 40]:
    print(f"{celsius} ºC = {celsius_a_fahrenheit(celsius)} ºF")
