import json

INVENTARIOS = 'inventario.json'


def guardar_prducto(inventario):
    """Guarda la lista de producto en el archivo JSON."""
    try:
        with open(INVENTARIOS, 'w', encoding='utf-8') as f:
            json.dump(inventario, f, indent=4)
        print("--- Cambios guardados exitosamente ---")
    except Exception as e:
        print(f"Error al guardar: {e}")