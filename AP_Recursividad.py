def cuenta_atras(n):
    """Muestra n, n-1, ..., 1 y luego '¡Despegue!'."""
    if n == 0:                 # CASO BASE
        print("¡Despegue!")
        return
    print(n)
    cuenta_atras(n - 1)


def factorial(n):
    """n! = n * (n-1) * ... * 1"""
    if n <= 1:                 # CASO BASE
        return 1
    return n * factorial(n - 1)


def fibonacci(n):
    """Número n de la serie de Fibonacci: 0, 1, 1, 2, 3, 5, 8..."""
    if n <= 1:                 # CASO BASE
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)


def mcd(a, b):
    """Máximo común divisor (algoritmo de Euclides)."""
    if b == 0:                 # CASO BASE
        return a
    return mcd(b, a % b)


def potencia(base, exponente):
    """base elevado a exponente (exponente entero y positivo)."""
    if exponente == 0:         # CASO BASE
        return 1
    return base * potencia(base, exponente - 1)


def suma_digitos(n):
    """Suma las cifras de un número. Ej: 1234 -> 1+2+3+4 = 10"""
    if n < 10:                 # CASO BASE
        return n
    return n % 10 + suma_digitos(n // 10)


# ------------------------------------------------------------
# Programa principal: pruebas
# ------------------------------------------------------------
cuenta_atras(5)

for n in [0, 1, 5, 10]:
    print(f"{n}! = {factorial(n)}")

serie = []
for i in range(10):
    serie.append(fibonacci(i))
print(f"Primeros 10 de Fibonacci: {serie}")

print(f"MCD(48, 18) = {mcd(48, 18)}")
print(f"MCD(17, 5) = {mcd(17, 5)}")
print(f"2 elevado a 10 = {potencia(2, 10)}")
print(f"Suma de las cifras de 1234 = {suma_digitos(1234)}")
