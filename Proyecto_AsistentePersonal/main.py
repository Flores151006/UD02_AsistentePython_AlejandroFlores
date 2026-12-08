from funciones import *   # Importo todas las funciones


# Datos de ejemplo 
agenda = {"Lucía": "600111222", "Pablo": "600333444", "Ana": "600555666"}
productos = {"cuaderno": 20, "bolígrafo": 3, "mochila": 1}


# ------------------------------------------------------------
# 1. GESTIÓN DE COMPRAS
# ------------------------------------------------------------
def menu_compras():
    opcion = -1
    while opcion != 0:
        print("\n--- GESTIÓN DE COMPRAS ---")
        print("1. Precio final con descuento e IVA")
        print("2. Precio con IVA (sin descuento)")
        print("0. Volver")
        opcion = pedir_entero("Elige una opción: ")

        if opcion == 1:
            precio = pedir_numero("Precio del producto: ")
            descuento = pedir_numero("Descuento (%): ")
            while descuento > 100:
                print("Error: el descuento no puede ser mayor que 100.")
                descuento = pedir_numero("Descuento (%): ")
            iva = pedir_numero("IVA (%): ")
            precio_descuento, precio_final = calcular_precio(precio, descuento, iva)
            print(f"Precio con descuento: {round(precio_descuento, 2)} €")
            print(f"Precio final con IVA: {round(precio_final, 2)} €")
            pausa()

        elif opcion == 2:
            precio = pedir_numero("Precio del producto: ")
            # Aquí no pasamos descuento ni iva: se usan los valores por defecto (0 y 21)
            precio_descuento, precio_final = calcular_precio(precio)
            print(f"Precio con un 21% de IVA: {round(precio_final, 2)} €")
            pausa()

        elif opcion != 0:
            print("Opción no válida.")


# ------------------------------------------------------------
# 2. GESTIÓN ECONÓMICA
# ------------------------------------------------------------
def menu_economia():
    opcion = -1
    while opcion != 0:
        print("\n--- GESTIÓN ECONÓMICA ---")
        print("1. Presupuesto del mes")
        print("2. Repartir una cuenta")
        print("0. Volver")
        opcion = pedir_entero("Elige una opción: ")

        if opcion == 1:
            ingresos = pedir_numero("Ingresos del mes: ")
            alquiler = pedir_numero("Gasto en alquiler: ")
            comida = pedir_numero("Gasto en comida: ")
            transporte = pedir_numero("Gasto en transporte: ")
            ocio = pedir_numero("Gasto en ocio: ")
            total_gastos = sumar_gastos(alquiler, comida, transporte, ocio)
            ahorro = ingresos - total_gastos
            print(f"Total de gastos: {round(total_gastos, 2)} €")
            if ahorro >= 0:
                print(f"Te sobran {round(ahorro, 2)} €")
            else:
                print(f"Te faltan {round(-ahorro, 2)} €")
            pausa()

        elif opcion == 2:
            total = pedir_numero("Total de la cuenta: ")
            personas = pedir_entero("Número de personas: ", 1)   # mínimo 1 persona
            propina = pedir_numero("Propina (%): ")
            por_persona = repartir_cuenta(total, personas, propina)
            print(f"Cada persona paga {round(por_persona, 2)} €")
            pausa()

        elif opcion != 0:
            print("Opción no válida.")


