# Diccionario de Datos y Mapeo de Transformaciones · Capa Oro

**Proyecto:** Observatorio del precio del limón en Colima  
**Complementa:** [`docs/E3/datasheet.md`](datasheet.md) (motivación, composición, usos y licencia) y [`docs/etica-datos.md`](../etica-datos.md) (limitaciones legales, `robots.txt` y auditoría PII).  
**Fecha de verificación sobre Parquet reales:** 2 de diciembre de 2026

---

## 1. Justificación técnica de las fuentes integradas

| Fuente | Institución / Proveedor | Tipo | Información aportada | Relación con el objetivo | Ventajas y limitaciones reales |
|---|---|---|---|---|---|
| **SNIIM** | Secretaría de Economía (México) | Portal web HTML (scraping ético) | Precios diarios al mayoreo (*Limón c/semilla #4 Primera*): mín, máx, frecuente, presentación, origen y central destino. | Variable objetivo del observatorio (precio al mayoreo en MXN/kg). | Ventaja: datos oficiales diarios sin costo. Limitación: HTML susceptible a cambios, traslapes entre descargas, sin licencia abierta específica declarada. |
| **SIAP / DGSIAP** | Secretaría de Agricultura (SADER) | Archivos `.csv.gz` anuales | Superficie sembrada/cosechada (ha), producción (ton), rendimiento, precio rural y valor por municipio (2003–2025). | Explica diferencias estructurales de oferta entre estados productores. | Ventaja: cobertura histórica nacional desde 2003. Limitación: publicación anual con rezago (ciclo 2026 devuelve HTTP 404 → `no_disponible`), sin licencia abierta específica. |
| **Open-Meteo** | Open-Meteo (Archive API) | API REST JSON sin llave | Temperatura media, mínima, máxima (°C) y precipitación acumulada diaria (mm) por coordenadas de 5 zonas citrícolas. | Fuente especializada agroclimática para explicar estacionalidad y perfiles PCA. | Ventaja: licencia abierta **CC BY 4.0**, sin API key, hasta 10,000 req/día no comercial. Limitación: coordenadas representativas municipales, no estaciones en huerta individual. |
| **Catálogo Geoespacial** | Propio (`src/geoespacial.py`) | Tabla en código | Coordenadas representativas de zonas productoras y centrales de abasto + distancia geodésica Haversine (km). | Permite calcular spreads de precio y distancia origen→destino. | Ventaja: cálculo vectorizado reproducible offline. Limitación: distancia geodésica aproximada, no distancia carretera ni flete real. |

---

## 2. Diccionario de datos · Tabla 1: `oro_serie_mensual_observatorio` (137 × 55)

Archivo publicado: `data/oro/oro_serie_mensual_observatorio.parquet` y `data/entrega-e3/oro_serie_mensual_observatorio_clean.csv`.

| Variable | Descripción | Tipo | Unidad / Formato | Rango / Valores observados | Nulos | Origen |
|---|---|---|---|---|---:|---|
| `anio_mes` | Primer día del mes observado | `datetime64[ns]` | `YYYY-MM-DD` | `2023-11-01` .. `2026-10-01` | 0 | SNIIM |
| `anio` | Año calendario | `int64` | Año | `2023` .. `2026` | 0 | SNIIM |
| `estado` | Estado productor normalizado (NFKD) | `str` | minúsculas sin acento | `colima`, `guerrero`, `michoacan`, `sinaloa`, `yucatan` | 0 | SNIIM |
| `precio_frec_media` | Promedio mensual del precio frecuente (corregido) | `float64` | MXN/kg | `8.40` .. `48.33` | 0 | SNIIM |
| `precio_min` | Precio mínimo mensual (corregido) | `float64` | MXN/kg | `5.00` .. `40.00` | 0 | SNIIM |
| `precio_max` | Precio máximo mensual (corregido) | `float64` | MXN/kg | `10.00` .. `55.00` | 0 | SNIIM |
| `n_cotizaciones` | Número de cotizaciones válidas en el mes | `int64` | conteo | `4` .. `46` | 0 | SNIIM |
| `n_atipicos` | Cotizaciones marcadas como atípicas (Hampel) | `int64` | conteo | `0` .. `4` | 0 | Derivada (`limpieza.py`) |
| `produccion_ton` | Producción anual estatal de limón | `float64` | toneladas (ton) | `26,238.04` .. `1,004,414.92` | 0 | SIAP |
| `valor_produccion` | Valor anual de la producción estatal | `float64` | MXN | `204.29M` .. `12,066.07M` | 0 | SIAP |
| `precio_rural_kg` | Precio medio rural derivado (`valor/produccion/1000`) | `float64` | MXN/kg | `6.30` .. `12.31` | 0 | SIAP |
| `en_siap` | Indica cruce directo con cierre SIAP del mismo año | `bool` | `True`/`False` | `True`, `False` | 0 | Derivada (`integracion.py`) |
| `anio_dato_siap` | Año efectivo del dato SIAP usado | `int64` | Año | `2023` .. `2025` | 0 | Derivada (`limpieza.py`) |
| `siap_imputado` | Bandera de imputación MAR (ciclo 2026 con 2025) | `bool` | `True`/`False` | `True`, `False` | 0 | Derivada (`limpieza.py`) |
| `temp_media_c` | Temperatura media mensual | `float64` | °C | `19.39` .. `31.52` | 0 | Open-Meteo |
| `temp_min_c` | Temperatura mínima mensual | `float64` | °C | `9.10` .. `24.30` | 0 | Open-Meteo |
| `temp_max_c` | Temperatura máxima mensual | `float64` | °C | `29.40` .. `42.90` | 0 | Open-Meteo |
| `precipitacion_mm` | Precipitación acumulada mensual | `float64` | mm | `0.00` .. `1,108.10` | 0 | Open-Meteo |
| `*_minmax` (6 cols) | Escalado Min-Max de precios, producción, valor y precio rural | `float64` | adimensional | `-0.05` .. `1.00` (0..1 en referencia; imputado puede salir levemente) | 0 | Derivada (`limpieza.py`) |
| `*_z` (6 cols) | Estandarización Z-Score de las 6 variables numéricas | `float64` | desviaciones estándar | `-1.81` .. `3.51` | 0 | Derivada (`limpieza.py`) |
| `mes`, `trimestre`, `semestre` | Jerarquía temporal | `int64` | `1..12`, `1..4`, `1..2` | completos | 0 | Derivada (`limpieza.py`) |
| `region`, `pais` | Jerarquía geográfica | `str` | texto | `occidente`, `sur`, `noroeste`, `sureste` / `mexico` | 0 | Derivada (`limpieza.py`) |
| `precio_nivel`, `precio_rango`, `produccion_nivel` | Discretización por cuantiles y ancho igual | `str` | categórico | `bajo`/`medio`/`alto` | 0 | Derivada (`limpieza.py`) |
| `precio_lag_1m`, `2m`, `3m` | Rezagos temporales de `precio_frec_media` por estado | `float64` | MXN/kg | `8.40` .. `48.33` | 5, 9, 13 | Derivada (`oro.py`) |
| `var_mensual_precio_pct` | Variación porcentual mes a mes | `float64` | % | `-47.39` .. `53.07` | 5 | Derivada (`oro.py`) |
| `var_interanual_precio_pct` | Variación porcentual interanual (12 meses) | `float64` | % | `-54.74` .. `72.55` | 49 | Derivada (`oro.py`) |
| `archivos_bronce_*`, `fecha_ingesta_*`, `sha256_bronce_*`, `registro_id_oro`, `linaje_id` (12 cols) | Metadatos de trazabilidad y hashes SHA-256 hasta Capa Bronce | `str` | ISO-8601 / hex 64 | sin nulos | 0 | Sistema (`integracion.py`, `oro.py`) |

---

## 3. Diccionario resumido · Tablas complementarias de Capa Oro

- **`oro_mercados_geoespacial` (174 × 24):** `anio_mes`, `anio`, `origen_estado`, `destino_mercado`, `destino_estado`, `precio_frec_media`, `precio_min`, `precio_max`, `n_cotizaciones`, `origen_lat`, `origen_lon`, `origen_municipio`, `destino_lat`, `destino_lon`, `destino_ciudad`, `distancia_transporte_km` (`0.22` .. `1,136.63` km, 0 nulos), `precio_rural_kg`, `spread_precio_kg`, `spread_por_1000km` (55 nulos en estas 3 columnas por rezago SIAP 2026) y 5 columnas de linaje (`0` nulos).
- **`oro_linaje_matriz` (613 × 9, 100 % completa):** `tabla_oro`, `registro_id_oro`, `clave_particion`, `capa_plata_fuente`, `fuente_bronce`, `archivo_bronce`, `sha256_bronce`, `fecha_ingesta_bronce`, `tipo_transformacion`.

---

## 4. Mapeo de transformaciones aplicadas → scripts del repositorio

| Transformación | Implementación real | Script / Módulo |
|---|---|---|
| Lectura HTML SNIIM, descompresión paralela SIAP (PyArrow) y JSON Open-Meteo | `leer_sniim`, `leer_siap`, `leer_clima` | `src/integracion.py` |
| Normalización Unicode NFKD, equivalencias de estado y filtro estricto de limón | `limpiar_texto`, `homologar_sniim`, `homologar_siap` | `src/integracion.py` |
| Control de duplicados sin borrado silencioso (`es_duplicado`) | `homologar_sniim`, `agregar_sniim_mensual` | `src/integracion.py` |
| Detección de atípicos (Hampel móvil e IQR) e incoherencias lógicas | `tratar_atipicos`, `marcar_atipicos_iqr` | `src/limpieza.py` |
| Diagnóstico MAR e imputación explícita de SIAP 2026 (`siap_imputado`) | `diagnostico_faltantes`, `imputar_faltantes` | `src/limpieza.py` |
| Normalización (Min-Max/Z-Score), discretización y reducción por correlación > 0.95 | `normalizar`, `discretizar`, `reducir` | `src/limpieza.py` |
| Puerta de Calidad Pandera (`lazy=True`) + cuarentena idempotente | `validar_archivo`, `validar_archivos` | `src/calidad.py` |
| Enriquecimiento geoespacial vectorizado (Haversine) y generación de Capa Oro + linaje | `enriquecer_mercados_geoespacial`, `construir_oro_*`, `verificar_conservacion_fechas_ingesta` | `src/geoespacial.py`, `src/oro.py` |
| Exportación de pronóstico ARIMA(2,0,0) y proyección PCA para el tablero | `exportar_pronostico`, `exportar_proyeccion_pca` | `src/exportar_pronostico.py` |

---

## Uso de IA generativa (herramienta y para qué)

- **Naomi Alvarez:** empleó **Claude**, **ChatGPT** y **Gemini** para formatear las tablas del diccionario de datos y el mapeo de transformaciones; todos los tipos, conteos de nulos y rangos numéricos fueron extraídos directamente de `data/oro/*.parquet` mediante Python el 2 de diciembre de 2026.
- **Gonzalo Fletes:** Copilot y Gemini en la creación inicial de `docs/E3/datasheet.md` y exportación de `data/entrega-e3/`.
