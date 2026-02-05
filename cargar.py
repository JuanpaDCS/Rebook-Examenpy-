import json

INVENTARIOS = 'inventario.json'

def cargar_inventario():
    try:
        # Intenta abrir el archivo en modo lectura
        with open(INVENTARIOS, 'r', encoding='utf-8') as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        # Si no existe o está vacío, retorna una lista vacía 
        return []

