# Reporte Técnico Final · Observatorio del Precio del Limón en Colima

**Proyecto integrador:** TRUSTED DATA LAB (TecNM Campus Colima)  
**Materias integradas:** Ingeniería de Datos (CMD-2602) · Análisis Estadístico para Ciencia de Datos · Calidad en los Sistemas de Información (IFC-1008)  
**Equipo:** Laura Naomi Alvarez Neri y Gonzalo Fletes Vazquez  
**Periodo:** 2 de noviembre al 4 de diciembre de 2026 · **Entrega:** E4 (`e4`)

---

## 1. Resumen ejecutivo y objetivo

El **Observatorio del Precio del Limón en Colima** es un producto de inteligencia de datos abierto, automatizado y auditable que responde tres preguntas críticas para productores, empacadoras y comercializadores de limón mexicano:

1. **¿De dónde salen los datos? (Ingeniería de Datos):** ingesta ética y automatizada de SNIIM, SIAP y Open-Meteo en una arquitectura **Medallion (Bronce → Plata → Oro)** con trazabilidad SHA-256.
2. **¿Cómo sabemos que los hallazgos son ciertos? (Análisis Estadístico):** pronóstico **ARIMA(2,0,0)** sin fuga de datos, diseño de experimentos (DOE) con errores agrupados y análisis multivariado **PCA/MANOVA/PERMANOVA** regulados por la **Puerta 3 de supuestos**.
3. **¿Por qué confiar en el sistema? (Calidad en SI):** Puerta de Calidad **Pandera** con cuarentena explícita, **98.56 %** de completitud en Capa Oro, integración continua en verde (**40 pruebas**, **61.51 %** de cobertura en `src/`, `ruff`, `pip-audit`, `gitleaks`), Plan SQA IEEE 730 y evaluación ISO/IEC 25010 y 25012.

---

## 2. Arquitectura del sistema (Medallion)

```mermaid
flowchart LR
    A["Fuentes Públicas\nSNIIM · SIAP · Open-Meteo"] -->|"captura.yml (diario)"| B["Capa Bronce\ndata/bronce/\nCrudo + SHA-256 + _bitacora.csv"]
    B -->|"integracion.py + limpieza.py"| C["Capa Plata\ndata/plata/\nNFKD · Hampel · MAR · Reducción"]
    C -->|"calidad.py (Pandera)"| D{"Puerta de Calidad"}
    D -->|"Inválidos"| Q["Cuarentena\ndata/cuarentena/\nMotivo explícito"]
    D -->|"Válidos"| E["Capa Oro\ndata/oro/\nMensual · Geo · Linaje"]
    E -->|"exportar_pronostico.py"| F["Analítica y Tablero\ntablero/app.py (6 vistas)\ndata/entrega-e3/ (CC BY 4.0)"]
```

### Inventario de capas verificadas (corrida del 2 de diciembre de 2026)

| Capa | Carpeta | Contenido real verificado |
|---|---|---|
| **Bronce** | `data/bronce/` | HTML SNIIM (nov 2023–dic 2026), 23 archivos `.csv.gz` SIAP (2003–2025), 5 JSON Open-Meteo + `_bitacora.csv` y sidecars `.metadata.json` (SHA-256). |
| **Plata** | `data/plata/` | `sniim_diario_validado.parquet` (**3,706** filas válidas de 3,707), `integrado_reducido_validado.parquet` (**137** filas válidas de 137). |
| **Cuarentena** | `data/cuarentena/` | `sniim_diario.csv` (1 rechazo en corrida actual; 3 archivados históricos por `orden_precios`) e `integrado_reducido.csv` (41 históricos archivados antes de integrar clima). |
| **Oro** | `data/oro/` | `oro_serie_mensual_observatorio.parquet` (**137 × 55**), `oro_mercados_geoespacial.parquet` (**174 × 24**), `oro_linaje_matriz.parquet` (**613 × 9**, 0 discrepancias en 274 fechas auditadas). |
| **Entrega pública** | `data/entrega-e3/` | Tres archivos `*_clean.csv` + `SHA256SUMS.txt` bajo compilación **CC BY 4.0** (`LICENSE-DATASET.txt`). |

---

## 3. Fuentes de datos, ética, licencias y PII

