def pedir_numero(mensaje, minimo=0):
    # Pide un número con decimales.
    # Si el usuario escribe letras o un número menor que "minimo", lo vuelve a pedir.
    # "minimo" es OPCIONAL: si no se pone, vale 0.
    while True:
        texto = input(mensaje)
        texto = texto.replace(",", ".")   # con esto si el usuario pone "," o "." no pasa nada da igual cual ponga
        try:
            numero = float(texto)
            if numero >= minimo:
                return numero
            print(f"Error: el número tiene que ser {minimo} o más.")
        except ValueError:
            print("Error: tienes que escribir un número.")


def pedir_entero(mensaje, minimo=0):
    # Igual que pedir_numero, pero solo acepta números enteros sin decimales.
    while True:
        texto = input(mensaje)
        try:
            numero = int(texto)
            if numero >= minimo:
                return numero
            print(f"Error: el número tiene que ser {minimo} o más.")
        except ValueError:
            print("Error: tienes que escribir un número entero.")


def pedir_texto(mensaje):
    # Pide un texto y no deja que se quede vacío.
    texto = input(mensaje).strip()
    while texto == "":
        print("Error: no puedes dejarlo vacío.")
        texto = input(mensaje).strip()
    return texto


def pedir_lista_numeros():
    # Pregunta cuántos números hay, los pide uno a uno
    # y devuelve una lista con todos ellos.
    cantidad = pedir_entero("¿Cuántos números vas a escribir? ", 1)
    numeros = []
    for i in range(cantidad):
        numero = pedir_numero(f"Número {i + 1}: ")
        numeros.append(numero)
    return numeros


def pausa():
    # Espera a que el usuario pulse Enter.
    input("\nPulsa Enter para continuar...")


def mostrar_menu():
    # Muestra el menú principal.
    print("\n===== MI ASISTENTE PERSONAL =====")
    print("1. Gestión de compras")
    print("2. Gestión económica")
    print("3. Conversores")
    print("4. Agenda de contactos")
    print("5. Gestión de productos")
    print("6. Utilidades matemáticas")
    print("7. Análisis de información")
    print("8. Salir")


# ------------------------------------------------------------
# 1. GESTIÓN DE COMPRAS
# ------------------------------------------------------------

def calcular_precio(precio, descuento=0, iva=21):
    # Función con VARIOS PARÁMETROS. descuento e iva son OPCIONALES.
    # Devuelve DOS RESULTADOS: el precio con descuento y el precio final con IVA.
    precio_descuento = precio - precio * descuento / 100
    precio_final = precio_descuento + precio_descuento * iva / 100
    return precio_descuento, precio_final


# ------------------------------------------------------------
# 2. GESTIÓN ECONÓMICA
# ------------------------------------------------------------

def sumar_gastos(*gastos):
    # Función con *args: puede recibir todos los gastos que queramos.
    # Dentro de la función, "gastos" funciona como una lista.
    total = 0
    for gasto in gastos:
        total = total + gasto
    return total


def repartir_cuenta(total, personas, propina=0):
    # Reparte una cuenta entre varias personas. La propina (en %) es opcional.
    total_con_propina = total + total * propina / 100
    return total_con_propina / personas


# ------------------------------------------------------------
# 3. CONVERSORES (con funciones LAMBDA)
# Una lambda es una función corta de una sola línea.
# ------------------------------------------------------------

celsius_a_fahrenheit = lambda celsius: celsius * 9 / 5 + 32
fahrenheit_a_celsius = lambda fahrenheit: (fahrenheit - 32) * 5 / 9
km_a_millas = lambda km: km * 0.621371
millas_a_km = lambda millas: millas / 0.621371
minutos_a_horas = lambda minutos: minutos / 60


def segundos_a_horas(segundos):
    # Convierte segundos en horas, minutos y segundos.
    # Devuelve TRES RESULTADOS.
    horas = segundos // 3600          # // es la división entera
    resto = segundos % 3600           # % es el resto de la división
    minutos = resto // 60
    segundos_sueltos = resto % 60
    return horas, minutos, segundos_sueltos


