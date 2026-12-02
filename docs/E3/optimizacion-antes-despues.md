# Evidencia de Optimización Medida (Antes vs. Después) · Etapa E3

**Proyecto:** Observatorio del precio del limón en Colima  
**Fuentes de medición real:** [`evidencias/E3/tabla_comparativa_global.csv`](../../evidencias/E3/tabla_comparativa_global.csv), [`evidencias/E3/tabla_comparativa_pasos.csv`](../../evidencias/E3/tabla_comparativa_pasos.csv), [`evidencias/E3/benchmark_baseline_corridas.csv`](../../evidencias/E3/benchmark_baseline_corridas.csv), [`evidencias/E3/benchmark_optimizado_corridas.csv`](../../evidencias/E3/benchmark_optimizado_corridas.csv) y ejecución verificada el **2 de diciembre de 2026**.

---

## 1. Condiciones y metodología de medición

- **Benchmark controlado (5 corridas independientes por fase):** ejecutado sobre el mismo conjunto de datos Bronce (3,634 registros SNIIM válidos, 23 archivos `.csv.gz` de SIAP y 5 JSON de Open-Meteo), medido con `time.perf_counter()` y `tracemalloc` (`benchmarks/`).
- **Corrida en vivo de validación (2 de diciembre de 2026):** tras incorporar el lote SNIIM del 1 de diciembre (`2026-11-18_2026-12-01.html`), `python src/pipeline.py` finalizó en **15.83 s** con **0 errores** y **0 discrepancias de linaje**.
- **Fórmulas utilizadas:**

$$
\text{Mejora de tiempo (\%)} = \frac{T_{\text{antes}} - T_{\text{después}}}{T_{\text{antes}}} \times 100
\qquad
\text{Tasa de errores (\%)} = \frac{\text{Registros con error}}{\text{Registros procesados}} \times 100
$$

---

## 2. Tabla comparativa Antes vs. Después (métricas reales)

| Métrica | Antes de optimizar (Baseline, media 5 corridas) | Después de optimizar (Optimizado, media 5 corridas) | Mejora / Diferencia |
|---|---:|---:|---:|
| **Tiempo total de ejecución (media)** | **27.379 s** | **22.236 s** | **−5.143 s (+18.8 % más rápido, 1.23×)** |
| **Desviación estándar del tiempo ($\sigma$)** | **2.357 s** | **0.420 s** | **−1.937 s (+82.2 % más estable, 5.61×)** |
| **Tiempo Capa Oro y Linaje (Paso 7)** | **1.310 s** | **0.553 s** | **−0.756 s (+57.7 % más rápido, 2.37×)** |
| **Tiempo Ingesta e Integración (Paso 1)** | **23.279 s** | **18.956 s** | **−4.323 s (+18.6 % más rápido, 1.23×)** |
| **Memoria RAM pico (`tracemalloc`)** | **10.69 MB** | **10.64 MB** | **−0.05 MB (+0.5 %, consumo controlado)** |
| **Errores de ejecución / excepciones** | **0** | **0** | **0 (100 % robustez)** |
| **Discrepancias en linaje y fechas** | **0** | **0** | **0 (100 % integridad)** |
| **Registros válidos SNIIM (corrida benchmark / 2 dic)** | 3,634 / — | 3,634 / **3,706** (de 3,707) | **99.97 % válidos** en corrida del 2 dic |
| **Registros rechazados a cuarentena SNIIM (corrida 2 dic)** | 1 incoherente | **1** (de 3,707) | **Tasa de error SNIIM = 0.027 %** |
| **Registros válidos Integrado → Oro** | 137 / 137 | **137 / 137** (0 rechazados) | **100.0 % válidos** (Tasa de error = **0.00 %**) |
| **Completitud global Capa Oro (ISO 25012)** | 98.56 % | **98.56 %** (16,856 / 17,102 celdas) | Cumple meta ≥ 95.0 % |

*(Nota transparente sobre `cuarentena_total` en los CSV de benchmark: en el benchmark optimizado aparece `44` porque `data/cuarentena/` es un archivo histórico acumulativo e idempotente que conserva 3 filas archivadas de SNIIM + 41 filas históricas de corridas anteriores cuando faltaba clima antes del arreglo; en la ejecución actual del 2 de diciembre solo se rechazó 1 fila en SNIIM y 0 en integrado).*

---

## 3. Cambios técnicos que produjeron la mejora

1. **Lectura paralela multihilo de SIAP con PyArrow (`src/integracion.py`):** `ThreadPoolExecutor(max_workers=4)` + `engine="pyarrow"` sobre los 23 archivos `.csv.gz` redujo el Paso 1 en **−4.32 s (−18.6 %)**.
2. **Haversine vectorizado en NumPy (`src/geoespacial.py`):** sustituyó el bucle escalar `itertuples()` por `haversine_km_vectorizado`, acelerando la generación de Capa Oro en **−57.7 % (2.37×)**, verificado con `tests/test_optimizacion.py`.
3. **Resolución de linaje en $O(1)$ mediante diccionarios hash (`src/integracion.py`):** eliminó búsquedas repetidas por fila para asignar `fecha_ingesta_bronce` y `sha256_bronce`.
4. **Persistencia columnar Parquet con compresión Snappy (`src/pipeline.py`):** estandarizó `engine="pyarrow", compression="snappy"` en Plata y Oro.

---

## Uso de IA generativa (herramienta y para qué)

- **Naomi Alvarez:** utilizó **Claude**, **ChatGPT** y **Gemini** para consolidar la tabla comparativa y las fórmulas; todos los valores provienen literalmente de `evidencias/E3/tabla_comparativa_global.csv`, `tabla_comparativa_pasos.csv` y la ejecución de `python src/pipeline.py` del 2 de diciembre de 2026.
- **Gonzalo Fletes:** Copilot y Gemini en la revisión de la documentación de E3.
