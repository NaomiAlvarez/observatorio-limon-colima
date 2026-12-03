# Check-in de Consolidación · Ingeniería de Datos (Classroom)

**Proyecto:** Observatorio del precio del limón en Colima (TRUSTED DATA LAB · TecNM Campus Colima)  
**Equipo:** Laura Naomi Alvarez Neri y Gonzalo Fletes Vazquez  
**Fecha:** 2 de diciembre de 2026

---

## 1. Repositorio y commit

- **Repositorio GitHub:** <https://github.com/NaomiAlvarez/observatorio-limon-colima>
- **Rama principal:** `main`
- **Commit de consolidación en `main`:** [`ddbe595`](https://github.com/NaomiAlvarez/observatorio-limon-colima/commit/ddbe595a4069d36b0a0be0d666584ed3a7ddf500) *(verificado en verde en GitHub Actions #13)*
- **Cambios integrados:** tablero público multipágina de 6 vistas (`tablero/`), exportación reproducible de pronóstico ARIMA(2,0,0) y proyección PCA (`src/exportar_pronostico.py`), captura diaria con bitácora (`.github/workflows/captura.yml`), CI/seguridad en verde (`.github/workflows/ci.yml`), cobertura de pruebas al **61.51 %** en `src/` (40 pruebas), saneamiento de `.gitignore`, Plan B técnico, defensa de caso de negocio y diccionario de datos completo.
- **Referencias directas:**
  - Ficha técnica y diccionario: [`docs/E3/datasheet.md`](datasheet.md) · [`docs/E3/diccionario-datos.md`](diccionario-datos.md)
  - Licencia abierta (CC BY 4.0 con alcance honesto): [`LICENSE-DATASET.txt`](../../LICENSE-DATASET.txt)
  - Limitaciones, `robots.txt`, ética y auditoría PII: [`docs/etica-datos.md`](../etica-datos.md)
  - Relatoría E3: [`docs/relatoria-E3.md`](../relatoria-E3.md)

---

## 2. Tabla de optimización medida (Antes vs. Después)

Medición empírica sobre 5 corridas independientes por fase (`evidencias/E3/tabla_comparativa_global.csv` y `tabla_comparativa_pasos.csv`):

| Métrica | Antes (Baseline) | Después (Optimizado) | Mejora obtenida |
|---|---:|---:|---:|
| Tiempo total de ejecución (media) | 27.379 s | **22.236 s** | **−5.143 s (+18.8 % más rápido, 1.23×)** |
| Estabilidad del tiempo ($\sigma$) | 2.357 s | **0.420 s** | **+82.2 % más estable (5.61×)** |
| Generación de Capa Oro y Linaje | 1.310 s | **0.553 s** | **+57.7 % más rápido (2.37×)** |
| Memoria RAM pico (`tracemalloc`) | 10.69 MB | **10.64 MB** | −0.05 MB (+0.5 %) |
| Errores de ejecución / discrepancias linaje | 0 / 0 | **0 / 0** | **100 % robustez e integridad** |
| Calidad de datos (completitud Capa Oro) | 98.56 % | **98.56 %** (137/137 Oro válidos; SNIIM 3,706/3,707 = 99.97 %) | Cumple meta ≥ 95 % (tasa de rechazo SNIIM = 0.027 %) |

**Causas técnicas de la mejora:** descompresión paralela de 23 `.csv.gz` de SIAP con PyArrow (`ThreadPoolExecutor`), cálculo geodésico Haversine vectorizado en NumPy (`src/geoespacial.py`), mapas hash $O(1)$ para linaje SHA-256 y escritura Parquet con compresión Snappy. Detalle completo en [`docs/E3/optimizacion-antes-despues.md`](optimizacion-antes-despues.md).

---

## 3. Evidencia de ejecución exitosa

- **GitHub Actions en verde (`main`):** corrida **#13** del workflow `Integración Continua y Seguridad (CI)` — estado **`success`** el 2 de diciembre de 2026 (`23:31 UTC`, commit `ddbe595`):
  - Enlace: <https://github.com/NaomiAlvarez/observatorio-limon-colima/actions/runs/46995461901>
  - Pasos aprobados: `ruff`, `pytest --cov=src --cov-fail-under=60` (**61.51 %**, 40 pruebas incluyendo 6 `AppTest`), Puerta de Calidad Pandera, `pip-audit` y `gitleaks` (**0 secretos**).
  - *Incidencia detectada y saneada:* la corrida #11 de `Captura diaria de datos` (`2026-12-02 10:32 UTC`) falló en el paso de captura y omitió guardar `calidad/bitacora_ejecuciones.csv`; se agregó `if: ${{ !cancelled() }}` al paso de guardado en `.github/workflows/captura.yml` para persistir siempre los registros de bitácora (incluyendo fallos) para MTBF/MTTR.
- **Ejecución local completa del pipeline (`2 de diciembre de 2026`):**
  - Comando: `python src/pipeline.py` → **`returncode=0` en `15.83 s`**.
  - Etapas completadas: lectura de Bronce (incluyendo lote SNIIM del `2026-12-01`) → limpieza Plata → Puerta Pandera (`3,706/3,707` SNIIM válidos + `1` en cuarentena; `137/137` integrado válido) → actualización de Capa Oro (`137×55` mensual, `174×24` geoespacial, `613` vínculos de linaje) → auditoría de fechas de ingesta (`274` auditadas, **0 discrepancias**).

---

## 4. Observaciones de la pre-auditoría cruzada

- **Estado:** *Pendiente de completar durante la sesión de intercambio en clase.*
- **Plantilla lista para el equipo auditor:** [`docs/E3/auditoria-cruzada.md`](auditoria-cruzada.md) (cubre Puntos A, B, C y D con tabla de gravedad, corrección y estado).

---

## Uso de IA generativa (herramienta y para qué)

- **Naomi Alvarez:** utilizó **Claude**, **ChatGPT** y **Gemini** para sintetizar el check-in de consolidación en el formato de 4 apartados; todos los enlaces, hashes, tiempos y conteos corresponden a ejecuciones reales verificadas en GitHub Actions y localmente el 2 de diciembre de 2026.
- **Gonzalo Fletes:** Copilot y Gemini en la revisión de E3 y documentación del dataset.
