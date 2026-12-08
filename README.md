# UD02 – Mi Asistente Personal en Python

**Autor:** Alejandro Flores
**Asignatura:** Programación IA 2026/27 – Proyecto Python Funciones

Programa de consola con un menú para hacer operaciones del día a día: compras, economía, conversores, agenda, productos, matemáticas y análisis de datos. También incluye un archivo de ejercicios por cada tipo de función.

## Estructura

```
UD02_AsistentePython_AlejandroFlores/
├── AP_SinParametros.py        Funciones sin parámetros
├── AP_UnParametro.py          Funciones con un parámetro
├── AP_VariosParametros.py     Varios parámetros, opcionales, *args, **kwargs y varios resultados
├── AP_ListasDiccionarios.py   Funciones con listas y diccionarios
├── AP_Recursividad.py         Funciones recursivas
├── APLambda.py                Funciones lambda
├── Proyecto_AsistentePersonal/
│   ├── main.py                Menú principal y submenús
│   └── funciones.py           Funciones del asistente
└── README.md
```

## Cómo ejecutarlo

Solo hace falta Python 3.

```bash
cd Proyecto_AsistentePersonal
python main.py
```

Los archivos `AP_*.py` se ejecutan cada uno por separado, por ejemplo `python AP_Recursividad.py`.

## Menú del asistente

1. **Gestión de compras:** precio con descuento e IVA.
2. **Gestión económica:** presupuesto del mes y reparto de una cuenta con propina.
3. **Conversores:** temperaturas, distancias y tiempos.
4. **Agenda de contactos:** ver (A-Z o Z-A), buscar y añadir contactos.
5. **Gestión de productos:** ver, buscar, registrar, añadir/retirar unidades y ver los que tienen poco stock.
6. **Utilidades matemáticas:** factorial, Fibonacci y MCD (recursivos).
7. **Análisis de información:** mínimo, máximo y media, y filtrar números mayores que un valor.
8. **Salir.**

## Requisitos y dónde se cumplen (`funciones.py`)

| Requisito | Funciones |
|---|---|
| Sin parámetros | `mostrar_menu()`, `pausa()`, `pedir_lista_numeros()` |
| Varios parámetros | `calcular_precio()`, `repartir_cuenta()`, `cambiar_stock()` |
| Parámetros opcionales | `calcular_precio(precio, descuento=0, iva=21)`, `repartir_cuenta(total, personas, propina=0)`, `pedir_numero(mensaje, minimo=0)`, `mostrar_agenda(agenda, al_reves=False)` |
| `*args` | `sumar_gastos(*gastos)` |
| Varios resultados | `calcular_precio()` (2), `segundos_a_horas()` (3), `calcular_estadisticas()` (3) |
| Recursiva | `factorial()`, `fibonacci()`, `mcd()` |
| Lambdas | `celsius_a_fahrenheit`, `fahrenheit_a_celsius`, `km_a_millas`, `millas_a_km`, `minutos_a_horas` |
| Listas y diccionarios | agenda y productos son diccionarios; `buscar_contacto()`, `productos_poco_stock()`, `filtrar_mayores()` devuelven listas |
| Validaciones | `pedir_numero()`, `pedir_entero()`, `pedir_texto()` con `try/except` |
| Menú que se repite | bucle `while opcion != 8` en `main.py` |

## Validaciones

- Si se escriben letras donde va un número, se vuelve a pedir.
- Se aceptan decimales con coma o con punto (`3,5` o `3.5`).
- No se aceptan precios, gastos ni cantidades negativas, ni descuentos de más del 100 %.
- Una cuenta no se puede repartir entre 0 personas.
- No se puede retirar más stock del que hay ni registrar un producto o contacto repetido.
- El factorial se limita a 100 y Fibonacci a 30 para que la recursividad no tarde demasiado.
