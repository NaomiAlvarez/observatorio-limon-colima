# Ficha de entrega E3
## Observatorio del precio del limón en Colima

Este documento integra las dos entregas registradas bajo `E3` del proyecto:
- **Parte I — Ingeniería de Datos (E3):** Optimización del pipeline, publicación y documentación del dataset.
- **Parte II — Análisis Estadístico para la Ciencia de Datos (E3, Unidad 5):** Análisis Multivariado.

---

# Parte I — E3: Optimización, publicación y documentación del dataset

- **Etapa:** E3 — Optimización, publicación y documentación del dataset
- **Fecha de cierre:** 27 de noviembre de 2026
- **Institución:** Tecnológico Nacional de México — Campus Colima
- **Responsable de esta parte:** Integrante 2 — Dataset y documentación

## 1. Objetivo

Completar la preparación, revisión, licencia y documentación del dataset final de Capa Oro. La entrega incorpora los resultados reales de rendimiento proporcionados por el Integrante 1 y deja una versión CSV preparada para distribución académica.

## 2. Dataset final seleccionado

La tabla principal es `oro_serie_mensual_observatorio`, publicada en formato CSV limpio:

- `data/entrega-e3/oro_serie_mensual_observatorio_clean.csv`
- 137 filas y 55 columnas.
- 137 identificadores `registro_id_oro` únicos.
- 0 filas completamente duplicadas.
- 0 duplicados de `estado + anio_mes`.
- Los únicos faltantes de la tabla son rezagos o variaciones calculadas al inicio de una serie por estado.

Se incluyen las tablas complementarias derivadas del mismo Gold:

- `data/entrega-e3/oro_mercados_geoespacial_clean.csv`: 174 filas y 24 columnas.
- `data/entrega-e3/oro_linaje_matriz_clean.csv`: 599 vínculos y 9 columnas.
- `data/entrega-e3/SHA256SUMS.txt`: integridad de los CSV.

Los Parquet originales continúan disponibles en `data/oro/`.

## 3. Calidad del dataset

Se verificaron:

- **Faltantes:** variables base completas; faltantes esperados únicamente en rezagos y variaciones.
- **Duplicados:** ninguna fila duplicada ni clave mensual-estado duplicada.
- **Tipos:** fechas normalizadas como `YYYY-MM-01`, enteros y números consistentes, banderas booleanas conservadas en la fuente Parquet y convertibles desde CSV.
- **Consistencia:** estados válidos, periodos dentro de la cobertura documentada y enlaces de linaje completos.
- **Privacidad:** no se encontraron datos personales o confidenciales.

La matriz de linaje contiene 599 enlaces sin valores faltantes y conserva hashes SHA-256 de los archivos Bronce.

## 4. Licencia y distribución

Se seleccionó CC BY 4.0 para la compilación derivada. El archivo de licencia es `LICENSE-DATASET.txt`.

La revisión anterior documentó que:

- Open-Meteo declara CC BY 4.0.
- SNIIM y SIAP no exhibieron una licencia reutilizable específica.
- Por lo anterior, esta licencia cubre la compilación académica propia, pero no concede derechos que las fuentes originales no tengan.

La distribución actual está preparada dentro del repositorio. El repositorio GitHub `NaomiAlvarez/observatorio-limon-colima` es la ubicación publicada; una publicación externa de datos en Zenodo/Kaggle/Hugging Face queda como trámite pendiente sujeto a validación jurídica.

## 5. Documentación creada

