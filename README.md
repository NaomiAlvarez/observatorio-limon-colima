# Observatorio del precio del limón en Colima

Proyecto integrador de **Ingeniería de Datos** (Tecnológico Nacional de México, Campus Colima).
Integra el precio al mayoreo del limón (SNIIM) con la producción agrícola municipal (SIAP)
mediante una arquitectura de capas **Bronce → Plata → Oro**.

## Estado de las entregas

| Entrega | Contenido | Tag | Estado |
|---|---|---|---|
| E0 | Ingesta y capa Bronce (datos crudos con bitácora) | `e0` | Entregada |
| E1 | Limpieza y preprocesamiento, integración, Puerta de Calidad y capa Plata | `e1` | Entregada |
| E2 | Fuente especializada (geoespacial/clima), Capa Oro y Linaje Bronce-Plata-Oro | `e2` | Fase técnica completada |
| E3 | Optimización, dataset limpio, licencia, análisis estadístico (Puerta 3) y relatoría | `e3` | Entregada (actualizar tag `e3` al commit final) |
| TDL / Demo | Tablero Streamlit (6 vistas en línea), CI en verde (61.5% cov), captura diaria y Demo Day | `main` | Completado (tablero publicado; 5/6 criterios TDL) |
| E4 | Reporte técnico final, relatoría final E0–E4 y ficha oficial E4 | `e4` | Entregada ([Tablero público](https://observatorio-limon-colima-b8xpvyqt6zvwk7eag2ghms.streamlit.app/)) |

Documentación de E2:

- [Declaración de ética y privacidad](docs/etica-datos.md)
- [Ficha de entrega E2](docs/E2/ENTREGA.md)
- [Relatoría E2](docs/relatoria-E2.md)

Documentación de E3:

- [Datasheet](docs/E3/datasheet.md)
- [Ficha de entrega E3](docs/E3/ENTREGA.md)
- [Relatoría E3](docs/relatoria-E3.md)
- [Puerta 3 de supuestos estadísticos](docs/E3/puerta3_supuestos.md)
- [Licencia del dataset](LICENSE-DATASET.txt)

Documentación de Calidad, Sello TDL y Demo Day:

- [Solicitud del Sello TRUSTED DATA LAB](docs/sello-tdl.md)
- [Fiabilidad y disponibilidad (14 días)](docs/calidad/fiabilidad.md)
- [Plan SQA (IEEE 730)](docs/calidad/plan-sqa.md) · [Requerimientos verificables](docs/calidad/requerimientos.md)
- [Evaluación ISO/IEC 25010 y 25012](docs/calidad/iso-25010-25012.md)
- [Autoevaluación MoProSoft/CMMI, PSP y DataOps](docs/calidad/procesos-psp.md)
- [Demo Day: Reporte cliente](docs/demo/reporte-inteligencia-cliente.md) · [Guion 7 min](docs/demo/guion-pitch-7min.md) · [Modelo de negocio](docs/demo/modelo-negocio.md) · [Plan B](docs/demo/plan-b-demo.md) · [Defensa técnica](docs/demo/defensa-caso-negocio.md)
- [Entrega E4: Ficha oficial](docs/E4/ENTREGA.md) · [Reporte técnico final](docs/E4/reporte-tecnico-final.md) · [Relatoría final E0–E4](docs/relatoria-final.md)

Avance de la E1:

- [x] Integración y resolución de conflictos de esquema (SNIIM + SIAP)
- [x] Valores faltantes: diagnóstico del mecanismo e imputación
- [x] Atípicos y ruido (Z-Score robusto con ventana móvil, IQR)
- [x] Normalización y estandarización (Min-Max y Z-Score)
- [x] Discretización y jerarquías conceptuales
- [x] Reducción de datos (agregación y selección de variables)
- [x] Puerta de Calidad automática con cuarentena (Pandera)
- [x] Ficha técnica (`docs/E1/ENTREGA.md`) y relatoría (`docs/relatoria-E1.md`)
- [x] Cuaderno interactivo de exploración (`docs/E1/limpieza.ipynb`)

Avance de la E2:

- [x] Fuente especializada: API agroclimática Open-Meteo y georreferenciación oficial de orígenes y destinos
- [x] Distancias geodésicas de transporte (Haversine) huerta $\rightarrow$ central de abasto y spreads de precio
- [x] Linaje y trazabilidad estricta Bronce $\rightarrow$ Plata $\rightarrow$ Oro (en cada registro y en matriz de auditoría)
- [x] Conservación demostrada de fechas de ingesta y hashes SHA-256 originales sin sobreescritura
- [x] Capa Oro implementada (`oro_serie_mensual_observatorio`, `oro_mercados_geoespacial`, `oro_linaje_matriz`)
- [x] Suite de pruebas automatizada ampliada a 13 pruebas unitarias (`pytest -v`)

## Fuentes de datos

| Fuente | Qué contiene | Formato en Bronce | Granularidad |
|---|---|---|---|
| **SNIIM** (Mercados Nacionales Agrícolas) | Precios al mayoreo de *Limón c/semilla # 4 Primera*, en pesos por kilogramo calculado, con presentación, origen (estado productor) y destino (mercado) | HTML, uno por rango de fechas | Diaria, por mercado |
| **SIAP** (Cierre agrícola municipal) | Superficie sembrada y cosechada, producción, rendimiento, precio rural y valor de la producción | `cierre_AAAA.csv.gz` (2003–2025) | Anual, por municipio |
| **Open-Meteo** (API Agroclimática Geoespacial) | Temperatura media, mínima, máxima (°C) y precipitación acumulada (mm) georreferenciada por coordenadas exactas de las zonas productoras | JSON crudo por estado | Diaria, por zona citrícola |
| **Catálogo Geoespacial** | Georreferenciación oficial de huertas y mercados y cálculo geodésico de distancias de transporte (Haversine) | Catálogo en código | Por ruta origen-destino |

Cada fuente trae su `_bitacora.csv` de descarga (URL, fecha de captura, `sha256`, resultado), que se conserva para trazabilidad y auditoría de linaje.

## Arquitectura de capas

| Capa | Carpeta | Contenido |
|---|---|---|
| Bronce | `data/bronce/` | Datos tal como se descargaron (SNIIM, SIAP, Clima), sin modificar, con sidecars JSON de tamaño y SHA-256 |
| Plata | `data/plata/` | Datos homologados, limpios, reducidos y validados por Pandera con linaje |
| Cuarentena | `data/cuarentena/` | Registros rechazados, con el motivo documentado (nunca se borran en silencio) |
| Oro | `data/oro/` | Tablas analíticas (`oro_serie_mensual_observatorio`, `oro_mercados_geoespacial`) y matriz de linaje (`oro_linaje_matriz`) |

## Estructura del repositorio

```
observatorio-limon-colima/
├── data/
│   ├── bronce/
│   │   ├── sniim/            # HTML por rango de fechas + bitácora + metadata
│   │   ├── siap/             # municipal/*.csv.gz + bitácora + metadata
│   │   └── clima/            # JSON Open-Meteo por estado + bitácora + metadata
│   ├── plata/                # Parquet limpios e integrados con linaje a Bronce
│   ├── cuarentena/           # Registros rechazados con motivo e ID SHA-256
│   └── oro/                  # Tablas analíticas y matriz de linaje extremo a extremo
├── src/
│   ├── extractor.py          # orquestador de captura de las 3 fuentes
│   ├── sniim_captura.py      # extractor SNIIM
│   ├── siap_captura.py       # extractor SIAP
│   ├── clima_captura.py      # extractor API Open-Meteo (fuente especializada)
│   ├── geoespacial.py        # catálogo de coordenadas y distancias Haversine
│   ├── integracion.py        # lectura, homologación, agregación y fusión con linaje
│   ├── limpieza.py           # faltantes, atípicos, normalización, discretización, reducción
│   ├── calidad.py            # Puerta de Calidad (Pandera Plata y Oro) y cuarentena
│   ├── oro.py                # generación de Capa Oro y auditoría de linaje Bronce -> Oro
│   ├── pipeline.py           # orquesta todo el flujo Medallion (Bronce -> Plata -> Oro)
│   ├── metadatos.py          # genera sidecars SHA-256 en Bronce
│   └── verificar_duplicados.py
├── tests/
│   ├── test_calidad.py       # pruebas de esquemas Pandera y cuarentena
│   ├── test_geoespacial.py   # pruebas de geodatos y fórmula Haversine
│   ├── test_linaje.py        # pruebas de linaje estricto y conservación de fechas
│   └── test_metadatos.py     # pruebas de sidecars y hashes SHA-256
├── docs/
│   ├── E0/                   # propuesta y entrega E0
│   ├── E1/                   # ficha técnica y cuaderno E1
│   └── relatoria-E1.md       # relatoría PSP
├── pytest.ini
├── requirements.txt
└── README.md
```

## Requisitos e instalación

Python 3.10 o superior.

```powershell
pip install -r requirements.txt
```

## Cómo ejecutar el pipeline

Desde la raíz del repositorio (la carpeta que contiene `data/` y `src/`):

```powershell
python src\pipeline.py
```

El script imprime el resumen de cada paso y escribe los resultados en `data/plata/` y `data/cuarentena/`.

### Metadatos de los datos crudos

Cada archivo de datos crudos en `data/bronce/` tiene un sidecar junto al original,
con sufijo `.metadata.json` (por ejemplo, `cierre_2025.csv.gz.metadata.json`).
El hash SHA-256 se calcula sobre los bytes almacenados, incluido el archivo
comprimido. Las bitácoras, los archivos `robots.txt` guardados y `.gitkeep` no
se consideran lotes de datos. Los extractores actualizan el sidecar al guardar
una captura; para regenerarlos todos localmente y sin conexión:

```powershell
python src\metadatos.py
```

La suite unitaria (35 pruebas) también es offline y se ejecuta con:

```powershell
pytest -v
```

Para calcular las métricas de fiabilidad y disponibilidad de los últimos 14 días:

```powershell
python src\fiabilidad.py
```

## Tablero

**URL pública:** `TABLERO_PUBLICO_URL = "https://observatorio-limon-colima-b8xpvyqt6zvwk7eag2ghms.streamlit.app/"`  
👉 [Abrir Observatorio del Limón · Colima en línea](https://observatorio-limon-colima-b8xpvyqt6zvwk7eag2ghms.streamlit.app/)

El tablero público multipágina (`tablero/app.py`) cuenta con seis vistas: **Resumen**, **Precio y pronóstico**, **Mapa de perfiles (PCA)**, **Calidad de los datos**, **Sello TDL** y **Acerca de**. Lee únicamente los CSV y Parquet precalculados en `data/` y `evidencias/`.

### Regenerar pronóstico y proyección PCA

```powershell
python src\exportar_pronostico.py
```

### Ejecución local

```powershell
pip install -r requirements.txt
streamlit run tablero/app.py
```

### Publicación en Streamlit Community Cloud

1. Subir la rama (`main` o `feat/tablero`) al repositorio en GitHub.
2. Ingresar a [share.streamlit.io](https://share.streamlit.io) y hacer clic en **New app**.
3. Seleccionar este repositorio, la rama correspondiente y configurar:
   - **Main file path:** `tablero/app.py`
   - **Python version:** `3.12` (en *Advanced settings*)
4. Verificar que `requirements.txt` esté en la raíz del repositorio y hacer clic en **Deploy**.
5. Al obtener la URL pública, reemplazar el valor de `TABLERO_PUBLICO_URL` arriba.

## Integración continua y captura automática

- **CI y seguridad (`.github/workflows/ci.yml`):** se dispara en cada `push` y `pull_request` ejecutando `ruff`, `pytest --cov=src --cov-fail-under=60`, validación de calidad Pandera, `pip-audit` y `gitleaks`.
- **Captura diaria (`.github/workflows/captura.yml`):** corre diariamente a las `12:00 UTC` (y bajo demanda con `workflow_dispatch`) usando `src/ejecutar_captura_diaria.py`, registrando cada ejecución en `calidad/bitacora_ejecuciones.csv` con control de concurrencia y `git pull --rebase --autostash`.

## Pipeline de la E1

| Paso | Módulo | Qué hace |
|---|---|---|
| 1. Integración | `integracion.py` | Extrae la tabla de precios de cada HTML del SNIIM, lee los `.csv.gz` del SIAP, homologa nombres, tipos y estados, agrega el SNIIM a mes y estado, y lo une con el SIAP anual por (año, estado productor) |
| 2. Faltantes | `limpieza.py` | Diagnostica el mecanismo de los nulos e imputa con el último año publicado de cada estado, marcando cada valor imputado |
| 3. Atípicos | `limpieza.py` | Z-Score robusto (MAD) con ventana móvil sobre el precio diario; IQR informativo sobre el rendimiento del SIAP |
| 4. Normalización | `limpieza.py` | Columnas `*_minmax` y `*_z`, conservando los valores originales |
| 5. Discretización | `limpieza.py` | Niveles de precio (frecuencias iguales y anchura igual), niveles de producción y jerarquías temporal y geográfica |
| 6. Reducción | `limpieza.py` | Agregación (diario → mensual, municipal → estado-año) y eliminación de variables con correlación mayor a 0.95 |
| 7. Puerta de Calidad | `calidad.py` | Valida esquema y rangos con Pandera; los registros inválidos pasan a cuarentena con su motivo |

### Decisiones principales

- **Filtro de cultivo (SIAP):** se conservan `Limón` y `Limón real`. Se excluyen `Limonium` (flor) y `Té limón`.
- **Clave de unión:** año y estado **productor** (origen en el SNIIM). El precio queda mensual y la producción anual se repite en los 12 meses de su año.
- **Duplicados del SNIIM:** algunos HTML se traslapan en fechas. Los duplicados se **marcan** (`es_duplicado`), no se borran, y se excluyen al agregar.
- **Faltantes:** los nulos del SIAP corresponden únicamente a 2026 (rezago de publicación). El mecanismo es MAR de origen estructural, no MCAR. Se imputa con el último año publicado, porque el limón es un cultivo perenne cuya superficie y producción cambian poco entre años. Cada fila imputada lleva `siap_imputado` y `anio_dato_siap`.
- **Atípicos:** se marcan (`es_atipico`) y el valor se reemplaza por la mediana móvil en columnas `*_corr`; el valor original se conserva. Los errores lógicos (mínimo mayor que el frecuente, precios menores o iguales a cero) se marcan aparte como `precio_incoherente`.
- **Estadísticos de normalización del SIAP:** se calculan sobre filas únicas estado-año sin imputar, para no sobreponderar años repetidos en 12 meses.

## Salidas

Capa Plata (`data/plata/`):

| Archivo | Contenido |
|---|---|
| `sniim_diario_homologado.parquet` | SNIIM diario homologado, con banderas de duplicado, atípico e incoherencia |
| `siap_municipal_homologado.parquet` | SIAP municipal homologado (solo limón) |
| `integrado_sin_validar.parquet` | Integración mensual por estado, antes de imputar |
| `integrado_imputado.parquet` | Integración con los faltantes imputados |
| `integrado_transformado.parquet` | Con normalización, discretización y jerarquías |
| `integrado_reducido.parquet` | Tabla final tras la reducción de variables |
| `reporte_atipicos_sniim.csv` | Evidencia de atípicos e incoherencias detectados |
| `*_validado.parquet` | Registros que pasaron la Puerta de Calidad |

Cuarentena (`data/cuarentena/`): un CSV por fuente validada, con las columnas originales, `motivo`, `fuente`, `fecha_cuarentena` y un identificador idempotente para evitar duplicar filas al volver a ejecutar la validación.

## Puerta de Calidad

Se implementa con **Pandera** (`src/calidad.py`) y valida esquema y rangos de `sniim_diario_homologado.parquet` e `integrado_reducido.parquet`. La validación se ejecuta con `lazy=True` para reunir todos los fallos de una vez. Los registros válidos se guardan en `sniim_diario_validado.parquet` e `integrado_reducido_validado.parquet`. Las filas inválidas se conservan en `data/cuarentena/` con sus columnas originales y el motivo documentado; los registros archivados no se eliminan ni se duplican al repetir la ejecución. Se comprueba siempre que:

```
filas de entrada = filas en Plata + filas en cuarentena
```

La puerta se ejecuta al terminar `python src\pipeline.py`, o de forma independiente con `python src\calidad.py`. Las cotizaciones atípicas y duplicadas marcadas se conservan; las cotizaciones con `precio_incoherente=True` van a cuarentena. Las columnas normalizadas se validan por finitud, sin exigir el rango `[0, 1]` a columnas SIAP que pueden exceder el rango de referencia tras imputación.

## Limitaciones conocidas

- Colima aparece como estado de origen en el SNIIM solo desde febrero de 2024 y con pocas cotizaciones.
- La producción de 2026 es una aproximación (valor de 2025), marcada como imputada.
- El SNIIM cubre de noviembre de 2023 a octubre de 2026; el SIAP llega hasta 2025.

## Equipo

- Laura Naomi Alvarez Neri
- Gonzalo Fletes Vazquez 

Materia: Ingeniería de Datos. Docente: Armando Roman Gallardo Heredia.
Materia: Analisis Estadisticos para la Ciencia de Datos. Docente: Monico Joel Sanchez Velasco