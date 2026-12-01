# Especificación de Requerimientos Verificables y Trazables

**Proyecto:** Observatorio del precio del limón en Colima (TRUSTED DATA LAB · TecNM Campus Colima)  
**Versión:** 1.0 · **Fecha:** 30 de noviembre de 2026

Cada requerimiento tiene un identificador único, criterio de aceptación medible, método de verificación y trazabilidad directa a un artefacto del repositorio.

---

## 1. Requerimientos Funcionales (RF)

| ID | Descripción del requerimiento | Criterio de aceptación | Método de verificación | Artefacto / Evidencia | Estado |
|---|---|---|---|---|---|
| **RF-01** | Ingestar precios mayoristas del limón mexicano desde SNIIM respetando `robots.txt` y pausa ≥ 1 s entre peticiones. | Se guarda copia inmutable en `data/bronce/sniim/` y se registra corrida en bitácora. | Inspección de código + ejecución `src/sniim_captura.py` + `tests/test_calidad.py`. | `src/sniim_captura.py`, `data/bronce/sniim/_bitacora.csv` | Cumple |
| **RF-02** | Ingestar datos productivos agrícolas del SIAP y variables climáticas de Open-Meteo para estados productores. | Archivos persistidos en `data/bronce/siap/` y `data/bronce/clima/` con manejo explícito de rezago `no_disponible`. | Ejecución + pruebas unitarias de extractores y bitácoras. | `src/siap_captura.py`, `src/clima_captura.py` | Cumple |
| **RF-03** | Validar contratos de datos en Capa Plata con Pandera y aislar registros inválidos en cuarentena con motivo explícito. | 100 % de registros fuera de regla (`orden_precios`, `precio_incoherente`, nulos críticos) pasan a `data/cuarentena/` sin contaminar Plata/Oro. | `pytest tests/test_calidad.py -v` + revisión de `data/cuarentena/`. | `src/calidad.py`, `data/cuarentena/sniim_diario.csv` | Cumple |
| **RF-04** | Integrar SNIIM + SIAP + Clima en tablas analíticas de Capa Oro en formato Parquet con linaje trazable. | Generación reproducible de `oro_serie_mensual_observatorio.parquet`, `oro_mercados_geoespacial.parquet` y `oro_linaje_matriz.parquet`. | `pytest tests/test_oro.py tests/test_limpieza_integracion.py -v`. | `src/integracion.py`, `src/oro.py`, `data/oro/` | Cumple |
| **RF-05** | Generar pronóstico a 6 meses del precio del limón en Colima con intervalo de confianza al 95 % y validación sin fuga de datos. | Modelo ARIMA(2,0,0) validado en partición temporal (may–oct 2026) y tabla exportada en `evidencias/U3E1/pronostico_arima_colima.csv`. | Re-ejecución de `docs/U3-E1/analisis_series_tiempo.ipynb` + revisión de CSV. | `docs/U3-E1/analisis_series_tiempo.ipynb`, `evidencias/U3E1/pronostico_arima_colima.csv` | Cumple |
| **RF-06** | Ejecutar análisis comparativo por estado y temporada (DOE y PCA/MANOVA/PERMANOVA) auditado por Puerta 3. | Todas las conclusiones interpretadas con errores agrupados (136 clusters) y PERMANOVA; sin contradicciones entre notebooks y reportes. | Revisión de `docs/E3/puerta3_supuestos.md` y notebooks `E2`/`E3`. | `docs/E2/diseno_experimentos.ipynb`, `docs/E3/analisis_multivariado.ipynb`, `docs/E3/puerta3_supuestos.md` | Cumple |
| **RF-07** | Publicar un tablero interactivo en Streamlit con 4 páginas (precio y pronóstico, mapa PCA, calidad de datos, estado Sello TDL) leyendo solo `data/oro/` y `evidencias/`. | Las 4 vistas cargan sin recomputar modelos pesados y muestran cuarentena, última captura e interpretación para cliente. | Compilación `py_compile`, pruebas en `tests/test_limpieza_integracion.py` y ejecución local/Cloud de `streamlit run tablero/app.py`. | `tablero/app.py`, `tablero/datos.py` | Cumple (despliegue Cloud pendiente de publicación por el usuario) |
| **RF-08** | Ejecutar captura automática diaria en GitHub Actions con bitácora estructurada (`fecha_utc, fuente, resultado, duracion_seg, mensaje_error`). | Cron diario `0 12 * * *`, `workflow_dispatch`, `concurrency` y registro en `calidad/bitacora_ejecuciones.csv`. | Revisión de `.github/workflows/captura.yml` + prueba de `src/ejecutar_captura_diaria.py`. | `.github/workflows/captura.yml`, `src/ejecutar_captura_diaria.py`, `calidad/bitacora_ejecuciones.csv` | Cumple (corridas diarias acumulándose desde 30 nov) |