# ------------------------------------------------------------
# 4. AGENDA DE CONTACTOS
# La agenda es un diccionario:  {"Ana": "600111222", "Pablo": "600333444"}
# La clave es el nombre y el valor es el teléfono.
# ------------------------------------------------------------

def mostrar_agenda(agenda, al_reves=False):
    # Muestra los contactos ordenados por nombre.
    # al_reves es opcional: si vale True, se ordenan de la Z a la A.
    if len(agenda) == 0:
        print("La agenda está vacía.")
        return
    nombres = sorted(agenda, reverse=al_reves)   # lista de nombres ordenada
    for nombre in nombres:
        print(f"- {nombre}: {agenda[nombre]}")


def buscar_contacto(agenda, texto):
    # Devuelve una lista con los nombres que contienen el texto buscado.
    # No distingue mayúsculas: "lu" encuentra a "Lucía".
    encontrados = []
    for nombre in agenda:
        if texto.lower() in nombre.lower():
            encontrados.append(nombre)
    return encontrados


def anadir_contacto(agenda, nombre, telefono):
    # Añade un contacto. Devuelve False si ese nombre ya estaba en la agenda.
    if nombre in agenda:
        return False
    agenda[nombre] = telefono
    return True


# ------------------------------------------------------------
# 5. GESTIÓN DE PRODUCTOS
# Los productos son un diccionario:  {"cuaderno": 20, "boli": 3}
# La clave es el nombre y el valor es el stock (unidades que hay).
# Los nombres se guardan en minúsculas para que la búsqueda sea más fácil.
# ------------------------------------------------------------

def mostrar_productos(productos):
    if len(productos) == 0:
        print("No hay productos.")
        return
    for nombre in productos:
        print(f"- {nombre}: {productos[nombre]} unidades")


def registrar_producto(productos, nombre, stock=0):
    # Añade un producto nuevo. Devuelve False si ya existía.
    nombre = nombre.lower()
    if nombre in productos:
        return False
    productos[nombre] = stock
    return True


def cambiar_stock(productos, nombre, cantidad):
    # Suma unidades (cantidad positiva) o las quita (cantidad negativa).
    # Devuelve False si el producto no existe o si el stock quedaría en negativo.
    nombre = nombre.lower()
    if nombre not in productos:
        return False
    if productos[nombre] + cantidad < 0:
        return False
    productos[nombre] = productos[nombre] + cantidad
    return True


def productos_poco_stock(productos, limite=5):
    # Devuelve una lista con los productos que tienen menos unidades que el límite.
    lista = []
    for nombre in productos:
        if productos[nombre] < limite:
            lista.append(nombre)
    return lista


# ------------------------------------------------------------
# 6. UTILIDADES MATEMÁTICAS (funciones RECURSIVAS)
# Una función recursiva se llama a sí misma. Siempre necesita
# un CASO BASE, que es cuando deja de llamarse.
# ------------------------------------------------------------

def factorial(n):
    # Ejemplo: factorial(4) = 4 * 3 * 2 * 1 = 24
    if n <= 1:                    # CASO BASE
        return 1
    return n * factorial(n - 1)   # se llama a sí misma con un número más pequeño


def fibonacci(n):
    # Serie de Fibonacci: 0, 1, 1, 2, 3, 5, 8, 13...
    # Cada número es la suma de los dos anteriores.
    if n <= 1:                    # CASO BASE: fibonacci(0) = 0 y fibonacci(1) = 1
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)


def mcd(a, b):
    # Máximo común divisor (algoritmo de Euclides).
    if b == 0:                    # CASO BASE
        return a
    return mcd(b, a % b)


# ------------------------------------------------------------
# 7. ANÁLISIS DE INFORMACIÓN
# ------------------------------------------------------------

def calcular_estadisticas(numeros):
    # Recibe una lista de números.
    # Devuelve tres resultados: el mínimo, el máximo y la media.
    minimo = min(numeros)
    maximo = max(numeros)
    media = sum(numeros) / len(numeros)
    return minimo, maximo, media


def filtrar_mayores(numeros, limite):
    # Devuelve una lista solo con los números mayores que el límite.
    resultado = []
    for numero in numeros:
        if numero > limite:
            resultado.append(numero)
    return resultado
