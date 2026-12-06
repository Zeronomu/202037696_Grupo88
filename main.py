"""Sistema modular integrado de monitoreo, consulta y optimización."""

import sys
import time

REGISTRO_MPU = {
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

POWER_SDM = {
    "0x00": {
        "phase": "L1",
        "data_format": "Float32",
        "alarm_threshold": 250,
    },
    "0x06": {
        "phase": "L1",
        "data_format": "Float32",
        "alarm_threshold": 100,
    },
    "0x46": {
        "phase": "System",
        "data_format": "Float32",
        "alarm_threshold": 52.0,
    },
}

HISTORIAL_FRECUENCIAS = [60.1, 59.9, 60.0, 59.6, 60.4] * 800
MUESTRAS_ANGULOS_DEG = (45.5, 90.2, 12.3, 179.9)


def simular_presion_red(presion_inicial=1.5, ciclos=10):
    """Simula el control de presión en red a lo largo de varios ciclos."""
    presion = presion_inicial
    for lectura in range(ciclos):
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
        print(f"Ciclo {lectura + 1:02d} | Presión actual: {presion:.2f}")


def simular_bombeo_nivel(nivel_inicial=10):
    """Simula el control de bombeo con parada por nivel crítico."""
    monitoreo = True
    nivel = nivel_inicial
    while monitoreo:
        if nivel == 0 or nivel >= 100:
            print(f"ERROR: Falla de sensor (Nivel crítico: {nivel}%)")
            monitoreo = False
        elif nivel < 15:
            print(f"Control: Bomba encendida - Nivel bajo ({nivel}%)")
            nivel += 5
        elif nivel <= 85:
            print(f"Control: Operación hidráulica normal ({nivel}%)")
            nivel += 20
        else:
            print(f"Control: Bomba apagada - Tanque lleno ({nivel}%)")
            nivel += 5


def consultar_mpu6050(max_intentos=5):
    """Consulta registros MPU6050 por dirección hex o nombre de registro."""
    intentos = 0
    print("\n=== CONSULTA DE REGISTROS MPU6050 ===")
    while intentos < max_intentos:
        intentos += 1
        print(f"--- Consulta {intentos} de {max_intentos} ---")
        entrada = input(
            "Dirección (ej. 0x3B) o nombre (ej. ACCEL_XOUT_H): "
        ).strip()
        if not entrada:
            print("Error: La entrada no puede estar vacía.\n")
            continue

        datos = None
        direccion = None
        for clave, valores in REGISTRO_MPU.items():
            nombre = valores.get("register_name", "").upper()
            if clave.lower() == entrada.lower() or nombre == entrada.upper():
                datos = valores
                direccion = clave
                break

        if datos:
            mascara = hex(datos.get("bit_mask", 0x00))
            muestreo = datos.get("sampling_rate", 0)
            print(f"Dirección Hex : {direccion}")
            print(f"Nombre        : {datos.get('register_name', 'N/A')}")
            print(f"Máscara Bits  : {mascara}")
            print(f"Freq. Muestreo: {muestreo} Hz\n")
        else:
            print(f"Registro '{entrada}' no encontrado en MPU6050.\n")

        if intentos < max_intentos:
            seguir = input("¿Otra consulta MPU6050? (s/n): ").strip().lower()
            if seguir != "s":
                break


def consultar_sdm630(max_intentos=3):
    """Consulta registros hexadecimales del analizador Eastron SDM630."""
    intentos = 0
    print("\n=== CONSULTA SEGURA: SENSOR SDM630 ===")
    while intentos < max_intentos:
        reg_input = input("Dirección hex (ej. 0x00): ").strip()
        resultado = POWER_SDM.get(reg_input)
        if resultado:
            print(f"Registro encontrado en {reg_input}:")
            print(f"  - Fase / Origen   : {resultado.get('phase')}")
            print(f"  - Formato         : {resultado.get('data_format')}")
            print(f"  - Umbral de Alarma: {resultado.get('alarm_threshold')}\n")
            return
        intentos += 1
        print(
            f"Dirección '{reg_input}' no registrada. "
            f"Intento {intentos} de {max_intentos}."
        )
    print("Límite de intentos alcanzado.")


def _validar_frecuencia_recursiva(frecuencias_nodo, indice):
    """Versión recursiva original para comparar rendimiento."""
    if indice >= len(frecuencias_nodo):
        return True
    if frecuencias_nodo[indice] < 59.5 or frecuencias_nodo[indice] > 60.5:
        print("DESFASE DETECTADO EN EL INVERSOR SOLAR")
    return _validar_frecuencia_recursiva(frecuencias_nodo, indice + 1)


def validar_frecuencia_iterativa(frecuencias_nodo):
    """Versión iterativa optimizada para validar frecuencia de red."""
    for frecuencia_actual in frecuencias_nodo:
        if frecuencia_actual < 59.5 or frecuencia_actual > 60.5:
            print("DESFASE DETECTADO EN EL INVERSOR SOLAR")
    return True


def _medir_promedio_ms(funcion, *args, repeticiones=3):
    """Mide el tiempo promedio de ejecución en milisegundos."""
    tiempos = []
    for _ in range(repeticiones):
        inicio = time.perf_counter()
        resultado = funcion(*args)
        fin = time.perf_counter()
        tiempos.append((fin - inicio) * 1000)
    return sum(tiempos) / len(tiempos), resultado


def ejecutar_optimizacion_frecuencia():
    """Compara la validación recursiva frente a la iterativa en 4.000 datos."""
    limite_previo = sys.getrecursionlimit()
    if limite_previo < 10000:
        sys.setrecursionlimit(10000)

    t_orig, res_orig = _medir_promedio_ms(
        _validar_frecuencia_recursiva, HISTORIAL_FRECUENCIAS, 0
    )
    t_opt, res_opt = _medir_promedio_ms(
        validar_frecuencia_iterativa, HISTORIAL_FRECUENCIAS
    )

    if limite_previo < 10000:
        sys.setrecursionlimit(limite_previo)

    mejora = ((t_orig - t_opt) / t_orig) * 100 if t_orig > 0 else 0.0
    factor = (t_orig / t_opt) if t_opt > 0 else 0.0
    print(f"\nTiempo original  : {t_orig:.6f} ms (resultado={res_orig})")
    print(f"Tiempo optimizado: {t_opt:.6f} ms (resultado={res_opt})")
    print(f"Mejora temporal  : {mejora:.2f} % | Aceleración: {factor:.2f}x")


def procesar_coordenadas_servo(lecturas_grados, angulo_min=0, angulo_max=180):
    """Convierte ángulos a enteros y separa lecturas fuera del rango."""
    angulos_enteros = []
    alertas_rango = []
    for angulo in lecturas_grados:
        angulo_int = int(angulo)
        if angulo_min <= angulo_int <= angulo_max:
            angulos_enteros.append(angulo_int)
        else:
            alertas_rango.append(angulo_int)
    return angulos_enteros, alertas_rango


def ejecutar_optimizacion_servo(factor_muestreo=4000):
    """Mide el procesamiento de ángulos de servo y prueba valores atípicos."""
    flujo = list(MUESTRAS_ANGULOS_DEG) * factor_muestreo
    inicio = time.perf_counter()
    validos, alertas = procesar_coordenadas_servo(flujo)
    fin = time.perf_counter()
    tiempo_ms = (fin - inicio) * 1000
    print(f"\nTiempo procesamiento: {tiempo_ms:.4f} ms")
    print(f"Válidos: {len(validos)} | Alertas: {len(alertas)}")

    prueba = [45.5, -5.0, 90.2, 195.4, 179.9]
    v_prueba, a_prueba = procesar_coordenadas_servo(prueba)
    print(f"Prueba atípica -> Válidos: {v_prueba} | Alertas: {a_prueba}")


def main():
    """Ejecuta el menú principal del sistema unificado."""
    while True:
        print("\n=== SISTEMA INTEGRADO - TAREA 5 (GRUPO 88) ===")
        print("1. Control de presión en red")
        print("2. Control de bombeo por nivel")
        print("3. Consultar registros MPU6050")
        print("4. Consultar registros SDM630")
        print("5. Optimización frecuencia (recursivo vs iterativo)")
        print("6. Procesamiento de coordenadas de servo")
        print("0. Salir")
        opcion = input("Seleccione una opción: ").strip()

        if opcion == "1":
            simular_presion_red()
        elif opcion == "2":
            simular_bombeo_nivel()
        elif opcion == "3":
            consultar_mpu6050()
        elif opcion == "4":
            consultar_sdm630()
        elif opcion == "5":
            ejecutar_optimizacion_frecuencia()
        elif opcion == "6":
            ejecutar_optimizacion_servo()
        elif opcion == "0":
            print("Sistema finalizado.")
            break
        else:
            print("Opción inválida. Intente de nuevo.")


if __name__ == "__main__":
    main()