- **SNIIM (Secretaría de Economía):** cotizaciones diarias al mayoreo de *Limón c/semilla #4 Primera* (`src/sniim_captura.py`). Se respetó `robots.txt` (`data/bronce/sniim/_robots_20261116.txt` y `_robots_20261201.txt`) y pausas ≥ 1 s. *Limitación:* no declara una licencia abierta específica.
- **SIAP / DGSIAP (SADER):** cierres agrícolas municipales anuales (`src/siap_captura.py`). *Limitación:* rezago institucional de publicación (ciclo 2026 devuelve HTTP 404 → `no_disponible`); no declara licencia abierta específica.
- **Open-Meteo Archive API (fuente especializada):** temperatura media/mínima/máxima (°C) y precipitación diaria (mm) por coordenadas de 5 zonas citrícolas (`src/clima_captura.py`), bajo licencia **CC BY 4.0** (uso no comercial, < 10,000 req/día).
- **Catálogo geoespacial propio (`src/geoespacial.py`):** coordenadas representativas y cálculo vectorizado de distancia geodésica Haversine (km).
- **Auditoría PII (`docs/etica-datos.md`):** tras revisar las 55 columnas de Oro mensual, 24 de Oro geoespacial y 9 de Linaje, **se confirmó 0 campos PII** (solo estadísticas públicas agregadas). No se afirma anonimización falsa; el dataset carece de PII desde su origen.

---

## 4. Limpieza, integración y optimización medida

- **Limpieza e integración (`src/integracion.py`, `src/limpieza.py`):** filtro estricto de cultivo (`limon`, `limon real`), normalización Unicode NFKD, marcado de duplicados (`es_duplicado`) sin borrado silencioso, detección de atípicos con Hampel móvil e IQR, imputación MAR explícita de SIAP 2026 (`siap_imputado=True`, `anio_dato_siap=2025`), normalización Min-Max/Z-Score, discretización y reducción por correlación (> 0.95).
- **Optimización cuantitativa medida (5 corridas por fase, `docs/E3/optimizacion-antes-despues.md`):**

| Métrica | Antes (Baseline) | Después (Optimizado) | Mejora |
|---|---:|---:|---:|
| Tiempo total medio | 27.379 s | **22.236 s** | **−18.8 % (1.23×)** |
| Estabilidad ($\sigma$) | 2.357 s | **0.420 s** | **+82.2 % más estable (5.61×)** |
| Generación Capa Oro y Linaje | 1.310 s | **0.553 s** | **−57.7 % (2.37×)** |
| Memoria RAM pico (`tracemalloc`) | 10.69 MB | **10.64 MB** | −0.5 % (controlada) |
| Errores / discrepancias linaje | 0 / 0 | **0 / 0** | 100 % robustez e integridad |

*(En la validación en vivo del 2 de diciembre de 2026, `python src/pipeline.py` concluyó en **15.83 s** con 0 errores).*

---

## 5. Análisis estadísticos y Puerta 3 de supuestos

Todas las conclusiones fueron auditadas en [`docs/E3/puerta3_supuestos.md`](../E3/puerta3_supuestos.md) y alineadas en notebooks y tablero:

1. **Series de tiempo (`docs/U3-E1/analisis_series_tiempo.ipynb`, `src/exportar_pronostico.py`):**
   - Serie mensual de Colima (33 periodos, feb 2024 – oct 2026); partición temporal sin fuga (27 entrenamiento / 6 prueba).
   - Modelo ganador: **ARIMA(2,0,0)** (`MAE = $2.066/kg`, `RMSE = $2.083/kg`, `MAPE = 9.849 %`), superando a SES (`22.59 %`), Holt (`27.29 %`) y Holt-Winters (`46.95 %`). Ljung-Box aprobado ($p = 0.644$ en lag 6; $p = 0.893$ en lag 10).
   - Pronóstico nov 2026 – abr 2027: **\$21.23 a \$22.64 MXN/kg** (IC 95 % en abr 2027: **\$13.90 a \$31.39 MXN/kg**). *Puerta 3:* **Aprobado con limitaciones** (residuos no normales por Shapiro-Wilk, $n=33 < 36$; intervalos comunicados como orientativos).
2. **Diseño de experimentos (`docs/E2/diseno_experimentos.ipynb`):**
   - Factorial $2^3$, $2^4$ completo vs. $2^{4-1}$ fraccionado (resolución IV, alias documentados) y ANOVA de dos vías (`origen_estado` × `temporada`).
   - *Puerta 3:* al corregir la pseudorreplicación diaria mediante errores agrupados por estado-mes (**136 clusters**), `origen_estado` se confirma ($\chi^2(3) = 151.39$, $p = 1.32 \times 10^{-32}$), mientras que `temporada` ($p = 0.367$) y la interacción ($p = 0.728$) **no son significativas**. Se corrigieron los textos antiguos para eliminar contradicciones.
