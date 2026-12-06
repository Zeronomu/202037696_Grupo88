# ==============================================================================
# SCRIPT DE CONSULTA DINÁMICA DE REGISTROS MPU6050 (COMPLETO Y CORREGIDO)
# ==============================================================================

# Diccionario anidado corregido (Mapa de memoria del MPU6050)
registro_mpu = {
    "0x3B": {
        "register_name": "ACCEL_XOUT_H",
        "bit_mask": 0xFF,
        "sampling_rate": 1000,
    },
    "0x3D": {
        "register_name": "ACCEL_YOUT_H",
        "bit_mask": 0xE0,
        "sampling_rate": 1000,
    },
    "0x6B": {
        "register_name": "PWR_MGMT_1",
        "bit_mask": 0x40,
        "sampling_rate": 100,
    },
}

MAX_INTENTOS = 5  # Control numérico para evitar bucles infinitos y desbordamientos
intentos = 0

print("=== SISTEMA DE CONSULTA DE REGISTROS MPU6050 ===")
print(f"Límite de consultas continuas configurado: {MAX_INTENTOS}\n")

while intentos < MAX_INTENTOS:
    intentos += 1
    print(f"--- Consulta {intentos} de {MAX_INTENTOS} ---")
    
    # Capturamos la entrada del usuario eliminando espacios en blanco
    entrada = input("Ingrese la dirección (ej: 0x3B) o nombre del registro (ej: ACCEL_XOUT_H): ").strip()

    if not entrada:
        print("⚠ Error: La entrada no puede estar vacía.\n")
        continue

    datos_registro = None
    direccion_encontrada = None

    # Búsqueda flexible (insensible a mayúsculas/minúsculas tanto para claves como para nombres)
    for clave, valores in registro_mpu.items():
        if clave.lower() == entrada.lower() or valores.get("register_name", "").upper() == entrada.upper():
            datos_registro = valores
            direccion_encontrada = clave
            break

    # Impresión ordenada de resultados utilizando .get() de forma segura
    if datos_registro:
        print("\n========================================")
        print("         REGISTRO ENCONTRADO            ")
        print("========================================")
        print(f" Dirección Hex : {direccion_encontrada}")
        print(f" Nombre        : {datos_registro.get('register_name', 'N/A')}")
        print(f" Máscara Bits  : {hex(datos_registro.get('bit_mask', 0x00))}")
        print(f" Freq. Muestreo: {datos_registro.get('sampling_rate', 0)} Hz")
        print("========================================\n")
    else:
        print(f"❌ El registro o dirección '{entrada}' no existe en el mapa del MPU6050.\n")

    # Opción de salida anticipada del ciclo
    if intentos < MAX_INTENTOS:
        opcion = input("¿Desea realizar otra consulta? (s/n): ").strip().lower()
        if opcion != 's':
            print("\nFinalizando ciclo de lectura por solicitud del usuario.")
            break

if intentos >= MAX_INTENTOS:
    print("\n⚠ LÍMITE ALCANZADO: Se ha completado el número máximo de consultas programadas para proteger el buffer.")

print("Programa finalizado con éxito.")