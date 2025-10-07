'''(Calificación) Para alcanzar la nota de Aprobación Directa el programa debe estar completo, funcionando 
correctamente y no debe dar error en ningún momento. 
Los principales temas a evaluar son: Arrays Bidimensionales (matrices) - Listas Paralelas - Ordenamientos 
Objetivos de Aprobación Directa (Calificación de 6 a 10 puntos): 
Título: Gestión de Sucursales en Python 
Descripción: Crea un programa en Python que maneje dos estructuras paralelas: 
 Una lista de nombres de productos. 
 Una matriz de precios donde cada fila representa un producto y cada columna representa el precio 
en diferentes tiendas (Tienda1, Tienda2 y Tienda3). 
El programa debe mostrar un Menú con las siguientes Opciones: 
1. Solicitar al usuario una Tienda y Listar los productos con los nombres y precios correspondientes. 
1. Mostrar el producto con el precio más alto y el más bajo de todas las tiendas. 
2. Mostrar los productos ordenados por su precio promedio de menor a mayor. 
El programa debe funcionar de manera paralela, es decir, la lista de nombres de productos y la matriz de 
precios deben mantenerse sincronizadas en todo momento. 
Nota: Pueden utilizarse funciones propias. 
Todo ingreso de dato debe ser validado. 
Todo debe estar claramente comentado/documentado. 
Debe respetar las reglas de estilo. '''
from funciones import *
#Lista de productos
productos = ["Fideos", "Aceite", "Azúcar", "Arroz"] # Lista Paralela con los nombres de productos disponibles

precios = [ # Matriz Bidimensional con los precios en las 3 tiendas
    [120, 115, 130], # Fideos
    [80, 85, 78],    # Aceite
    [110, 110, 105], # Azúcar
    [95, 100, 98]    # Arroz
]

# Bucle principal del programa
while True: # Bucle infinito que se repite hasta que el usuario elija '0'       
    opcion = mostrar_menu()
    
    if opcion == '1':
        # Llamamos a la primera función
        print("--- Ha elegido: Listar productos por tienda ---")
        listar_productos_por_tienda(productos, precios)
        
    elif opcion == '2':
        # Llamamos a la segunda función
        print("--- Ha elegido: Producto con precio más alto y más bajo ---")
        encontrar_extremos_precios(productos, precios)
        
    elif opcion == '3':
        # Llamamos a la tercera función
        print("--- Ha elegido: Productos ordenados por precio promedio ---")
        ordenar_productos_por_precio_promedio(productos, precios)
        
    elif opcion == '0':
        # Salida del programa
        print("¡Gracias por usar el programa!")
        break # El comando 'break' rompe el bucle 'while' y finaliza el programa
        
    else:
        # Manejo de error si la opción no es válida
        print("Opción inválida. Por favor, ingrese un número del 0 al 3.")