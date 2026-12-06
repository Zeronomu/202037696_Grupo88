# ESCENARIO 3: Control de Bombeo con Parada de Sensor (Simulado)
monitoreo = True
nivel = 10  # Nivel inicial

while monitoreo:
    # 1. Prioridad de seguridad: Parada si el nivel llega a 0% o 100%
    if nivel == 0 or nivel >= 100:
        print(f"ERROR: Falla de lectura del sensor (Nivel crítico: {nivel}%)")
        monitoreo = False  # Rompe el bucle
    
    # 2. Nivel bajo: Activa la bomba
    elif nivel < 15:
        print(f"Control: Bomba encendida - Nivel bajo ({nivel}%)")
        nivel += 5
    
    # 3. Operación normal
    elif 15 <= nivel <= 85:
        print(f"Control: Operación hidráulica normal ({nivel}%)")
        nivel += 20  # Incremento rápido para pruebas
    
    # 4. Tanque lleno: Apaga bomba
    else:
        print(f"Control: Bomba apagada - Tanque lleno ({nivel}%)")
        nivel += 5  # Forzamos subida a 100% para probar el sensor