3. **Análisis multivariado (`docs/E3/analisis_multivariado.ipynb`):**
   - 7 variables estandarizadas en 136 registros (4 estados principales). Normalidad multivariada rechazada (Henze-Zirkler / Q-Q Mahalanobis), por lo que MANOVA (Wilks y Pillai) se ratificó con **PERMANOVA** (1,999 permutaciones).
   - **PCA:** PC1 (**39.56 %**: escala productiva, cotizaciones y calidez), PC2 (**26.41 %**: lluvias y temperatura nocturna), PC3 (**12.80 %**: precio mayorista, carga `+0.93`).
   - **Descomposición del efecto:** el estado productor explica **59.8 %** de la varianza del precio mayorista (Guerrero \$30.98, Colima \$22.52, Michoacán \$18.53, Sinaloa \$13.74 MXN/kg); Lluvias/Secas explica solo **0.01 %**, mientras que los 12 meses calendario explican **30.7 %** (exploratorio por 2–3 años/mes).

---

## 6. Sistema de calidad, auditoría y Sello TDL

- **Plan SQA (IEEE 730) y Requerimientos:** [`docs/calidad/plan-sqa.md`](../calidad/plan-sqa.md) y [`docs/calidad/requerimientos.md`](../calidad/requerimientos.md).
- **ISO/IEC 25010 y 25012 ([`docs/calidad/iso-25010-25012.md`](../calidad/iso-25010-25012.md)):** promedio **4.25 / 5.00** en producto y **98.56 %** de completitud en Capa Oro.
- **Integración Continua (`.github/workflows/ci.yml`):** corrida **#13 en verde (`success`)** en `main` (`ruff`, **40 pruebas** pasando incluyendo 6 `AppTest`, **61.51 %** cobertura en `src/`, Pandera, `pip-audit`, `gitleaks` con 0 secretos).
- **Fiabilidad y disponibilidad (`src/fiabilidad.py`, [`docs/calidad/fiabilidad.md`](../calidad/fiabilidad.md)):** tasa aritmética 100 % en 12 eventos recientes, pero solo 2 días únicos previos al cambio a cron diario del 30 nov → marcado honestamente como **`pendiente`** hasta acumular 14 días diarios. Además se corrigió `.github/workflows/captura.yml` (`if: ${{ !cancelled() }}`) tras la corrida #11 para persistir siempre `calidad/bitacora_ejecuciones.csv` ante fallos externos.
- **Sello TDL (`data/sello/criterios.json`, [`docs/sello-tdl.md`](../sello-tdl.md)):** **5 de 6 criterios cumplidos**; el sello no se muestra como ganado hasta completar la ventana de 14 días de captura diaria.
- **Auditoría cruzada:** plantilla y checklist listos en [`docs/E3/auditoria-cruzada.md`](../E3/auditoria-cruzada.md); actualmente hay `0` issues abiertos en GitHub.

---

## 7. Guía de reproducción y operación para terceros

Cualquier persona puede clonar, validar y operar el observatorio completo en Python 3.12+:

```powershell
git clone https://github.com/NaomiAlvarez/observatorio-limon-colima.git
cd observatorio-limon-colima
pip install -r requirements.txt

# 1. Ejecutar pipeline completo Bronce -> Plata -> Cuarentena -> Oro (~16 s, offline)
python src\pipeline.py

# 2. Exportar pronóstico ARIMA(2,0,0), métricas y proyección PCA (~2 s)
python src\exportar_pronostico.py

# 3. Validar calidad, pruebas unitarias y AppTest (40 pruebas, cobertura >= 60%)
ruff check --select E9,F63,F7,F82,F401,F841 src tests tablero
pytest --cov=src --cov-fail-under=60 -v

# 4. Calcular métricas de fiabilidad (14 días)
python src\fiabilidad.py

# 5. Lanzar el tablero público interactivo (6 vistas)
streamlit run tablero/app.py
```

---

## 8. Lecciones aprendidas

1. **Los datos sucios y los supuestos rotos se detectan con puertas automáticas, no con confianza ciega:** Pandera aisló el registro incoherente del 2025-03-05 y la Puerta 3 evitó reportar al cliente un mito falso de "Lluvias vs. Secas".
2. **La observabilidad de fallos es tan importante como el éxito:** ajustar `captura.yml` para guardar siempre la bitácora ante caídas externas evita puntos ciegos en MTBF/MTTR.
3. **Comunicar incertidumbre construye más confianza que dar un solo número:** el tablero y el reporte cliente muestran bandas al 95 %, limitaciones de 33 meses y 5/6 criterios TDL con honestidad.

---

## Uso de IA generativa (herramienta y para qué)

- **Naomi Alvarez:** empleó **Claude**, **ChatGPT** y **Gemini** para consolidar la redacción técnica, diagramas y estructura del reporte final; todas las métricas, pruebas, hashes y salidas provienen de ejecuciones verificadas en el repositorio.
- **Gonzalo Fletes:** empleó **Copilot** y **Gemini** para apoyo en desarrollo, verificación de código y documentación a lo largo del proyecto.
