from cargar import cargar_inventario
from Agregar import agregar_producto
from mostar import mostrar_inventario
from guardar import guardar_prducto
from actualizar import actualizar_stock

def main():
    inventario = cargar_inventario() 
    
    while True: # Ciclo del menú 
        print("\n=== BIENVENIDO A LA TechStore ===")
        print("1. Agregar prducto")
        print("2. Actulizar Stock")
        print("3. Mostrar inventario")
        print("4. Guardar y Salir")
        
        opcion = input("Seleccione una opción: ")

        if opcion == '1':
            agregar_producto(inventario)
        elif opcion == '2':
            actualizar_stock(inventario)
        elif opcion == '3':
            mostrar_inventario(inventario)
        elif opcion == '4':
            guardar_prducto(inventario)
            break
        else: 
            print("Opción no válida.")

