import json
import os
import threading

# Definimos la ruta relativa al archivo JSON
DATA_FILE = os.path.join(os.path.dirname(__file__), '..', 'data', 'accounts.json')

# Creamos un candado para evitar la condición de carrera
db_lock = threading.Lock()

def load_db():
    """Lee el archivo JSON y lo convierte en un diccionario de Python."""
    if not os.path.exists(DATA_FILE):
        return {}
    with open(DATA_FILE, "r") as f:
        return json.load(f)

def save_db(db):
    """Guarda el diccionario de Python en el archivo JSON."""
    # El 'with db_lock' hace que si llegan 2 peticiones al mismo tiempo, 
    
    with db_lock:
        with open(DATA_FILE, "w") as f:
            json.dump(db, f, indent=4)

def get_account(account_id):
    """Busca una cuenta específica por su ID."""
    db = load_db()
    return db.get(account_id)