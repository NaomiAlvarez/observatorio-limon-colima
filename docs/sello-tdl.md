# Solicitud del Sello TRUSTED DATA LAB (TDL)

**Proyecto:** Observatorio del precio del limón en Colima  
**Institución:** TecNM Campus Colima · **Equipo:** Naomi Alvarez, Gonzalo Fletes  
**Fecha de solicitud:** 30 de noviembre de 2026  
**Rama de evaluación:** `feat/sello-tdl-demo`

> **Principio de honestidad:** ningún criterio se maquilla. Todo valor proviene de código, bitácoras o evidencias ejecutadas en este repositorio; los criterios que requieren ejecución remota en GitHub Actions, despliegue público o más días de captura diaria se marcan explícitamente como **PENDIENTE** o **NO CUMPLE AÚN**.

---

## 1. Matriz de cumplimiento del Sello TDL

| # | Criterio Sello TDL | Umbral requerido | Valor real medido | Evidencia en el repositorio | Estado honesto |
|---:|---|---|---|---|---|
| 1 | **Arquitectura Medallón y reproducibilidad** | Bronce inmutable → Plata validada → Oro analítica, reproducible desde `README.md`. | 3 capas activas, `src/pipeline.py`, `requirements.txt`, `pytest.ini`. | [`src/pipeline.py`](../src/pipeline.py), [`data/oro/`](../data/oro/), [`README.md`](../README.md) | **CUMPLE** |
| 2 | **Completitud de datos (ISO/IEC 25012)** | ≥ 95.0 % en Capa Oro. | **98.56 %** global (16,856 / 17,102 celdas; Linaje 100 %, Serie mensual 98.93 %, Geoespacial 96.05 %). | [`docs/calidad/iso-25010-25012.md`](calidad/iso-25010-25012.md) | **CUMPLE** |
| 3 | **Contratos de datos y cuarentena** | Validación automática con aislamiento y motivo explícito. | Pandera activo en `src/calidad.py`; 3 registros SNIIM y 41 históricos integrados archivados con motivo en cuarentena. | [`src/calidad.py`](../src/calidad.py), [`data/cuarentena/`](../data/cuarentena/) | **CUMPLE** |
| 4 | **Rigor estadístico (Puerta 3)** | Supuestos auditados y sin contradicciones entre notebooks y textos. | Puerta 3 aprobada con limitaciones (ARIMA(2,0,0), ANOVA con 136 clusters, PERMANOVA 1,999 permutaciones); contradicciones corregidas. | [`docs/E3/puerta3_supuestos.md`](E3/puerta3_supuestos.md), [`docs/relatoria-E3.md`](relatoria-E3.md) | **CUMPLE** |
| 5 | **Eficiencia de desempeño** | Pipeline completo estable y ligero. | **22.236 s** ($\sigma = 0.420\text{ s}$, −18.8 % vs. baseline), Capa Oro −57.7 %, RAM pico **10.64 MB**, 0 errores. | [`evidencias/E3/`](../evidencias/E3/), [`docs/calidad/iso-25010-25012.md`](calidad/iso-25010-25012.md) | **CUMPLE** |
| 6 | **Pruebas unitarias y cobertura CI** | Pruebas pasando y cobertura ≥ 60 % en `src/` verificada en CI (`ruff` + `pytest --cov`). | **26 pruebas pasando** localmente (`pytest -v` en 5.89 s); workflow `.github/workflows/ci.yml` creado con `--cov-fail-under=60` y `ruff`, pero `pytest-cov` y `ruff` no están instalados en el entorno local sin red. | [`tests/`](../tests/), [`.github/workflows/ci.yml`](../.github/workflows/ci.yml) | **PENDIENTE DE VERIFICACIÓN EN CI** (al hacer `git push`) |
| 7 | **Seguridad y ética de datos** | 0 secretos filtrados, 0 datos personales, respeto a `robots.txt` y auditoría de dependencias. | 0 datos personales (`docs/etica-datos.md`); **0 secretos** en escaneo local; `gitleaks` y `pip-audit` integrados en `ci.yml` (pendientes de corrida remota en GitHub Actions). | [`docs/etica-datos.md`](etica-datos.md), [`.github/workflows/ci.yml`](../.github/workflows/ci.yml) | **PENDIENTE DE VERIFICACIÓN EN CI** (escaneo local limpio; falta corrida remota de `gitleaks`/`pip-audit`) |
| 8 | **Disponibilidad operativa (14 días)** | $A = \text{MTBF}/(\text{MTBF}+\text{MTTR}) \ge 95\,\%$ sobre capturas diarias de 14 días. | $A = 100.0\,\%$ aritmético (12 eventos exitosos, 0 fallos), pero solo **2 días únicos** con captura en la ventana (`captura.yml` era semanal hasta hoy 30 nov). | [`src/fiabilidad.py`](../src/fiabilidad.py), [`docs/calidad/fiabilidad.md`](calidad/fiabilidad.md) | **NO CUMPLE AÚN** (muestra insuficiente; captura diaria inicia hoy 30 nov) |
| 9 | **Tablero público accesible** | Tablero funcional en URL pública con 4 vistas leyendo solo `data/oro/` y `evidencias/`. | Código completo y verificado (`tablero/app.py`, `tablero/datos.py`, 4 vistas); despliegue en Streamlit Community Cloud requiere conexión de cuenta GitHub por el equipo. | [`tablero/app.py`](../tablero/app.py), [`tablero/datos.py`](../tablero/datos.py), [`README.md`](../README.md) | **PENDIENTE DE DESPLIEGUE** (código listo; falta publicar URL en Streamlit Cloud) |
| 10 | **Documentación SQA, procesos PSP y Demo Day** | Plan SQA IEEE 730, requerimientos, ISO 25010/25012, procesos/PSP/DataOps y paquete Demo Day. | Todos los documentos redactados con cifras reales (33.72 h PSP, 18 defectos, 0 críticos abiertos) y evidencias enlazadas. | [`docs/calidad/`](calidad/), [`docs/demo/`](demo/) | **CUMPLE** |

