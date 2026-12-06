# Sistema Modular de Monitoreo, Consulta y Optimización Industrial

**Curso:** Lenguajes Interpretados (202037696) | **Grupo:** 88  
**Institución:** Universidad Nacional Abierta y a Distancia (UNAD)

## Descripción del proyecto

Este repositorio integra en una arquitectura modular en Python las soluciones desarrolladas a lo largo del periodo académico bajo el enfoque de Aprendizaje Basado en Retos (ABR) y las convenciones de estilo **PEP 8**:

* **Control de procesos (Tarea 2):** Simulación de control de presión en red y control de bombeo hidráulico con parada de seguridad por nivel crítico.
* **Consulta de registros (Tarea 3):** Diccionarios anidados y búsqueda segura mediante `.get()` para mapas de memoria del sensor inercial **MPU6050** y del analizador eléctrico **Eastron SDM630**.
* **Optimización y rendimiento (Tarea 4):** Refactorización de validación de frecuencia de red (59.5 Hz – 60.5 Hz) de recursiva a iterativa sobre 4.000 lecturas, y procesamiento optimizado de coordenadas angulares de servomotor (0° – 180°).

## Estructura del repositorio

* `main.py`: Punto de entrada unificado con menú interactivo de consola.
* `modulos/`: Módulos independientes de control, consulta de registros y validación.
* `optimizacion/`: Cuadernos y scripts de medición temporal con `time.perf_counter()`.

## Ejecución

Requiere Python 3.10 o superior sin dependencias externas:

```bash
python main.py