| Entregable | Ruta |
|---|---|
| Dataset limpio mensual | `data/entrega-e3/oro_serie_mensual_observatorio_clean.csv` |
| Dataset geoespacial limpio | `data/entrega-e3/oro_mercados_geoespacial_clean.csv` |
| Linaje limpio | `data/entrega-e3/oro_linaje_matriz_clean.csv` |
| Manifest de hashes | `data/entrega-e3/SHA256SUMS.txt` |
| Licencia | `LICENSE-DATASET.txt` |
| Datasheet | `docs/E3/datasheet.md` |
| Ficha de entrega | `docs/E3/ENTREGA.md` |
| Puerta 3 de supuestos | `docs/E3/puerta3_supuestos.md` |
| Relatoría E3 (equipo, integrada) | `docs/relatoria-E3.md` |
| Notebook U3-E1 (Series de tiempo) | `docs/U3-E1/analisis_series_tiempo.ipynb` (`evidencias/U3E1/`) |
| Notebook U4-E2 (Diseño de experimentos) | `docs/E2/diseno_experimentos.ipynb` (`evidencias/U4E2/`) |
| Notebook U5-E3 (Análisis multivariado) | `docs/E3/analisis_multivariado.ipynb` (`evidencias/U5E3/`) |

## 6. Resultados de rendimiento E3

El integrante 1 proporcionó 5 corridas independientes para cada versión. Las métricas globales fueron:

| Métrica | Baseline | Optimizado | Resultado |
|---|---:|---:|---|
| Tiempo total medio | 27.379 s | 22.236 s | 18.8% más rápido |
| Desviación estándar | 2.357 s | 0.420 s | 82.2% más estable |
| Tiempo mínimo | 25.962 s | 22.005 s | 15.2% más rápido |
| Tiempo máximo | 32.084 s | 23.076 s | 28.1% más rápido |
| Memoria trazada pico | 10.69 MB | 10.64 MB | 0.5% menor |

La fase de generación de Capa Oro pasó de 1.3098 s a 0.5534 s, una mejora de 57.7% y un speedup de 2.37x. La integración pasó de 23.279 s a 18.9564 s.

La integridad fue idéntica:

- 137 filas Oro mensual.
- 174 rutas geoespaciales.
- 599 enlaces de linaje.
- 0 discrepancias de fechas de ingesta.
- 0 errores de ejecución.
- 16 pruebas aprobadas en la versión optimizada.

## 7. Conclusiones (Parte I)

La Capa Oro cuenta ya con una versión CSV distribuible y documentada, acompañada de la matriz de linaje y la licencia. Los vacíos restantes corresponden a rezagos temporales y no indican pérdida de variables base.

Antes de una publicación masiva o comercial falta obtener confirmación jurídica específica de SNIIM y SIAP y seleccionar un repositorio externo. Para el alcance académico actual, el repositorio permite reproducir y consultar el dataset, sus fuentes y su trazabilidad.

---

# Parte II — E3 (Unidad 5): Análisis Multivariado

- **Etapa:** E3 (Unidad 5) — Análisis Multivariado
- **Fecha:** 29 de noviembre de 2026
- **Responsable:** Naomi Alvarez (`Rama-Naomi`)
- **Dataset real utilizado:** `data/oro/oro_serie_mensual_observatorio.parquet` (4 estados principales, $n = 136$ meses, 7 variables numéricas, 0 faltantes, 0 duplicados)
- **Notebook ejecutable completo:** `docs/E3/analisis_multivariado.ipynb`
- **Evidencias (CSV + PNG):** `evidencias/U5E3/`

## 1. Variables seleccionadas ($p = 7$)

| Variable | Dimensión | Media | DE | Rango |
|---|---|---:|---:|---|
| `precio_frec_media` | Mercado (SNIIM, \$/kg) | 20.85 | 7.97 | 8.40 – 48.33 |
| `precio_rural_kg` | Producción (SIAP, \$/kg) | 8.58 | 1.74 | 6.58 – 12.31 |
| `produccion_ton` | Producción (SIAP, ton) | 371,724.84 | 392,758.74 | 26,238 – 1,004,415 |
| `n_cotizaciones` | Mercado (SNIIM, conteo) | 25.66 | 10.15 | 4 – 46 |
| `temp_media_c` | Clima (Open-Meteo, °C) | 26.36 | 2.22 | 19.39 – 31.52 |
| `temp_min_c` | Clima (Open-Meteo, °C) | 19.23 | 3.41 | 9.40 – 24.30 |
| `precipitacion_mm` | Clima (Open-Meteo, mm) | 107.55 | 151.82 | 0.00 – 1,108.10 |

