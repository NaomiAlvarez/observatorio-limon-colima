# Plan B Técnico de Contingencia · Demo Day

**Proyecto:** Observatorio del precio del limón en Colima  
**Fecha:** 2 de diciembre de 2026  
**Complementa:** [`docs/demo/plan-b-demo.md`](plan-b-demo.md) (niveles de presentación y video de respaldo).

> **Regla de honestidad en vivo:** si se activa el Plan B, **nunca se finge una extracción en vivo**. Se declara explícitamente ante el jurado que el pipeline se está ejecutando sobre la copia local previamente capturada en `data/bronce/` y se indica su fecha exacta de captura.

---

## 1. Matriz de escenarios de fallo y respuesta técnica

| Escenario de fallo en vivo | Síntoma esperado | Mecanismo implementado en el código | Acción de contingencia (< 30 s) |
|---|---|---|---|
| **Límite de peticiones (*rate limit* HTTP 429)** | Open-Meteo o SNIIM devuelve 429 o bloquea temporalmente. | Pausa obligatoria ≥ 1 s entre peticiones (`time.sleep(1)` en `clima_captura.py` y `sniim_captura.py`); se recomienda espera exponencial (*backoff*: 2 s, 4 s, 8 s) si se amplía el volumen. | Detener reintentos en vivo y correr `python src/pipeline.py` directamente sobre `data/bronce/` local. |
| **API temporalmente indisponible (HTTP 5xx / 404)** | Portal SNIIM lento o SIAP 2026 devuelve HTTP 404. | `siap_captura.py` clasifica HTTP 404 como `no_disponible`; `clima_captura.py` y `ejecutar_captura_diaria.py` capturan excepciones y escriben `resultado=fallo/error` en bitácora sin corromper Bronce. | Mostrar el registro en bitácora como evidencia de resiliencia y ejecutar el flujo Bronce→Plata→Oro con el respaldo local. |
| **Tiempo de espera agotado (*timeout*)** | Petición excede 20 s (`urlopen(..., timeout=20)`) o 300 s por script. | Timeout explícito en cada extractor y en `ejecutar_captura_diaria.py` (`timeout=300`) para evitar bloqueos indefinidos. | Cambiar a ejecución local offline (`python src/pipeline.py`). |
| **Respuesta vacía o HTML sin tabla** | SNIIM responde HTTP 200 pero sin tabla de cotizaciones. | `integracion.py` (`_tabla_sniim` / `leer_sniim`) detecta tablas vacías, las reporta en `sin_tabla` y continúa sin abortar el lote completo. | Mostrar el log de tolerancia a fallos y continuar con las tablas válidas en Bronce. |
| **Cambio en el formato de respuesta** | Renombrado de columnas en SIAP o estructura HTML en SNIIM. | `ALIAS_SIAP` en `integracion.py` absorbe alias conocidos; cualquier esquema incompatible es detenido en la **Puerta Pandera** (`src/calidad.py`) enviando filas a `data/cuarentena/`. | Mostrar `data/cuarentena/` y la última Capa Oro validada en Git. |
| **Sin conexión a Internet en el auditorio** | No carga Streamlit Cloud ni APIs externas. | Todo el pipeline (`src/pipeline.py`), pruebas (`pytest -v`) y tablero (`streamlit run tablero/app.py`) operan **100 % offline** usando `data/bronce/`, `data/oro/` y `evidencias/`. | Ejecutar en modo avión local y abrir `http://localhost:8501`. |

---

## 2. Inventario exacto de los datos de respaldo previamente capturados

Copia real versionada en `data/bronce/` (disponible sin internet para demostración transparente):

| Fuente | Ubicación en Bronce | Última captura verificada (UTC) | Cobertura real respaldada |
|---|---|---|---|
| **SNIIM** | `data/bronce/sniim/limon_c_semilla_4_primera/` | `2026-12-01` (`2026-11-18_2026-12-01.html`) | Noviembre 2023 – diciembre 2026 (**3,707** filas diarias crudas) |
| **SIAP** | `data/bronce/siap/municipal/` | `2026-11-23T23:10:49+00:00` (2026 = `no_disponible`) | 23 archivos `cierre_AAAA.csv.gz` (2003 – 2025) |
| **Open-Meteo** | `data/bronce/clima/` | `2026-11-20T19:33:09+00:00` | 5 estados (`colima`, `guerrero`, `michoacan`, `sinaloa`, `yucatan`), nov 2023 – nov 2026 |

---

## 3. Secuencia reproducible del Plan B offline (sin internet)

Si falla la red o una API en el Demo Day, anunciar al jurado: *"La red/API externa no responde; para no improvisar, ejecutamos el pipeline real sobre los lotes previamente capturados en Capa Bronce (último lote SNIIM: 1 de diciembre de 2026)"* y correr:

```powershell
# 1. Ejecutar pipeline completo Bronce -> Plata -> Cuarentena -> Oro (~16 s, 100% offline)
python src\pipeline.py

# 2. Regenerar pronóstico ARIMA(2,0,0) y proyección PCA (~2 s, 100% offline)
python src\exportar_pronostico.py

# 3. Abrir tablero local sobre los datos recién actualizados
streamlit run tablero/app.py
```

---

## Uso de IA generativa (herramienta y para qué)

- **Naomi Alvarez:** empleó **Claude**, **ChatGPT** y **Gemini** para estructurar la matriz de escenarios de contingencia y redactar el protocolo offline; todas las fechas de respaldo, rutas y conteos fueron verificados directamente sobre `data/bronce/` y `src/pipeline.py` el 2 de diciembre de 2026.
- **Gonzalo Fletes:** Copilot y Gemini en la revisión previa de extractores y bitácoras.
