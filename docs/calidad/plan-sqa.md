# Plan de Aseguramiento de la Calidad del Software (SQA) · IEEE 730

**Proyecto:** Observatorio del precio del limón en Colima (TRUSTED DATA LAB · TecNM Campus Colima)  
**Equipo:** Naomi Alvarez, Gonzalo Fletes  
**Versión:** 1.0 · **Fecha:** 30 de noviembre de 2026  
**Estándar de referencia:** IEEE Std 730 (Software Quality Assurance Processes), adaptado a un proyecto de ingeniería de datos con arquitectura Medallón (Bronce → Plata → Oro).

---

## 1. Propósito y alcance

Este plan define las actividades, responsabilidades, estándares, métricas y controles de aseguramiento de la calidad aplicados al ecosistema del Observatorio:

- **Ingesta y ETL (`src/`):** extractores (`sniim_captura.py`, `siap_captura.py`, `clima_captura.py`), limpieza (`limpieza.py`), validación (`calidad.py`), integración (`integracion.py`), capa geoespacial (`geoespacial.py`), generación de Capa Oro (`oro.py`), orquestador (`pipeline.py`), captura diaria (`ejecutar_captura_diaria.py`) y fiabilidad (`fiabilidad.py`).
- **Datos versionados (`data/`):** capas Bronce (inmutable), Plata (tipada y validada), Oro (analítica), Cuarentena (registros rechazados con motivo explícito) y series de tiempo.
- **Análisis estadístico (`docs/U3-E1`, `docs/E2`, `docs/E3`):** series de tiempo, diseño de experimentos (DOE) y análisis multivariado (PCA/MANOVA/PERMANOVA), regulados por la **Puerta 3 de supuestos estadísticos** (`docs/E3/puerta3_supuestos.md`).
- **Visualización pública (`tablero/`):** aplicación Streamlit que consume únicamente `data/oro/` y `evidencias/`.
- **Automatización (`.github/workflows/`):** captura diaria (`captura.yml`) e integración continua con controles de seguridad (`ci.yml`).

---

## 2. Documentos de referencia

- [`docs/calidad/requerimientos.md`](requerimientos.md) — especificación verificable y trazable de requerimientos.
- [`docs/calidad/iso-25010-25012.md`](iso-25010-25012.md) — evaluación de calidad del producto (ISO/IEC 25010) y de datos (ISO/IEC 25012).
- [`docs/calidad/fiabilidad.md`](fiabilidad.md) — métricas de confiabilidad y disponibilidad operativa.
- [`docs/calidad/procesos-psp.md`](procesos-psp.md) — autoevaluación MoProSoft/CMMI, retrospectiva PSP y DataOps.
- [`docs/E3/puerta3_supuestos.md`](../E3/puerta3_supuestos.md) — auditoría de supuestos estadísticos.
- [`docs/etica-datos.md`](../etica-datos.md) — marco ético, licencias y cumplimiento de `robots.txt`.
- [`calidad/defectos-naomi.csv`](../../calidad/defectos-naomi.csv), [`calidad/defectos-gonzalo.csv`](../../calidad/defectos-gonzalo.csv) — bitácoras de defectos PSP.
- [`calidad/tiempo-naomi.csv`](../../calidad/tiempo-naomi.csv), [`calidad/tiempo-gonzalo.csv`](../../calidad/tiempo-gonzalo.csv) — bitácoras de tiempo PSP.

---

## 3. Gestión, roles y responsabilidades

| Rol SQA | Responsable | Responsabilidades concretas en el repositorio |
|---|---|---|
| Líder de Calidad de Datos y Estadística | **Naomi Alvarez** | Validación de contratos Pandera (`src/calidad.py`), auditoría de supuestos estadísticos (Puerta 3), pruebas unitarias (`tests/`), verificación del tablero (`tablero/`), mantenimiento de bitácoras PSP propias. |
| Líder de Ingesta, Automatización y Rendimiento | **Gonzalo Fletes** | Extractores públicos (SNIIM, SIAP, Open-Meteo), arquitectura Bronce/Plata/Oro, benchmarks de rendimiento (`evidencias/E3/`), workflows de GitHub Actions y mantenimiento de bitácoras PSP propias. |
| Revisión cruzada (Peer Review) | **Naomi ↔ Gonzalo** | Revisión de Pull Requests hacia `main`, validación cruzada de relatorías (`docs/relatoria-E*.md`) y verificación de ausencia de contradicciones entre notebooks y documentación. |

---

## 4. Estándares, prácticas y convenciones

