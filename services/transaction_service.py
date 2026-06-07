from repositories import account_repository

def process_transfer(origin_id, destiny_id, amount):
    # Pedimos los datos al "Bibliotecario"
    db = account_repository.load_db()

    # 1. Verificar que ambas cuentas existan en el sistema
    if origin_id not in db or destiny_id not in db:
        return {"success": False, "error": "Cuentas no encontradas", "status": 404}

    origin_account = db[origin_id]
    destiny_account = db[destiny_id]

    # Evitamos que nos pasen letras, símbolos o números negativos
    if not isinstance(amount, (int, float)) or amount <= 0:
        return {"success": False, "error": "Monto inválido. Debe ser un número mayor a cero.", "status": 400}

    # Nos aseguramos de que TANTO el origen COMO el destino estén activos
    if origin_account["estado"] != "ACTIVA":
        return {"success": False, "error": "Cuenta de origen no disponible", "status": 403}
    
    if destiny_account["estado"] != "ACTIVA":
        return {"success": False, "error": "Cuenta de destino bloqueada o inactiva", "status": 403}

    # 2. Verificar fondos suficientes
    if origin_account["saldo"] < amount:
        return {"success": False, "error": "Fondos insuficientes", "status": 400}

    # 3. Ejecutar la matemática de la transferencia
    origin_account["saldo"] -= amount
    destiny_account["saldo"] += amount

    # 4. Registrar en el historial de ambas cuentas
    origin_account["historial"].append({"tipo": "DEBITO", "monto": amount, "target": destiny_id})
    destiny_account["historial"].append({"tipo": "CREDITO", "monto": amount, "target": origin_id})

    # 5. Le pedimos al "Bibliotecario" que guarde los cambios de forma segura
    account_repository.save_db(db)

    # 6. Devolver respuesta exitosa
    return {"success": True, "message": "Transferencia procesada con éxito", "status": 200}