# ------------------------------------------------------------
# 3. CONVERSORES
# ------------------------------------------------------------
def menu_conversores():
    opcion = -1
    while opcion != 0:
        print("\n--- CONVERSORES ---")
        print("1. Celsius a Fahrenheit")
        print("2. Fahrenheit a Celsius")
        print("3. Kilómetros a millas")
        print("4. Millas a kilómetros")
        print("5. Minutos a horas")
        print("6. Segundos a horas, minutos y segundos")
        print("0. Volver")
        opcion = pedir_entero("Elige una opción: ")

        if opcion == 1:
            celsius = pedir_numero("Grados Celsius: ", -273)
            print(f"{celsius} ºC son {round(celsius_a_fahrenheit(celsius), 2)} ºF")
            pausa()
        elif opcion == 2:
            fahrenheit = pedir_numero("Grados Fahrenheit: ", -459)
            print(f"{fahrenheit} ºF son {round(fahrenheit_a_celsius(fahrenheit), 2)} ºC")
            pausa()
        elif opcion == 3:
            km = pedir_numero("Kilómetros: ")
            print(f"{km} km son {round(km_a_millas(km), 2)} millas")
            pausa()
        elif opcion == 4:
            millas = pedir_numero("Millas: ")
            print(f"{millas} millas son {round(millas_a_km(millas), 2)} km")
            pausa()
        elif opcion == 5:
            minutos = pedir_numero("Minutos: ")
            print(f"{minutos} minutos son {round(minutos_a_horas(minutos), 2)} horas")
            pausa()
        elif opcion == 6:
            segundos = pedir_entero("Segundos: ")
            horas, minutos, resto = segundos_a_horas(segundos)
            print(f"{segundos} segundos son {horas} h, {minutos} min y {resto} s")
            pausa()
        elif opcion != 0:
            print("Opción no válida.")


# ------------------------------------------------------------
# 4. AGENDA DE CONTACTOS
# ------------------------------------------------------------
def menu_agenda():
    opcion = -1
    while opcion != 0:
        print("\n--- AGENDA DE CONTACTOS ---")
        print("1. Ver contactos (A-Z)")
        print("2. Ver contactos (Z-A)")
        print("3. Buscar contacto")
        print("4. Añadir contacto")
        print("0. Volver")
        opcion = pedir_entero("Elige una opción: ")

        if opcion == 1:
            mostrar_agenda(agenda)
            pausa()
        elif opcion == 2:
            mostrar_agenda(agenda, True)
            pausa()
        elif opcion == 3:
            texto = pedir_texto("Escribe el nombre o parte del nombre: ")
            encontrados = buscar_contacto(agenda, texto)
            if len(encontrados) == 0:
                print("No se ha encontrado ningún contacto.")
            for nombre in encontrados:
                print(f"- {nombre}: {agenda[nombre]}")
            pausa()
        elif opcion == 4:
            nombre = pedir_texto("Nombre: ")
            telefono = pedir_texto("Teléfono: ")
            if anadir_contacto(agenda, nombre, telefono):
                print(f"Contacto {nombre} añadido.")
            else:
                print(f"Error: {nombre} ya está en la agenda.")
            pausa()
        elif opcion != 0:
            print("Opción no válida.")


# ------------------------------------------------------------
# 5. GESTIÓN DE PRODUCTOS
# ------------------------------------------------------------
def menu_productos():
    opcion = -1
    while opcion != 0:
        print("\n--- GESTIÓN DE PRODUCTOS ---")
        print("1. Ver productos")
        print("2. Buscar producto")
        print("3. Registrar producto nuevo")
        print("4. Añadir unidades")
        print("5. Retirar unidades")
        print("6. Ver productos con poco stock")
        print("0. Volver")
        opcion = pedir_entero("Elige una opción: ")

        if opcion == 1:
            mostrar_productos(productos)
            pausa()
        elif opcion == 2:
            nombre = pedir_texto("Nombre del producto: ").lower()
            if nombre in productos:
                print(f"{nombre}: {productos[nombre]} unidades")
            else:
                print("Ese producto no existe.")
            pausa()
        elif opcion == 3:
            nombre = pedir_texto("Nombre del producto: ")
            stock = pedir_entero("Unidades: ")
            if registrar_producto(productos, nombre, stock):
                print(f"Producto {nombre} registrado.")
            else:
                print(f"Error: {nombre} ya estaba registrado.")
            pausa()
        elif opcion == 4:
            nombre = pedir_texto("Nombre del producto: ")
            cantidad = pedir_entero("Unidades a añadir: ", 1)
            if cambiar_stock(productos, nombre, cantidad):
                print("Stock actualizado.")
            else:
                print("Error: ese producto no existe.")
            pausa()
        elif opcion == 5:
            nombre = pedir_texto("Nombre del producto: ")
            cantidad = pedir_entero("Unidades a retirar: ", 1)
            if cambiar_stock(productos, nombre, -cantidad):
                print("Stock actualizado.")
            else:
                print("Error: el producto no existe o no hay tantas unidades.")
            pausa()
        elif opcion == 6:
            lista = productos_poco_stock(productos)   # usa el límite por defecto (5)
            print(f"Productos con menos de 5 unidades: {lista}")
            pausa()
        elif opcion != 0:
            print("Opción no válida.")


