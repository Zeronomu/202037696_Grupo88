# reto 2:  Copie exactamente este bloque para auditar
presion = 1.5  # Valor inicial antes de evaluar condiciones

for lectura in range(10):
    if presion >= 6.0:
        print("CRÍTICO: Ruptura inminente. Abortar.")
        break
    if presion < 2.0:
        print("Acción: Inyectando presión a la red")
        presion += 0.5
    elif presion <= 4.5:
        print("Acción: Flujo nominal estabilizado")
        presion += 0.1
    else:
        print("Acción: Purga de emergencia abierta")
        presion -= 0.8