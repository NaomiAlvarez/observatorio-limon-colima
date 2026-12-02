# Pre-auditoría Cruzada Express · Ingeniería de Datos (E3)

**Proyecto auditado:** Observatorio del precio del limón en Colima  
**Repositorio:** <https://github.com/NaomiAlvarez/observatorio-limon-colima>  
**Equipo responsable:** Laura Naomi Alvarez Neri y Gonzalo Fletes Vazquez  
**Equipo auditor:** *(pendiente de registrar al intercambiar repositorio en clase)*  
**Fecha de auditoría:** *(pendiente de registrar en clase)*

> **Nota:** esta lista de verificación y plantilla se dejan listas para registrar únicamente las observaciones reales que emita el equipo auditor durante la sesión de clase (no se inventan hallazgos previos).

---

## 1. Lista de verificación para el equipo auditor

### Punto A · Ficha técnica, ética, PII y licencia del dataset
- [ ] Justificación técnica de cada fuente (SNIIM, SIAP, Open-Meteo, Geoespacial): [`docs/E3/diccionario-datos.md`](diccionario-datos.md) y [`docs/E3/datasheet.md`](datasheet.md).
- [ ] Diccionario de datos con tipos, unidades, rangos, nulos y origen: [`docs/E3/diccionario-datos.md`](diccionario-datos.md).
- [ ] Transformaciones relacionadas con sus scripts reales (`src/*.py`).
- [ ] Limitaciones reales de las fuentes, `robots.txt` y términos de servicio: [`docs/etica-datos.md`](../etica-datos.md).
- [ ] Declaración explícita de auditoría PII campo por campo: [`docs/etica-datos.md`](../etica-datos.md#5-privacidad-protecci%C3%B3n-de-datos-y-auditor%C3%ADa-pii).
- [ ] Licencia abierta visible y alcance honesto respecto a fuentes de terceros: [`LICENSE-DATASET.txt`](../../LICENSE-DATASET.txt).

### Punto B · Tabla de optimización medida (Antes vs. Después)
- [ ] Métricas reales antes y después (tiempo, desviación estándar, RAM, errores, calidad): [`docs/E3/optimizacion-antes-despues.md`](optimizacion-antes-despues.md).
- [ ] Evidencia reproducible en [`evidencias/E3/tabla_comparativa_global.csv`](../../evidencias/E3/tabla_comparativa_global.csv) y [`evidencias/E3/tabla_comparativa_pasos.csv`](../../evidencias/E3/tabla_comparativa_pasos.csv).
- [ ] Fórmulas de mejora porcentual y tasa de errores verificables.

### Punto C · Pipeline completo y GitHub Actions
- [ ] Ejecución completa de `python src/pipeline.py` sin errores (Bronce → Plata → Cuarentena → Oro).
- [ ] Puerta de calidad Pandera activa (`src/calidad.py`) y conservación de filas (`entrada = Plata + cuarentena`).
- [ ] Captura diaria automatizada (`.github/workflows/captura.yml`) y manejo de errores (`src/ejecutar_captura_diaria.py`).
- [ ] Workflow de CI en verde (`.github/workflows/ci.yml`: `ruff`, `pytest --cov=src --cov-fail-under=60`, Pandera, `pip-audit`, `gitleaks`).
- [ ] `.gitignore` excluye entornos virtuales, cachés, `.env` y temporales, sin secretos expuestos.

### Punto D · Relatoría E3 y trazabilidad
- [ ] Existencia y formato oficial de [`docs/relatoria-E3.md`](../relatoria-E3.md) (máximo 2 páginas, 6 secciones + Uso de IA generativa).
- [ ] Correspondencia entre lo documentado, los commits en Git y las pruebas (`tests/`).

---

## 2. Plantilla de registro de observaciones (para llenar en clase)

| Punto auditado | Observación | Gravedad (Crítica / Mayor / Menor) | Corrección propuesta | Estado (Abierto / Cerrado) |
|---|---|---|---|---|
| Punto A · Ficha técnica y licencia | *(pendiente de revisión en clase)* | — | — | Pendiente |
| Punto B · Optimización antes vs. después | *(pendiente de revisión en clase)* | — | — | Pendiente |
| Punto C · Pipeline y GitHub Actions | *(pendiente de revisión en clase)* | — | — | Pendiente |
| Punto D · Relatoría E3 | *(pendiente de revisión en clase)* | — | — | Pendiente |

---

## Uso de IA generativa (herramienta y para qué)

- **Naomi Alvarez:** empleó **Claude**, **ChatGPT** y **Gemini** para estructurar la lista de verificación de los puntos A–D y la plantilla de registro; todos los enlaces apuntan a archivos reales del repositorio.
- **Gonzalo Fletes:** revisión del equipo en clase.
