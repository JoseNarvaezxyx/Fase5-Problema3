# Nombre: Jose Miguel Narvaez Valencia
# Grupo: 220 
# Curso: Fundamentos de Programacion
# Problema: 3 


# Matríz del inventario 

inventario = [
    ["A01", "Teclado", 5, 10],
    ["A02", "Mouse", 4, 10],
    ["A03", "Monitor", 6, 10],
    ["A04", "Impresora", 2, 10],
    ["A05", "Audifonos", 7, 10]
]

# Función para calcular la cantidad actual 

def calcular_pedido(stock_actual, stock_minmo):
    if stock_actual < stock_minmo:
        cantidad = stock_minmo - stock_actual

    else:
        cantidad = 0

    return cantidad 

# Reporte de reabastecimiento

print("REPORTE DE REABASTECIMIENTO")
print("-" * 35)

# Recorrer la matríz del invetario 

for articulo in inventario: 
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]

    cantidad_pedir = calcular_pedido(stock_actual, stock_minimo) 
    print(f"{nombre} necesita pedir: {cantidad_pedir} unidades")
