# ============================================================================
# PROBLEMA 3: HERRAMIENTA DE AUDITORÍA DE INVENTARIO
# ============================================================================
# Requiere: Matriz de artículos, módulo para calcular cantidad a pedir,
# lógica de negocio y generación de lista de pedidos

# MATRIZ DE ARTÍCULOS: [Código, Nombre, Stock Actual, Stock Mínimo]
matriz_inventario = [
    ["A01", "Alisado orgánico", 2, 5],
    ["A02", "Alisado coco", 3, 5],
    ["A03", "Alisado enzimoterapia", 5, 5],
    ["A04", "Alisado ámbar", 4, 5],
    ["A05", "Alisado origen botánico", 1, 5]
]

# ============================================================================
# MÓDULO: Función para calcular cantidad a pedir
# ============================================================================
def calcular_cantidad_pedir(stock_actual, stock_minimo):
    """
    Determina la cantidad exacta a pedir para un artículo.
    
    Lógica de Negocio:
    - Si Stock Actual < Stock Mínimo: cantidad_pedir = Stock Mínimo - Stock Actual
    - Si Stock Actual >= Stock Mínimo: cantidad_pedir = 0
    
    Args:
        stock_actual (int): Stock disponible actualmente
        stock_minimo (int): Stock mínimo requerido
    
    Returns:
        int: Cantidad exacta a pedir
    """
    if stock_actual < stock_minimo:
        cantidad = stock_minimo - stock_actual
    else:
        cantidad = 0
    
    return cantidad


# ============================================================================
# MÓDULO: Función para auditar inventario y generar lista de pedidos
# ============================================================================
def auditar_inventario(matriz):
    """
    Audita el inventario y genera una lista de pedidos.
    
    Args:
        matriz (list): Matriz con datos de artículos
    
    Returns:
        list: Lista de pedidos [Código, Nombre, Cantidad a Pedir]
    """
    lista_pedidos = []
    
    for articulo in matriz:
        codigo, nombre, stock_actual, stock_minimo = articulo
        cantidad_pedir = calcular_cantidad_pedir(stock_actual, stock_minimo)
        
        # guardamos el articulo con su cantidad correspondiente (ya sea > 0 o 0)
        
        lista_pedidos.append([codigo, nombre, cantidad_pedir])
    
    return lista_pedidos


# ============================================================================
# PROGRAMA PRINCIPAL
# ============================================================================
if __name__ == "__main__":
    print("\n" + "="*75)
    print("AUDITORÍA DE INVENTARIO - SISTEMA DE GENERACIÓN DE PEDIDOS".center(75))
    print("="*75)
    
    # Mostrar inventario actual
    print("\n📊 ESTADO ACTUAL DEL INVENTARIO:")
    print("-"*75)
    print(f"{'Código':<8} {'Producto':<30} {'Stock Actual':<15} {'Stock Mínimo':<15}")
    print("-"*75)
    
    for articulo in matriz_inventario:
        codigo, nombre, stock_actual, stock_minimo = articulo
        print(f"{codigo:<8} {nombre:<30} {stock_actual:<15} {stock_minimo:<15}")
    
    print("-"*75)
    
    # Auditar inventario y obtener lista de pedidos
    lista_pedidos = auditar_inventario(matriz_inventario)
    
    # Mostrar lista de pedidos
    print("\n📦 LISTA DE PEDIDOS - ARTÍCULOS A REABASTECER:")
    print("-"*75)
    
    if lista_pedidos:
        print(f"{'Código':<8} {'Producto':<40} {'Cantidad a Pedir':<15}")
        print("-"*75)
        
        total_unidades = 0
        for pedido in lista_pedidos:
            codigo, nombre, cantidad = pedido
            print(f"{codigo:<8} {nombre:<40} {cantidad:<15} unidades")
            total_unidades += cantidad
        
        print("-"*75)
        print(f"{'TOTAL DE UNIDADES A PEDIR:':<48} {total_unidades:<15}")
        print("="*75 + "\n")
    else:
        print("✓ El inventario está completo. No hay artículos para reabastecer.")
        print("="*75 + "\n")
    
    # Resumen de artículos sin necesidad de reabastecimiento
    print("✓ ARTÍCULOS CON STOCK SUFICIENTE:")
    print("-"*75)
    articulos_suficientes = [art for art in matriz_inventario 
                             if art[2] >= art[3]]
    
    if articulos_suficientes:
        for articulo in articulos_suficientes:
            codigo, nombre, stock_actual, stock_minimo = articulo
            print(f"{codigo:<8} {nombre:<40} Stock: {stock_actual}/{stock_minimo}")
    
    print("="*75 + "\n")
