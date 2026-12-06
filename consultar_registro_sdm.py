def consultar_registro_sdm():
    # Diccionario corregido del Analizador Eastron SDM630
    power_sdm = {
        "0x00": {"phase": "L1", "data_format": "Float32", "alarm_threshold": 250},
        "0x06": {"phase": "L1", "data_format": "Float32", "alarm_threshold": 100},
        "0x46": {"phase": "System", "data_format": "Float32", "alarm_threshold": 52.0}
    }
    
    intentos_maximos = 3
    intentos = 0
    
    print("--- SISTEMA DE CONSULTA SEGURA: SENSOR SDM630 ---")
    
    while intentos < intentos_maximos:
        reg_input = input("Ingrese la dirección hexadecimal del registro (ej. 0x00): ").strip()
        
        # Búsqueda segura usando .get()
        resultado = power_sdm.get(reg_input)
        
        if resultado:
            print(f"\n[ÉXITO] Registro encontrado en {reg_input}:")
            print(f"  - Fase / Origen: {resultado.get('phase')}")
            print(f"  - Formato de Datos: {resultado.get('data_format')}")
            print(f"  - Umbral de Alarma: {resultado.get('alarm_threshold')}\n")
            break
        else:
            intentos += 1
            print(f"[AVISO] Dirección '{reg_input}' no registrada. Intento {intentos} de {intentos_maximos}.")
            
    if intentos == intentos_maximos:
        print("\n[BLOQUEO DE SEGURIDAD] Límite de intentos alcanzado para proteger la terminal.")

if __name__ == "__main__":
    consultar_registro_sdm()