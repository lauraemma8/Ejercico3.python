# Problema 3: Auditoría de inventario
# Estudiante: Laura Emma Catalina Martinez 
# Curso: Fundamentos de Programación
# Fase 5 - Evaluación Final POA

# Módulo (función) para determinar cantidad exacta a pedir
def calcular_pedido(stock_actual, stock_minimo):
    """
    Calcula la cantidad a pedir para un artículo.
    Si stock_actual < stock_minimo -> pedir = stock_minimo - stock_actual
    Si stock_actual >= stock_minimo -> pedir = 0
    """
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0

# Matriz con al menos 5 artículos: [Código, Nombre, Stock Actual, Stock Mínimo]
inventario = [
    ["A001", "Laptop", 5, 10],
    ["A002", "Mouse", 25, 15],
    ["A003", "Teclado", 8, 10],
    ["A004", "Monitor", 2, 5],
    ["A005", "USB 32GB", 0, 8]
]

# Generar informe de pedidos
print("LISTA DE PEDIDOS (REABASTECIMIENTO)\n")
print(f"{'Artículo':<15} {'Cantidad a pedir':<20}")
print("-" * 40)

for articulo in inventario:
    codigo = articulo[0]
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]
    
    cantidad_pedir = calcular_pedido(stock_actual, stock_minimo)
    
    if cantidad_pedir > 0:
        print(f"{nombre:<15} {cantidad_pedir:<20}")
    else:
        print(f"{nombre:<15} {'0 (suficiente)':<20}")

print("\nNota: Solo se reabastecen los artículos con stock actual por debajo del mínimo.")