Factores categóricos: `estado` (Colima, Guerrero, Michoacán, Sinaloa; se excluye Yucatán por tener solo 1 observación) y `temporada` (`Lluvias`: jun–oct; `Secas`: nov–may).

## 2. Resumen de resultados estadísticos

### A) Covarianzas y correlaciones (`fig01_heatmaps_cov_corr.png`)
- **Correlaciones positivas más fuertes:** `produccion_ton`–`n_cotizaciones` ($r = +0.874$), `temp_media_c`–`temp_min_c` ($r = +0.836$), `precio_rural_kg`–`produccion_ton` ($r = +0.575$), `produccion_ton`–`temp_media_c` ($r = +0.448$) y `temp_min_c`–`precipitacion_mm` ($r = +0.422$).
- **Correlaciones negativas:** `precio_rural_kg`–`precipitacion_mm` ($r = -0.250$), `produccion_ton`–`precipitacion_mm` ($r = -0.195$) y `precio_frec_media`–`n_cotizaciones` ($r = -0.170$).
- **Correlaciones débiles:** `precio_frec_media` frente a `temp_media_c` ($r = +0.088$) y `precipitacion_mm` ($r = +0.162$).

### B) Normalidad multivariada (`fig02_qq_mahalanobis.png`)
- **Mardia (Asimetría):** $b_{1,p} = 34.6802, \chi^2 = 786.09, gl = 84, p < 0.0001$ → **Rechaza $H_0$**.
- **Mardia (Curtosis):** $b_{2,p} = 89.8580, z = 13.95, p < 0.0001$ → **Rechaza $H_0$**.
- **Henze-Zirkler:** $HZ = 2.7749, p < 0.0001$ → **Rechaza $H_0$**.
- **Atípicos multivariados (Mahalanobis, $\chi^2_{7, 0.99} = 18.48$):** 4 observaciones reales. Solo `2024-09 Guerrero` ($D^2 = 62.12$, 16 cotizaciones, 1,108.1 mm y \$41.25/kg) corresponde a un evento extremo de lluvia y precio; los otros 3 son meses parciales o de baja captura (`2026-11 Michoacán` con 18 cotizaciones, $D^2 = 33.17$; `2026-10 Colima` con 4 cotizaciones, $D^2 = 24.44$; `2024-02 Colima` con 4 cotizaciones, $D^2 = 19.24$).
- **Efecto en análisis posteriores:** no invalida el PCA geométrico (clasificado como **APROBADO CON LIMITACIONES** por variables estructurales en PC1 y meses parciales); en MANOVA, junto con M de Box y la autocorrelación temporal, impide publicar el MANOVA clásico solo por Pillai (ver `docs/E3/puerta3_supuestos.md`).

### C) Análisis de Componentes Principales — PCA estandarizado (`fig03_scree_plot_pca.png`, `fig04_biplot_pca.png`)

| Componente | Autovalor ($\lambda$) | Varianza (%) | Acumulada (%) | Pérdida (%) | Nombre de negocio (respaldado por cargas) |
|---|---:|---:|---:|---:|---|
| **PC1** | 2.790 | **39.56 %** | 39.56 % | 60.44 % | **Escala Productiva y Dinamismo Comercial** (`produccion_ton` +0.540, `n_cotizaciones` +0.492, `temp_media_c` +0.449) |
| **PC2** | 1.863 | **26.41 %** | **65.97 %** | 34.03 % | **Régimen Pluvial y Térmico — Estacionalidad Húmeda** (`precipitacion_mm` +0.551, `temp_min_c` +0.518, `temp_media_c` +0.371) |
| **PC3** | 0.903 | **12.80 %** | **78.77 %** | **21.23 %** | **Nivel de Precio Mayorista** (`precio_frec_media` **+0.930**) |

