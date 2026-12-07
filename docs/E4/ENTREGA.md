# Entrega E4 · Observatorio del precio del limón en Colima

**Equipo:** Laura Naomi Alvarez Neri, Gonzalo Fletes Vazquez · **Etiqueta:** `e4` · **Tablero:** <https://observatorio-limon-colima-b8xpvyqt6zvwk7eag2ghms.streamlit.app/>

## Resumen en tres líneas

El Observatorio del Precio del Limón en Colima integra fuentes públicas (SNIIM, SIAP y Open-Meteo) en una arquitectura Medallion reproducible, audita sus modelos estadísticos (ARIMA(2,0,0), DOE y PCA/MANOVA/PERMANOVA) bajo la Puerta 3 y expone sus resultados en un tablero interactivo de 6 vistas. El sistema cuenta con CI en verde (40 pruebas, 61.51 % de cobertura en `src/`, `ruff`, `pip-audit`, `gitleaks`), optimización medida (−18.8 % tiempo total, −57.7 % en Capa Oro) y 98.56 % de completitud en Capa Oro. Para E4 se entregan el reporte de inteligencia para cliente, el reporte técnico final, la relatoría final, el modelo de negocio y el paquete completo de Demo Day con Plan B técnico.

---

## Ingeniería de Datos (Mtro. Román · Presentación de resultados y producto final)

| Criterio de la rúbrica | Evidencia (enlace) | Nota del equipo |
|---|---|---|
| Tablero público interactivo (6 vistas, lectura ligera desde Oro/pronóstico) | [`tablero/app.py`](../../tablero/app.py) · [Tablero en vivo](https://observatorio-limon-colima-b8xpvyqt6zvwk7eag2ghms.streamlit.app/) | Desplegado en Streamlit Community Cloud (`Python 3.12`) y validado con 6 pruebas `AppTest`. |
| Pipeline Medallion reproducible y optimización medida | [`src/pipeline.py`](../../src/pipeline.py) · [`docs/E3/optimizacion-antes-despues.md`](../E3/optimizacion-antes-despues.md) | 27.38 s → 22.24 s (−18.8 %); corrida del 2 dic en 15.83 s con 0 errores y 613 vínculos de linaje. |
| Dataset publicado, datasheet, diccionario, ética/PII y licencia | [`data/entrega-e3/`](../../data/entrega-e3/) · [`docs/E3/datasheet.md`](../E3/datasheet.md) · [`docs/E3/diccionario-datos.md`](../E3/diccionario-datos.md) · [`LICENSE-DATASET.txt`](../../LICENSE-DATASET.txt) | 0 campos PII verificados en [`docs/etica-datos.md`](../etica-datos.md); alcance legal honesto de SNIIM/SIAP. |
| Defensa técnica y Plan B de demostración en vivo | [`docs/demo/defensa-caso-negocio.md`](../demo/defensa-caso-negocio.md) · [`docs/demo/plan-contingencia.md`](../demo/plan-contingencia.md) | Incluye flujo offline reproducible y guía de dominio cruzado para ambos integrantes. |

## Análisis Estadístico (Mtro. Joel · Informe técnico ejecutivo y presentación)

| Criterio de la rúbrica | Evidencia (enlace) | Nota del equipo |
|---|---|---|
| Reporte de inteligencia de 2 páginas para cliente | [`docs/demo/reporte-inteligencia-cliente.md`](../demo/reporte-inteligencia-cliente.md) | 3 hallazgos respaldados (estado 59.8 %, calendario mensual 30.7 % vs. Lluvias/Secas 0.01 %, ARIMA(2,0,0) \$21.23–\$22.64 MXN/kg) con incertidumbre al 95 %. |
| Exportación reproducible del pronóstico y PCA | [`src/exportar_pronostico.py`](../../src/exportar_pronostico.py) · [`data/pronostico/`](../../data/pronostico/) | Coincide al 100 % con `docs/U3-E1/analisis_series_tiempo.ipynb` y `evidencias/U5E3/`. |
| Auditoría de supuestos (Puerta 3) integrada | [`docs/E3/puerta3_supuestos.md`](../E3/puerta3_supuestos.md) · [`docs/E4/reporte-tecnico-final.md`](reporte-tecnico-final.md) | Sin contradicciones entre notebooks, tablero y reportes ejecutivos. |

## Calidad en los Sistemas de Información (Mtra. Isis · Reporte con base en normas)

| Criterio de la rúbrica | Evidencia (enlace) | Nota del equipo |
|---|---|---|
| Reporte técnico final con normas ISO 25010/25012, IEEE 730, cierre de auditoría y PSP | [`docs/E4/reporte-tecnico-final.md`](reporte-tecnico-final.md) · [`docs/calidad/cierre-auditoria.md`](../calidad/cierre-auditoria.md) · [`docs/calidad/`](../calidad/) | ISO 25010 promedio 4.25/5; ISO 25012 completitud 98.56 %; 7/7 hallazgos técnicos cerrados (0 críticos); 19 defectos PSP cerrados. |
| Integración continua, cobertura ≥ 60 % y seguridad | [`.github/workflows/ci.yml`](../../.github/workflows/ci.yml) · <https://github.com/NaomiAlvarez/observatorio-limon-colima/actions/runs/46995461901> | Corrida #13 en verde: `ruff`, 40 pruebas (**61.51 %** en `src/`), Pandera, `pip-audit`, `gitleaks` (0 secretos). |
| Sello TDL honesto y modelo de negocio | [`docs/sello-tdl.md`](../sello-tdl.md) · [`data/sello/criterios.json`](../../data/sello/criterios.json) · [`docs/demo/modelo-negocio.md`](../demo/modelo-negocio.md) | 5 de 6 criterios cumplidos; disponibilidad 14 días marcada honestamente como `pendiente`. |

---

## Entregables integrados de E4 (Demo Day + Viernes 4 de diciembre)

- **Pitch de 7 minutos:** [`docs/demo/guion-pitch-7min.md`](../demo/guion-pitch-7min.md)
- **Plan B de demo en vivo:** [`docs/demo/plan-b-demo.md`](../demo/plan-b-demo.md) · [`docs/demo/plan-contingencia.md`](../demo/plan-contingencia.md)
- **Reporte de inteligencia (cliente):** [`docs/demo/reporte-inteligencia-cliente.md`](../demo/reporte-inteligencia-cliente.md)
- **Reporte técnico final:** [`docs/E4/reporte-tecnico-final.md`](reporte-tecnico-final.md)
- **Relatoría final del proyecto:** [`docs/relatoria-final.md`](../relatoria-final.md)
- **Modelo de negocio:** [`docs/demo/modelo-negocio.md`](../demo/modelo-negocio.md)
- **Video de 2 minutos para portafolio:** *(pendiente de agregar enlace una vez grabado y subido)*

## Issues de la entrega anterior

- No existen issues abiertos en el repositorio (`0` issues en GitHub al 3 de diciembre de 2026). Plantilla de pre-auditoría cruzada lista en [`docs/E3/auditoria-cruzada.md`](../E3/auditoria-cruzada.md).

---

## Uso de IA generativa (herramienta y para qué)

- **Naomi Alvarez:** empleó **Claude**, **ChatGPT** y **Gemini** para estructurar la ficha oficial de entrega E4 conforme a la plantilla del proyecto; todos los enlaces, métricas y estados corresponden a archivos y ejecuciones reales del repositorio.
- **Gonzalo Fletes:** Copilot y Gemini en desarrollo y revisión de entregas previas.