# ------------------------------------------------------------
# 6. UTILIDADES MATEMÁTICAS
# ------------------------------------------------------------
def menu_matematicas():
    opcion = -1
    while opcion != 0:
        print("\n--- UTILIDADES MATEMÁTICAS ---")
        print("1. Factorial")
        print("2. Fibonacci")
        print("3. Máximo común divisor (MCD)")
        print("0. Volver")
        opcion = pedir_entero("Elige una opción: ")

        if opcion == 1:
            n = pedir_entero("Número (máximo 100): ")
            if n > 100:
                print("Error: el número es demasiado grande.")
            else:
                print(f"El factorial de {n} es {factorial(n)}")
            pausa()
        elif opcion == 2:
            n = pedir_entero("Posición (máximo 30): ")
            if n > 30:
                print("Error: el número es demasiado grande.")
            else:
                print(f"El número de Fibonacci en la posición {n} es {fibonacci(n)}")
            pausa()
        elif opcion == 3:
            a = pedir_entero("Primer número: ", 1)
            b = pedir_entero("Segundo número: ", 1)
            print(f"El MCD de {a} y {b} es {mcd(a, b)}")
            pausa()
        elif opcion != 0:
            print("Opción no válida.")


# ------------------------------------------------------------
# 7. ANÁLISIS DE INFORMACIÓN
# ------------------------------------------------------------
def menu_analisis():
    opcion = -1
    while opcion != 0:
        print("\n--- ANÁLISIS DE INFORMACIÓN ---")
        print("1. Estadísticas (mínimo, máximo y media)")
        print("2. Ver los números mayores que un valor")
        print("0. Volver")
        opcion = pedir_entero("Elige una opción: ")

        if opcion == 1:
            numeros = pedir_lista_numeros()
            minimo, maximo, media = calcular_estadisticas(numeros)
            print(f"Números: {numeros}")
            print(f"Mínimo: {minimo}  Máximo: {maximo}  Media: {round(media, 2)}")
            pausa()
        elif opcion == 2:
            numeros = pedir_lista_numeros()
            limite = pedir_numero("Mostrar los mayores que: ")
            print(f"Números mayores que {limite}: {filtrar_mayores(numeros, limite)}")
            pausa()
        elif opcion != 0:
            print("Opción no válida.")


# ============================================================
# PROGRAMA PRINCIPAL
# El menú se repite hasta que el usuario escriba el 8
# ============================================================
opcion = 0
while opcion != 8:
    mostrar_menu()
    opcion = pedir_entero("Elige una opción: ")

    if opcion == 1:
        menu_compras()
    elif opcion == 2:
        menu_economia()
    elif opcion == 3:
        menu_conversores()
    elif opcion == 4:
        menu_agenda()
    elif opcion == 5:
        menu_productos()
    elif opcion == 6:
        menu_matematicas()
    elif opcion == 7:
        menu_analisis()
    elif opcion == 8:
        print("Saliendo ...")
    else:
        print("Opción no válida.")