---

## 2. Resumen de brechas abiertas y plan de cierre

De los 10 criterios auditados: **6 cumplen completamente**, **3 están pendientes de ejecución/despliegue remoto** (se cierran al subir la rama a GitHub y conectar Streamlit Community Cloud) y **1 no cumple aún por muestra insuficiente** (disponibilidad en 14 días diarios).

| Brecha abierta | Acción concreta para cerrarla | Responsable | Plazo estimado |
|---|---|---|---|
| **Criterio 6 y 7 (CI: cobertura ≥ 60 %, `ruff`, `gitleaks`, `pip-audit`)** | Hacer `git push` de `feat/sello-tdl-demo` y abrir PR a `main` para que GitHub Actions ejecute `.github/workflows/ci.yml` y verificar el badge en verde. | Naomi / Gonzalo | 30 nov 2026 (antes de 23:59) |
| **Criterio 9 (URL pública del tablero)** | Conectar el repositorio en Streamlit Community Cloud apuntando a `tablero/app.py` y pegar la URL pública en `README.md`. | Naomi / Gonzalo | 1 dic 2026 (antes del Demo Day) |
| **Criterio 8 (Disponibilidad en 14 días diarios)** | Mantener `.github/workflows/captura.yml` corriendo diariamente (`0 12 * * *`) y re-ejecutar `python src/fiabilidad.py` el 14 de diciembre de 2026. | Automatizado (GitHub Actions) | 14 dic 2026 |

---

## Uso de IA generativa (herramienta y para qué)

- **Naomi Alvarez:** utilizó **Claude**, **ChatGPT** y **Gemini** para consolidar la matriz de criterios del Sello TDL y redactar el plan de cierre; cada estado (`CUMPLE`, `PENDIENTE`, `NO CUMPLE AÚN`) fue verificado contra las ejecuciones reales del repositorio.
- **Gonzalo Fletes:** pendiente de confirmación.
