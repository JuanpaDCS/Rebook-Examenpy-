import cargar

def mostrar_inventario(inventario):
    print("\n--- Inventario ---")
    if not inventario:
        print("El inventario esta vacio.") # [cite: 16]
    else:
        for inventarios in inventario:
            print(f"Nombre: {inventarios['nombre']} | Precio: {inventarios['precio']} | Stock: {inventarios['cantidad']}")