Retener 3 componentes reduce 7 variables a 3 índices ortogonales conservando **78.77 %** de la varianza (pérdida de **21.23 %**).

### D) Análisis MANOVA (`resultados_manova.csv`)
Variables dependientes: `precio_frec_media`, `temp_media_c`, `precipitacion_mm`, `n_cotizaciones`.

| Factor | Estadístico | Valor | Num DF | Den DF | $F$ | p-valor | Decisión ($\alpha = 0.05$) |
|---|---|---:|---:|---:|---:|---:|---|
| **`estado`** | Lambda de Wilks | **0.0422** | 12 | 338.95 | 65.22 | $1.78 \times 10^{-80}$ | **Rechaza $H_0$** |
| **`estado`** | Traza de Pillai | **1.5924** | 12 | 390.00 | 36.76 | $9.03 \times 10^{-57}$ | **Rechaza $H_0$** |
| **`temporada`** | Lambda de Wilks | **0.3779** | 4 | 128.00 | 52.68 | $3.66 \times 10^{-26}$ | **Rechaza $H_0$** |
| **`temporada`** | Traza de Pillai | **0.6221** | 4 | 128.00 | 52.68 | $3.66 \times 10^{-26}$ | **Rechaza $H_0$** |

- **Por qué MANOVA ≠ múltiples ANOVA:** evalúa las 4 variables simultáneamente considerando sus correlaciones y mantiene el error Tipo I global en 5 % (4 ANOVA aislados lo inflarían a $1 - 0.95^4 = 18.55\ \%$).
- **Supuesto de covarianzas (Prueba M de Box):** $M = 159.61, \chi^2 = 150.84, gl = 30, p < 0.0001$ (rechazado), sumado a la no normalidad multivariada y autocorrelación temporal. Por rigor estadístico (Puerta 3), el **MANOVA clásico se reclasifica como EXPLORATORIO** (no se publica solo por Pillai) y se respalda con **PERMANOVA** (1,999 permutaciones: `estado` $\text{pseudo-}F = 36.38, R^2 = 0.4526, p = 0.0005$; `temporada` $\text{pseudo-}F = 24.04, R^2 = 0.1521, p = 0.0005$), clasificado como **APROBADO CON LIMITACIONES**.

---

## 4. Puerta 3: Validación de supuestos estadísticos

Se incorporó formalmente la **Puerta 3 de supuestos** antes de publicar cualquier conclusión inferencial del proyecto. El detalle completo de pruebas, alternativas metodológicas y justificaciones se documenta en [`docs/E3/puerta3_supuestos.md`](puerta3_supuestos.md).