- **Estilo y análisis estático:** `ruff check src tests tablero` ejecutado en CI (`.github/workflows/ci.yml`).
- **Control de versiones:** ramas temáticas por entrega/funcionalidad (`Rama-Naomi`, `Rama-Gonzalo`, `feat/sello-tdl-demo`), commits atómicos con prefijos convencionales (`feat`, `fix`, `ci`, `docs`, `test`), sin reescritura de historial (`push --force` prohibido) y sin modificar `data/bronce/` manualmente.
- **Pruebas automatizadas:** `pytest` con cobertura mínima configurada en CI del **60 %** sobre `src/` (`--cov=src --cov-fail-under=60`). Actualmente pasan **26 pruebas unitarias**.
- **Contratos de datos:** validación esquemática con **Pandera** (`src/calidad.py`) que separa automáticamente registros inválidos a `data/cuarentena/` con motivo explícito sin detener silenciosamente la ingesta.
- **Seguridad y privacidad:** cero datos personales; respeto de `robots.txt` y pausas mínimas de 1 s entre peticiones al mismo dominio; escaneo de secretos (`gitleaks`) y vulnerabilidades de dependencias (`pip-audit`) en CI.

---

## 5. Revisiones y auditorías (Puertas de Calidad)

El proyecto opera con cuatro puertas de control verificables:

1. **Puerta de Datos (Pandera + Cuarentena):** todo registro de SNIIM/SIAP/Clima debe pasar reglas de tipo, rango de precios ($P_{\min} \le P_{\text{frec}} \le P_{\max}$) y normalización NFKD; lo rechazado se archiva en `data/cuarentena/`.
2. **Puerta Estadística (Puerta 3 · `docs/E3/puerta3_supuestos.md`):** ningún resultado de series de tiempo, DOE o PCA/MANOVA se reporta al cliente sin verificar supuestos (estacionariedad, Ljung-Box, pseudorreplicación por clusters, PERMANOVA por permutaciones).
3. **Puerta de Integración Continua (`.github/workflows/ci.yml`):** en cada `push` y `pull_request` se ejecutan `ruff`, `pytest` con cobertura ≥ 60 %, puerta de calidad Pandera, `pip-audit` y `gitleaks`.
4. **Puerta del Sello TDL (`docs/sello-tdl.md`):** auditoría final con evidencia enlazada antes del Demo Day.

---

## 6. Gestión de defectos (datos reales de `calidad/defectos-*.csv`)

El equipo registra cada defecto siguiendo el formato PSP (`fecha, fase_inyectado, fase_removido, tipo, tiempo_reparacion_min, descripcion`). Resumen real acumulado al 30 de noviembre de 2026:

| Integrante | Defectos registrados | Tiempo total reparación | Promedio por defecto | Tipos principales |
|---|---:|---:|---:|---|
| Naomi Alvarez | 10 | 105 min | 10.5 min | Datos (4), Entorno (3), Codificación (2), Configuración (1) |
| Gonzalo Fletes | 9 | 387 min | 43.0 min | Contenido (3), Codificación (2), Automatización (1), Entorno (1), Metodología (1), Proceso (1) |
| **Total equipo** | **19** | **492 min** | **25.9 min** | **0 defectos críticos abiertos** |

**Política de corrección:**
- Todo defecto de **Datos** o **Codificación** que afecte integridad de Capa Plata/Oro requiere prueba de regresión en `tests/` o regla en `src/calidad.py` (ejemplo: separación a cuarentena del registro incoherente del 2025-03-05 Colima→Cd. Obregón y normalización NFKD de acentos).
- El tiempo medio de reparación consolidado (**25.9 min/defecto**) cumple la meta interna (≤ 30 min), aunque refleja dos defectos iniciales costosos en E0 (120 min y 240 min en configuración de automatización y entorno) que motivaron la estandarización del CI y de `requirements.txt`.

---

## 7. Gestión de configuración, respaldo y riesgos SQA

- **Respaldo y reproducibilidad:** el código, pruebas, configuraciones, bitácoras y artefactos ligeros viven en Git; `.gitignore` excluye cachés y artefactos temporales (`__pycache__/`, `.pytest_cache/`, `.ruff_cache/`, `.venv/`).
- **Riesgos identificados y mitigación:**
  - *Cambio de formato HTML en SNIIM o caída del portal:* mitigado con `ejecutar_captura_diaria.py`, bitácora de errores y cuarentena sin corromper Capa Oro.
  - *Rezago de publicación anual del SIAP (ciclo 2026):* clasificado explícitamente como `no_disponible` y documentado en el tablero y en ISO 25012.
  - *Ventana corta de captura diaria:* mitigado cambiando `captura.yml` a frecuencia diaria el 30 de noviembre y documentando honestamente el estado `PENDIENTE` en disponibilidad.

---

## Uso de IA generativa (herramienta y para qué)

- **Naomi Alvarez:** empleó **Claude**, **ChatGPT** y **Gemini** para estructurar las secciones del estándar IEEE 730 y redactar borradores técnicos; todas las cifras de defectos, pruebas y rutas del repositorio fueron extraídas directamente de `calidad/defectos-*.csv` y verificadas localmente.
- **Gonzalo Fletes:** pendiente de confirmación.
