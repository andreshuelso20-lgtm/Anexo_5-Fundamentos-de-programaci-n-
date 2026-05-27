# ============================================
# Solución al Problema 3: Auditoría de Inventario
# ============================================

inventario = [
    [101, "Laptop HP", 15, 20],
    [102, "Mouse USB", 8, 10],
    [103, "Teclado Mecánico", 5, 5],
    [104, "Monitor 24''", 2, 6],
    [105, "Audífonos", 12, 8]
]

# 2. Módulo (función) para determinar la cantidad exacta a pedir
def calcular_cantidad_pedido(stock_actual, stock_minimo):
    """
    Calcula la cantidad a pedir para un artículo.
    Si stock_actual < stock_minimo -> retorna la diferencia.
    Si stock_actual >= stock_minimo -> retorna 0.
    """
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0

# 3 Procesar la lista de pedidos
def generar_lista_pedidos(inventario):
    """
    Itera sobre la matriz de inventario y genera una lista de artículos a pedir.
    """
    print("=== ENVIAR ESTA INFORMACION A IMPORT TECH COL SAS ===\n")
    pedidos = []
    
    for articulo in inventario:
        codigo, nombre, stock_actual, stock_minimo = articulo
        cantidad_pedir = calcular_cantidad_pedido(stock_actual, stock_minimo)
        
        if cantidad_pedir > 0:
            print(f"Artículo: {nombre} | Cantidad a pedir: {cantidad_pedir}")
            pedidos.append([nombre, cantidad_pedir])
        else:
            print(f"Artículo: {nombre} | Stock suficiente (No requiere pedido)")
    
    return pedidos

# 4. Ejecutar el programa
if __name__ == "__main__":
    print("🔧 SISTEMA DE AUDITORÍA DE INVENTARIO 🔧\n")
    lista_final = generar_lista_pedidos(inventario)
    
    print("\n✅ Proceso completado Sr. Andres Huelso.")