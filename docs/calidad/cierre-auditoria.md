# Reporte de Cierre de Auditoría y Acciones Correctivas · Calidad en SI

**Proyecto:** Observatorio del precio del limón en Colima (TRUSTED DATA LAB · TecNM Campus Colima)  
**Equipo:** Laura Naomi Alvarez Neri y Gonzalo Fletes Vazquez  
**Fecha de cierre técnico:** 7 de diciembre de 2026

---

## 1. Estado de la auditoría cruzada entre equipos

- **Issues registrados en GitHub por otro equipo:** `0` issues abiertos ni cerrados al 7 de diciembre de 2026 (<https://github.com/NaomiAlvarez/observatorio-limon-colima/issues>).
- **Plantilla de pre-auditoría cruzada lista:** [`docs/E3/auditoria-cruzada.md`](../E3/auditoria-cruzada.md) (cubre ficha técnica/licencia, optimización, pipeline/CI y relatoría E3). Si el equipo auditor asignado emite observaciones adicionales fuera de GitHub, se integrarán en esa tabla sin alterar el historial.

---

## 2. Hallazgos reales de auditoría técnica interna y su cierre verificable

Durante las revisiones internas de calidad (E1 a E4), la auditoría estadística (Puerta 3) y la puesta en marcha de GitHub Actions se identificaron **7 hallazgos técnicos** clasificados por severidad. **Todos quedaron cerrados con evidencia de commit en `main` (`0` críticos abiertos):**

| ID | Severidad | Hallazgo detectado | Acción correctiva aplicada | Evidencia (commit en `main`) | Estado |
|---|---|---|---|---|---|
| **AUD-01** | **Crítica** | Error de sintaxis YAML en `.github/workflows/ci.yml` (línea 39 sin bloque multilínea) impedía arrancar los jobs de CI (`jobs: []`). | Se convirtió el paso de Pandera a bloque `run: \|` y se limpiaron 7 imports/variables sin uso para `ruff`. | [`a6c279e`](https://github.com/NaomiAlvarez/observatorio-limon-colima/commit/a6c279e) | **Cerrado** |
| **AUD-02** | **Crítica** | Cobertura de pruebas en `src/` de **34.80 %**, por debajo del umbral obligatorio del **60 %** para el Sello TDL. | Se creó `tests/test_cobertura_modulos.py` con pruebas offline de `integracion`, `limpieza`, `exportar_pronostico`, `clima_captura` y `ejecutar_captura_diaria`, elevando cobertura a **61.51 %** (40 pruebas pasando). | [`2dd9395`](https://github.com/NaomiAlvarez/observatorio-limon-colima/commit/2dd9395) | **Cerrado** |
| **AUD-03** | **Crítica** | Contradicción entre textos antiguos de E2/E3 (ANOVA sin corregir pseudorreplicación) y la Puerta 3 de supuestos estadísticos. | Se alinearon las celdas markdown de `docs/E2/diseno_experimentos.ipynb`, `docs/E3/analisis_multivariado.ipynb`, `ENTREGA.md` y `relatoria-E3.md` con los resultados de 136 clusters y PERMANOVA. | [`6c623cf`](https://github.com/NaomiAlvarez/observatorio-limon-colima/commit/6c623cf) · [`d2676f1`](https://github.com/NaomiAlvarez/observatorio-limon-colima/commit/d2676f1) | **Cerrado** |
| **AUD-04** | **Mayor** | La corrida #11 de `.github/workflows/captura.yml` falló y omitió (`skipped`) el paso de guardar `calidad/bitacora_ejecuciones.csv`. | Se agregó `if: ${{ !cancelled() }}` al paso de guardado para persistir siempre la bitácora; validado con **4 días consecutivos exitosos** (3, 4, 5 y 6 de diciembre de 2026). | [`8b48e07`](https://github.com/NaomiAlvarez/observatorio-limon-colima/commit/8b48e07) · [`ef5327d`](https://github.com/NaomiAlvarez/observatorio-limon-colima/commit/ef5327d) | **Cerrado** |
| **AUD-05** | **Mayor** | `registrar_ejecucion()` en `src/ejecutar_captura_diaria.py` usaba argumento por defecto mutable a `BITACORA`, provocando que `pytest` escribiera filas de prueba en `calidad/bitacora_ejecuciones.csv`. | Se corrigió a `ruta_bitacora: Path \| None = None` y se restauró la bitácora limpia sin filas sintéticas. | [`ddbe595`](https://github.com/NaomiAlvarez/observatorio-limon-colima/commit/ddbe595) | **Cerrado** |
| **AUD-06** | **Menor** | `.gitignore` no excluía `.env`, `.env.*`, `*.log`, `*.tmp`, `.DS_Store` ni `Thumbs.db`. | Se agregaron las reglas faltantes en `.gitignore` y se validó con `gitleaks` (**0 secretos expuestos**). | [`ddbe595`](https://github.com/NaomiAlvarez/observatorio-limon-colima/commit/ddbe595) | **Cerrado** |
| **AUD-07** | **Menor** | Importación mediante `sys.path.insert` en `tests/test_limpieza_integracion.py` generaba advertencia de linter y editor. | Se sustituyó por importación de paquete limpia `from tablero import datos as tablero_datos`. | [`f351f61`](https://github.com/NaomiAlvarez/observatorio-limon-colima/commit/f351f61) | **Cerrado** |

---

## 3. Avance verificado de disponibilidad operativa al 7 de diciembre de 2026

Tras corregir `captura.yml` (`8b48e07`), la captura diaria automática registró **4 días consecutivos exitosos** (`2026-12-03`, `2026-12-04`, `2026-12-05` y `2026-12-06`) con **8 de 8 ejecuciones `ok`** (SNIIM y SIAP) y **0 fallos** en [`calidad/bitacora_ejecuciones.csv`](../../calidad/bitacora_ejecuciones.csv), sumando **6 días únicos con captura** en los últimos 14 días (`100 %` de éxito). El criterio de disponibilidad de 14 días diarios se mantiene honestamente en `pendiente` hasta completar los 14 días continuos.

---

## Uso de IA generativa (herramienta y para qué)

- **Naomi Alvarez:** empleó **Claude**, **ChatGPT** y **Gemini** para redactar el reporte de cierre de auditoría y tabular los hallazgos; todos los hashes de commits, ejecuciones de `bitacora_ejecuciones.csv` y el conteo de `0` issues en GitHub fueron verificados directamente sobre el repositorio el 7 de diciembre de 2026.
- **Gonzalo Fletes:** Copilot y Gemini en la revisión de calidad y bitácoras PSP del proyecto.
