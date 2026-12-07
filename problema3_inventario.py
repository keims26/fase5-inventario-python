# Fundamentos de Programación - Código 213022
# Fase 5 - Evaluación Final POA
# Problema 3: Inventario 

# Matriz de inventario
# Formato de cada fila: [Código, Nombre, Stock actual, Stock mínimo]
inventario = [
    ["A001", "Cuaderno", 50, 80],
    ["A002", "Lapicero", 120, 100],
    ["A003", "Borrador", 15, 30],
    ["A004", "Regla", 40, 40],
    ["A005", "Tijeras", 8, 20],
    ["A006", "Marcador", 0, 25],
]


def calcular_cantidad_a_pedir(stock_actual, stock_minimo):
    """Devuelve la cantidad exacta que se debe pedir de un artículo."""
    if stock_actual < stock_minimo:
        cantidad = stock_minimo - stock_actual
    else:
        cantidad = 0
    return cantidad


def mostrar_informe(matriz):
    """Recorre la matriz y muestra el nombre y la cantidad a pedir."""
    print("INFORME DE REABASTECIMIENTO")
    print("-" * 40)
    for fila in matriz:
        nombre = fila[1]
        stock_actual = fila[2]
        stock_minimo = fila[3]
        cantidad = calcular_cantidad_a_pedir(stock_actual, stock_minimo)
        print(nombre, "-> cantidad a pedir:", cantidad)
    print("-" * 40)


# Programa principal
mostrar_informe(inventario)
