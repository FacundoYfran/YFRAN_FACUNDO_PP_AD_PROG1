# --- Función para mostrar y obtener la elección del menú ---
def mostrar_menu() -> str:
    """Muestra el menú de opciones y solicita la elección del usuario.
       es una función que no recibe parámetros.
    Returns:
        La opción elegida por el usuario (como string).
    """
    print(" Sistema de Gestión de Sucursales ")
    print("==============================================")
    print("1. Listar productos por tienda")
    print("2. Producto con precio más alto y más bajo")
    print("3. Productos ordenados por precio promedio (Menor a Mayor)")
    print("0. Salir del programa")
    print("----------------------------------------------")
    
    while True:
        opcion = input("Ingrese el número de la opción deseada: ")
        if opcion in ['0', '1', '2', '3']:
            return opcion
        else:
            print("Opción inválida. Por favor, ingrese un número del 0 al 3.")
# --- Función para listar productos por tienda ---
def listar_productos_por_tienda(productos:list, precios:list):
    """
       Solicita al usuario una tienda y lista los productos con sus nombres y precios correspondientes.
    Returns:
        No tiene , la función imprime la información directamente en la consola.
    """       
    num_tiendas = len(precios[0])

    while True:
        # 1. Obtener la entrada del usuario
        tienda_numero = int(input(f"Ingrese la tienda (1 a {num_tiendas}): "))
        tienda_indice = tienda_numero - 1  # Convertir a índice base 0
        # Validar que el índice esté dentro del rango válido
        if 0 <= tienda_indice < num_tiendas:
            break
        else:
        # Si es inválido, mostramos un error y el bucle continúa
            print(f"Número de tienda fuera de rango. Ingrese un valor entre 1 y {num_tiendas}.")
            
    # 2. Mostrar los productos y precios correspondientes a la tienda seleccionada
    print(f"\nProductos y precios en Tienda {tienda_numero}:")
    
    # Recorrer las listas paralelas con un for
    for i in range(len(productos)):
        nombre_producto = productos[i]
        # Usamos el índice de la tienda válido (tienda_indice) como selector de columna
        precio_producto = precios[i][tienda_indice]
        print(f"{nombre_producto}: ${precio_producto}")

    print("------------------------------------------")
# --- Función para encontrar el producto con precio más alto y más bajo ---
def encontrar_extremos_precios(productos:list, precios:list):
    """
       Encuentra y muestra el producto con el precio más alto y el más bajo de todas las tiendas.
    Returns:
        No tiene , la función imprime los resultados directamente en la consola.
    """
# 1. Inicialización de precios mas alto y mas bajo (usando el primer valor)
    # Variables para el Precio MÍNIMO
    min_precio = precios[0][0]
    min_producto_nombre = productos[0]
    min_tienda_numero = 1
    
    # Variables para el Precio MÁXIMO
    max_precio = precios[0][0]
    max_producto_nombre = productos[0]
    max_tienda_numero = 1

# 2. Recorrido de la matriz (Usando FOR con índices)
    num_productos = len(productos)
    num_tiendas = len(precios[0]) 
    
    # Bucle FOR para recorrer las filas (productos)
    for i in range(num_productos):
        nombre_producto_actual = productos[i] # Nombre del producto en la fila 'i'
        
        # Bucle FOR dentro del otro FOR para recorrer las columnas (precios/tiendas)
        for j in range(num_tiendas):
            precio_actual = precios[i][j]
            tienda_actual_numero = j + 1 # Número de tienda (columna + 1)
            
            # --- Buscar el precio más bajo (MÍNIMO) ---
            if precio_actual < min_precio:
                min_precio = precio_actual
                # Almacenamos la información asociada en variables separadas
                min_producto_nombre = nombre_producto_actual
                min_tienda_numero = tienda_actual_numero
            
            # --- Buscar el precio más alto (MÁXIMO) ---
            if precio_actual > max_precio:
                max_precio = precio_actual
                # Almacenamos la información asociada en variables separadas
                max_producto_nombre = nombre_producto_actual
                max_tienda_numero = tienda_actual_numero  
# 3. Mostrar resultados
    print(f"Producto con precio más bajo: {min_producto_nombre} - ${min_precio} (Tienda {min_tienda_numero})")
    print(f"Producto con precio más alto: {max_producto_nombre} - ${max_precio} (Tienda {max_tienda_numero})")
    print("------------------------------------------")
# --- Función para ordenar productos por precio promedio (de menor a mayor) ---
def ordenar_productos_por_precio_promedio(productos:list, precios:list):
    """
        Muestra los productos ordenados por su precio promedio de menor a mayor.
        Utiliza el algoritmo de ordenamiento Bubble Sort para ordenar listas paralelas.   
    Returns:
        No tiene , la función imprime la lista ordenada en la consola.
    """
    # 1. Preparar listas paralelas para nombres y promedios
    nombres_con_promedio = [] # Lista paralela para nombres
    promedios = []            # Lista paralela para los promedios calculados
    
    num_productos = len(productos)
    num_tiendas = len(precios[0])

    # 2. Calcular el promedio para cada producto (recorrido de filas)
    for i in range(num_productos):
        # A. Obtener datos del producto actual
        nombre_producto = productos[i]
        lista_precios = precios[i]
        suma_precios = 0
        
        # B. Sumar todos los precios de la fila (recorrido de columnas)
        for j in range(num_tiendas):
            suma_precios = suma_precios + lista_precios[j]
        
        # C. Calcular y almacenar el promedio
        promedio = suma_precios / num_tiendas
        
        nombres_con_promedio.append(nombre_producto)
        promedios.append(promedio)

    # 3. Ordenar las dos listas paralelas usando Bubble Sort (de menor a mayor promedio)
    
    # Recorrer la lista de promedios (N-1 veces)
    for i in range(num_productos - 1):
        # Recorrer la lista para realizar las comparaciones y swaps
        for j in range(num_productos - 1 - i):
            
            # Comparar el promedio actual con el siguiente
            if promedios[j] > promedios[j+1]:
                
                # --- SWAP DE PROMEDIOS ---
                temp_promedio = promedios[j]
                promedios[j] = promedios[j+1]
                promedios[j+1] = temp_promedio
                
                # --- SWAP DE NOMBRES (para mantener paralelismo) ---
                temp_nombre = nombres_con_promedio[j]
                nombres_con_promedio[j] = nombres_con_promedio[j+1]
                nombres_con_promedio[j+1] = temp_nombre

    # 4. Mostrar Resultados
    print("\n--- Productos Ordenados por Precio Promedio (Menor a Mayor) ---")
    
    for i in range(num_productos):
        nombre_producto = nombres_con_promedio[i]
        promedio_producto = promedios[i]
        print(f"{nombre_producto}: Precio Promedio = ${promedio_producto}")
        
    print("---------------------------------------------------------------")