import cargar
import json

def actualizar_stock(invetario):
    print("\n--- Actualizar stock ---")
    nombre_buscado = input("Nombre del producto: ").lower()
    
    encontrado = False
    for inv in invetario:
        if inv['nombre'].lower() == nombre_buscado:
            print(f"Stock actual de {inv['nombre']}: {inv['cantidad']}")
            try:
                nuevo_stock = float(input("Nuevo Stock: "))
                if nuevo_stock >= 0:
                    inv['cantidad'] = nuevo_stock
                    print("Stock actualizado")
                else:
                    print("La cantidad debe ser mayor o igual a 0.")
            except ValueError:
                print("Error: Ingrese un número válido.")
            encontrado = True
            break
            
    if not encontrado:
        print("Producto no encontrado.")

