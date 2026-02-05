
def agregar_producto(inventario):
    print("\n--- Agregar Nuevo prduct ---")
    nombre = input("Nombre: ")

    # Validación de números (try-except) 
    try:
        precio = float(input("precio: "))
        cantidad = int(input("Cantidad: "))
        
        # Validación de negocio: no negativos 
        if precio < 0 or cantidad < 0:
            print("Error: El año y la cantidad no pueden ser negativos.")
            return

        nuevo_inventerio = {
            "nombre": nombre,
            "precio": precio,
            "cantidad": cantidad
        }
        inventario.append(nuevo_inventerio)
        print("Producto agregado.")
    except ValueError:
        print("Error: Debes ingresar números válidos para precio y cantidad.")

def mostrar_inventario(inventario):
    print("\n--- Inventario ---")
    if not inventario:
        print("El inventario esta vacio.") 
    else:
        for inventarios in inventario:
            print(f"Nombre: {inventarios['nombre']} | Precio: {inventarios['precio']} | Stock: {inventarios['cantidad']}")