# Integración, Normalización PEP 8 y Optimización Algorítmica de un Sistema Modular de Monitoreo Industrial en Python

**Curso:** Lenguajes Interpretados (202037696) | **Grupo:** 88  
**Institución:** Universidad Nacional Abierta y a Distancia (UNAD)

## Resumen

Este artículo presenta la integración, auditoría de estilo y optimización algorítmica de un sistema modular en Python orientado a la supervisión y control de variables industriales. Se unificaron rutinas de control de presión y nivel de bombeo, consulta segura de registros de sensores MPU6050 y analizadores eléctricos SDM630, y validación de frecuencia en inversores solares y coordenadas de servomotor dentro de un repositorio centralizado en GitHub. Mediante la aplicación estricta de las convenciones PEP 8 y la sustitución de un algoritmo recursivo profundo por un recorrido iterativo sobre 4.000 lecturas, se redujo el uso de la pila de ejecución y el tiempo de procesamiento sin alterar las reglas operativas. Asimismo, se incorporaron criterios de accesibilidad basados en el Diseño Universal para el Aprendizaje (DUA) para facilitar la interacción de distintos perfiles de operarios.

**Palabras clave:** Python, PEP 8, GitHub, optimización algorítmica, automatización industrial.

## Introducción

En sistemas de automatización y supervisión industrial, el software interpretado permite procesar lecturas de campo, consultar mapas de registros y ejecutar lógicas de protección antes de actuar sobre equipos físicos. Sin embargo, cuando los módulos se desarrollan de manera aislada a lo largo de distintas fases de un proyecto, suelen surgir inconsistencias en la nomenclatura, duplicidad de estructuras y cuellos de botella computacionales al escalar el volumen de datos.

El reto abordado en este proyecto consistió en consolidar los componentes construidos previamente —control secuencial de presión en red y nivel en estaciones de bombeo, diccionarios de consulta para registros hexadecimales de los dispositivos MPU6050 y Eastron SDM630, validación de frecuencia de red eléctrica en el intervalo de 59.5 Hz a 60.5 Hz y filtrado de ángulos de servomotor entre 0° y 180°— dentro de una arquitectura unificada, trazable y auditable. Unificar estas funcionalidades en un sistema coherente permite evaluar su comportamiento conjunto y contrastar su eficiencia computacional frente a estándares profesionales.

## Metodología

El desarrollo se estructuró bajo la metodología de Aprendizaje Basado en Retos (ABR), partiendo de los scripts y cuadernos elaborados en las tareas previas para identificar restricciones físicas, umbrales de alarma y puntos críticos de consumo de CPU. La integración se gestionó mediante un repositorio público en GitHub (`202037696_Grupo88`), registrando el historial de versiones mediante *commits* y organizando el flujo principal en un menú modular de consola.

Durante la auditoría de calidad se aplicaron las directrices internacionales de PEP 8: indentación uniforme de cuatro espacios, identificadores en formato `snake_case`, límites de longitud de 79 caracteres por línea y coherencia ortográfica en comentarios y mensajes. Para la evaluación de rendimiento se utilizó el entorno Google Colab y la función de alta resolución `time.perf_counter()`, comparando implementaciones funcionalmente equivalentes sobre lotes de 4.000 lecturas de frecuencia y secuencias muestreadas de coordenadas angulares.

## Resultados y Discusión

En la validación de frecuencia de red sobre un historial de 4.000 muestras (patrón repetido de 60.1, 59.9, 60.0, 59.6 y 60.4 Hz), la implementación recursiva original requería ampliar el límite de recursión del intérprete a 10.000 llamadas y consumía memoria lineal en la pila de ejecución, registrando un tiempo promedio de `[X,XXXXXX]` ms. Tras refactorizar la rutina a un ciclo iterativo directo, el tiempo promedio descendió a `[X,XXXXXX]` ms, lo que representa una reducción temporal del `[XX,XX]` % y una aceleración de `[X,XX]` veces, manteniendo complejidad temporal $O(N)$ pero reduciendo el espacio auxiliar de $O(N)$ a $O(1)$. Ambos algoritmos devolvieron `True` al completar el recorrido y emitieron las alertas correspondientes ante lecturas fuera del rango seguro, como 61.2 Hz y 58.9 Hz.

De manera complementaria, en el procesamiento de 16.000 lecturas de coordenadas de servomotor, reemplazar conversiones redundantes por cadenas de texto (`str` y `split`) por conversión entera directa y validación de rango (0° a 180°) simplificó la ejecución y permitió aislar lecturas atípicas como `-5.0°` y `195.4°` en `[X,XXXX]` ms. Cabe precisar que estas métricas reflejan el desempeño en el entorno de prueba Google Colab y no constituyen una certificación de tiempo real sobre hardware industrial físico.

## Conclusiones

La unificación de los módulos de control, consulta de registros y validación de señales en un repositorio versionado en GitHub mejora significativamente la trazabilidad, la legibilidad y el mantenimiento del software frente a scripts aislados. La normalización bajo PEP 8 estandariza la estructura del código y facilita su auditoría colaborativa. Asimismo, reemplazar la recursividad profunda por estructuras iterativas y eliminar conversiones innecesarias de tipos optimiza el tiempo de CPU y previene desbordamientos de pila sin comprometer la precisión de las alertas operativas.

## Reflexión DUA

La interfaz de consola mediante opciones numeradas, etiquetas descriptivas y mensajes de estado explícitos en texto permite que operarios con distintas capacidades visuales o motrices interactúen sin depender de códigos de color ni comandos complejos. Permitir consultas flexibles por dirección hexadecimal o nombre de registro y validar rangos con retroalimentación clara ofrece múltiples formas de representación y acción. Estas decisiones favorecen la inclusión operativa en planta, aunque no sustituyen pruebas de usabilidad con usuarios reales.

## Referencias

* GitHub. (s. f.). *Documentación de GitHub*. https://docs.github.com/es
* Python Software Foundation. (s. f.-a). *Estructuras de datos*. Documentación de Python 3. https://docs.python.org/es/3/tutorial/datastructures.html
* Python Software Foundation. (s. f.-b). *time — Acceso y conversiones de tiempo*. Documentación de Python 3. https://docs.python.org/es/3/library/time.html
* Universidad Nacional Abierta y a Distancia. (2026). *Guía de aprendizaje – Tarea 5: Proyecto en GitHub y artículo de sustentación* [Curso Lenguajes Interpretados, 202037696]. Campus Virtual UNAD.
* van Rossum, G., Warsaw, B., & Coghlan, N. (2001). *PEP 8 – Style guide for Python code*. Python Software Foundation. https://peps.python.org/pep-0008/