---

## 2. Requerimientos No Funcionales (RNF)

| ID | Categoría (ISO 25010) | Descripción del requerimiento | Criterio medible | Método de verificación | Evidencia | Estado |
|---|---|---|---|---|---|---|
| **RNF-01** | Calidad de datos (ISO 25012) | Completitud global de la Capa Oro ≥ 95 %. | Celdas no nulas / totales ≥ 95.0 %. | Script de perfilado sobre `data/oro/*.parquet`. | `docs/calidad/iso-25010-25012.md` (**98.56 %** medido) | Cumple |
| **RNF-02** | Eficiencia de desempeño | Ejecución completa del pipeline sin exceder 30 s ni 50 MB de RAM pico. | Tiempo medio < 30 s, RAM pico < 50 MB, 0 errores. | Benchmarks reproducibles en `evidencias/E3/`. | Optimizado: **22.236 s** (σ = 0.420 s), **10.64 MB** RAM pico | Cumple |
| **RNF-03** | Fiabilidad / Disponibilidad | Disponibilidad operativa $A \ge 95\,\%$ en los últimos 14 días de captura diaria. | $A = \text{MTBF}/(\text{MTBF}+\text{MTTR}) \ge 95\,\%$ con ≥ 7–14 días diarios observados. | `python src/fiabilidad.py` + `tests/test_fiabilidad.py`. | `docs/calidad/fiabilidad.md` (100 % aritmético pero solo 2 días observados) | Pendiente (muestra insuficiente) |
| **RNF-04** | Mantenibilidad / Pruebas | Cobertura de pruebas unitarias ≥ 60 % en `src/` y linting sin errores. | `pytest --cov=src --cov-fail-under=60` y `ruff check` en verde en CI. | GitHub Actions (`.github/workflows/ci.yml`). | 26 pruebas pasando localmente; CI pendiente de primera ejecución en push | En verificación (al hacer push) |
| **RNF-05** | Seguridad y Privacidad | Cero secretos filtrados, cero datos personales y auditoría de dependencias. | `gitleaks` = 0 hallazgos, `pip-audit` revisado, `docs/etica-datos.md` vigente. | Escaneo local + CI (`gitleaks`, `pip-audit`). | 0 secretos en escaneo local; CI configurado en `.github/workflows/ci.yml` | Cumple (CI pendiente de primer push) |
| **RNF-06** | Portabilidad / Reproducibilidad | Cualquier persona puede clonar, instalar `requirements.txt` y correr pruebas y tablero. | Instrucciones verificables en `README.md` y dependencias declaradas. | Revisión de `requirements.txt`, `pytest.ini`, `README.md`. | `README.md`, `requirements.txt` | Cumple |

---

## 3. Matriz de trazabilidad resumida

- **Ingesta y Capa Bronce:** RF-01, RF-02, RF-08, RNF-03, RNF-05.
- **Calidad, Limpieza y Capa Plata/Oro:** RF-03, RF-04, RNF-01, RNF-02.
- **Analítica Estadística (U3-E1, E2, E3):** RF-05, RF-06.
- **Tablero y Entrega Pública:** RF-07, RNF-04, RNF-06.

---

## Uso de IA generativa (herramienta y para qué)

- **Naomi Alvarez:** utilizó **Claude**, **ChatGPT** y **Gemini** para dar formato tabular y redactar criterios medibles de los requerimientos funcionales y no funcionales; cada artefacto enlazado y estado fue contrastado contra el código y evidencias del repositorio.
- **Gonzalo Fletes:** pendiente de confirmación.