| Análisis | Supuesto | Prueba | Resultado | Decisión |
|---|---|---|---|---|
| **MANOVA** | Normalidad multivariada | Mardia y Henze-Zirkler | Mardia $\chi^2 = 786.09, z = 13.95$; HZ = 2.7749 ($p < 0.0001$) | **EXPLORATORIO** (sustituido por **PERMANOVA**: **APROBADO CON LIMITACIONES**) |
| **MANOVA** | Homogeneidad de matrices de covarianza | M de Box | $M = 159.61, \chi^2 = 150.84, gl = 30, p < 0.0001$ | **EXPLORATORIO** (no se publica solo por Pillai; respaldado con PERMANOVA + PERMDISP) |
| **ANOVA de dos vías** | Normalidad de residuos | Shapiro-Wilk | Original: $W = 0.9514, p = 1.17 \times 10^{-17}$; `log`: $p = 0.0015$ | **NO PUBLICABLE** (clásico); sustituido por **OLS con clusters por mes** (**APROBADO CON LIMITACIONES** para estado; **EXPLORATORIO** para temporada e interacción) |
| **ANOVA de dos vías** | Homogeneidad de varianzas e independencia | Levene y Durbin-Watson | Levene $F = 34.99$ (`log`: $61.01$), $DW = 0.0623$ | **NO PUBLICABLE** (clásico); con 136 clusters por estado-mes solo `origen_estado` ($p = 1.32 \times 10^{-32}$) permanece confirmado al 5 % |
| **Pronóstico** (`ARIMA(2,0,0)`) | Estabilidad de varianza de residuos | ARCH-LM, Breusch-Pagan, Levene y Shapiro-Wilk | ARCH-LM $p = 0.892$; BP $p = 0.879$; Levene 2024 vs. 2025–26 $p = 0.0639$; Shapiro $p < 0.0001$ | **APROBADO CON LIMITACIONES** (sin heterocedasticidad formal al 5 %, pero caída visual de DE y no-normalidad; intervalos 95 % son orientativos) |
| **Factorial $2^4$ y confirmación** (E2) | Residuos y validación sin fuga | Shapiro-Wilk, Levene, DW, `GroupKFold` y bloques temporales | `GroupKFold`: sostiene `B=+1` (`1.11` / `1.19`); bloques temporales: **cambia** a `B=-1` (efecto `+0.3738`, RMSE `6.60` / `6.62 $/kg`) | **EXPLORATORIO** (el óptimo cambia y el signo de `B` se invierte al eliminar fuga temporal) |
| **PCA estandarizado** (E3) | Escala y estructura | Estandarización Z y análisis de cargas | PC1 39.56 %, PC2 26.41 %, PC3 12.80 % (acum. 78.77 %) | **APROBADO CON LIMITACIONES** (PC1 dominada por variables anuales/captura e incluye meses parciales) |

## 3. Mapa de Componentes Principales y Presentación para el Cliente

![Mapa de Componentes Principales del Observatorio del Limón](../../evidencias/U5E3/fig05_mapa_componentes_cliente.png)

### Lectura ejecutiva para el cliente
1. **El origen (estado) es el hallazgo firme:** al descomponer las variables (Sección 7 del notebook), el estado explica **59.8 %** de la variación del precio mayorista (`R² = 0.5982`, y **59.6 %** al excluir 6 meses de captura parcial), con las limitaciones declaradas de dispersión desigual y dependencia temporal entre meses consecutivos.
2. **La división Lluvias/Secas refleja clima, no precio:** `Lluvias/Secas` explica casi nada del precio (`R² = 0.0001`), pero explica **30.2 %** del clima (`precipitacion_mm`: 49.0 %, `temp_media_c`: 11.4 %). Esto coincide con E2, donde la temporada tampoco resultó significativa para el precio tras agrupar por estado-mes (`p = 0.3671`, ambos análisis exploratorios para temporada).
3. **Patrón mensual que la división binaria cancela (exploratorio):** al observar los **12 meses calendario** descontando el nivel de cada estado (`evidencias/U5E3/fig06_precio_por_mes_y_estado.png`), el mes explica **30.7 %** de la variación del precio (`R² = 0.3069`), porque hay picos tanto en febrero–abril (Secas) como en agosto–septiembre (Lluvias). Con solo 2–3 años por mes y autocorrelación entre meses consecutivos, este patrón es **exploratorio** y no una estacionalidad confirmada.
4. **Papel de `n_cotizaciones` y del mapa PCA:** aunque `n_cotizaciones` (dependiente de la captura SNIIM) explica **85.9 %** de la separación por estado, **sin `n_cotizaciones`** el efecto de estado sigue siendo fuerte (**31.7 %** en precio + clima; **59.8 %** solo en precio). En el mapa PCA, **PC1 (39.56 %)** mezcla variables anuales constantes por estado (`produccion_ton`, `precio_rural_kg`; 2026 imputado) y `n_cotizaciones`, por lo que separa sobre todo por identidad estructural; **PC2 (26.41 %)** refleja estacionalidad climática y **PC3 (12.80 %)** el nivel de precio mayorista.
5. **Toma de decisiones:** diferenciar compras por estado productor (principal fuente de variación del precio) y vigilar ventanas mensuales concretas (marzo–abril y agosto–septiembre, con cautela exploratoria) en lugar de reglas simples de Lluvias vs. Secas.
