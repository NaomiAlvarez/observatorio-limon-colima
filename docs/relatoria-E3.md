# Relatoría E3 · Observatorio del precio del limón en Colima
Equipo: Naomi Alvarez, Gonzalo Fletes · Periodo: 2026-11-27 a 2026-11-29

## 1. Qué nos propusimos
Optimizar el rendimiento del pipeline Bronce–Plata–Oro manteniendo 100 % de integridad (0 errores y 16 pruebas aprobadas), publicar el dataset limpio de Capa Oro con licencia CC BY 4.0, datasheet y hashes SHA-256, y completar el análisis multivariado (Unidad 5: covarianzas/correlaciones, normalidad multivariada, PCA estandarizado, MANOVA y mapa para cliente) validando formalmente los supuestos estadísticos mediante la Puerta 3 antes de publicar conclusiones.

## 2. Qué hicimos
Cronología verificada con `calidad/tiempo-Naomi.csv` (525 min / 8.75 h) y `calidad/tiempo-Gonzalo.csv` (46 min / 0.77 h; total equipo: 571 min / 9.52 h):

- **2026-11-27 · Naomi (235 min / 3.92 h):** Benchmarking línea base ($N=5$, media 27.379 s, DE 2.357 s), optimización de `src/integracion.py` (PyArrow + `ThreadPoolExecutor`), `src/geoespacial.py` (Haversine vectorizado NumPy), `src/oro.py` (mapeos vectoriales) y `src/pipeline.py` (Parquet Snappy). Resultado medido: **22.236 s** (−18.8 %), DE **0.420 s** (5.61× más estable), Capa Oro de 1.310 s a 0.553 s (−57.7 %), memoria pico 10.64 MB, 0 errores, 16/16 pruebas aprobadas (`09ed0ba`).
- **2026-11-27 · Gonzalo (35 min / 0.58 h):** Revisión de duplicados, faltantes y privacidad sobre Capa Oro; exportación de 3 CSV limpios (`137` filas mensuales, `174` rutas, `599` vínculos de linaje) y `SHA256SUMS.txt` en `data/entrega-e3/`; redacción de `LICENSE-DATASET.txt` (CC BY 4.0 con acotación legal para SNIIM/SIAP), `docs/E3/datasheet.md`, `docs/E3/ENTREGA.md` y primera versión de esta relatoría (`a2bbc23`, `08e4b9a`).
- **2026-11-28 · Naomi (100 min) y Gonzalo (11 min, estimado):** Entrega U3-E1 (series de tiempo) en `docs/U3-E1/analisis_series_tiempo.ipynb` (`c219c9c`, `2c299a5`, `791b1a0`).
- **2026-11-29 · Naomi (70 min):** Entrega U4-E2 (diseño de experimentos: $2^3$, ANOVA 2 vías, $2^4$, $2^{4-1}$ y confirmación real) en `docs/E2/diseno_experimentos.ipynb` (`04ce54a`).
- **2026-11-29 · Naomi (65 min):** Análisis multivariado U5-E3 en `docs/E3/analisis_multivariado.ipynb` sobre 7 variables numéricas reales ($n=136$, 4 estados, 0 faltantes): covarianzas/correlaciones (`produccion_ton`–`n_cotizaciones` $r=0.874$, `temp_media_c`–`temp_min_c` $r=0.836$), normalidad multivariada (Mardia asim. $\chi^2=786.09$, curt. $z=13.95$, Henze-Zirkler $HZ=2.7749$, todas $p<0.0001$), PCA estandarizado (**PC1 39.56 %** *Escala Productiva y Dinamismo Comercial*, **PC2 26.41 %** *Régimen Pluvial y Térmico*, **PC3 12.80 %** *Nivel de Precio Mayorista*; acumulado 78.77 %), MANOVA (estado: Wilks $\Lambda=0.0422$, Pillai $V=1.5924$; temporada: Wilks $0.3779$, Pillai $0.6221$, $p<0.0001$) y mapa de componentes para cliente (`5a6119a`).
- **2026-11-29 · Naomi (55 min):** Puerta 3 de supuestos en `docs/E3/puerta3_supuestos.md` y celdas nuevas en los 3 notebooks: PERMANOVA/PERMDISP, ART-ANOVA y errores agrupados por estado-mes, y diagnóstico ARCH-LM/Breusch-Pagan/Levene del pronóstico (`b390721`).

## 3. Qué decidimos y por qué
1. **Licencia CC BY 4.0 acotada a la compilación y distribución en GitHub:** se descartó publicar en Zenodo/Kaggle porque SNIIM y SIAP no exhibieron licencia reutilizable explícita (a diferencia de Open-Meteo, CC BY 4.0); la publicación externa queda pendiente de validación jurídica.
2. **Sustituir inferencias paramétricas cuando fallan supuestos (Puerta 3):** se descartó publicar el MANOVA clásico apoyado solo en Pillai y el ANOVA de dos vías clásico/Kruskal-Wallis; se adoptaron **PERMANOVA** (1,999 permutaciones) y **OLS de 2 vías con 136 clusters por estado-mes** para preservar la interacción y corregir heterocedasticidad + autocorrelación diaria.
3. **Estandarizar antes del PCA y conservar faltantes estructurales del dataset:** se descartó PCA sin estandarizar (la varianza de `produccion_ton` es $1.54 \times 10^{11}$ frente a $3.0$ en `precio_rural_kg`) y se descartó imputar con ceros los 81 faltantes en rezagos/variaciones de Capa Oro.

### Puerta 3: Validación de supuestos estadísticos
| Hallazgo | Supuesto | Prueba | Resultado | Decisión |
|---|---|---|---|---|
| **MANOVA** (`estado`, `temporada`) | Normalidad multivariada, covarianzas iguales e independencia | Mardia, Henze-Zirkler, M de Box y autocorr. lag-1 | Mardia $\chi^2=786.09$, HZ $=2.7749$, Box $M=159.61$ ($p<0.0001$); autocorr. `[0.48, 0.76]` | MANOVA clásico: **EXPLORATORIO**; sustituido por **PERMANOVA** (`estado` $R^2=0.453$, `temporada` $R^2=0.152$, $p=0.0005$): **APROBADO CON LIMITACIONES** (PERMDISP `estado` $p=0.016$ y autocorr.) |
| **ANOVA 2 vías** (E2, $n=3,490$) | Normalidad, homocedasticidad e independencia | Shapiro-Wilk, Levene, Durbin-Watson (`orig` y `log`) | Orig.: SW $p=1.2\times 10^{-17}$, Lev. $F=34.99$, $DW=0.062$; `log`: SW $p=0.0015$, Lev. $F=61.01$ | ANOVA clásico y Kruskal-Wallis (sin interacción): **NO PUBLICABLE**. Con **136 clusters estado-mes**: `origen_estado` ($p=1.3\times 10^{-32}$) **APROBADO CON LIMITACIONES**; `temporada` ($p=0.367$) e interacción ($p=0.097$) **EXPLORATORIO** |
| **Pronóstico ARIMA(2,0,0)** (E1, $n=31$) | Estacionariedad, residuos sin autocorr., estabilidad de varianza y normalidad | ADF/KPSS, Ljung-Box, ARCH-LM, Breusch-Pagan, Levene y Shapiro-Wilk | ADF $p=0.014$, KPSS $p\ge 0.10$, LB lag 6 $p=0.644$; ARCH-LM $p=0.892$, BP $p=0.879$, Lev. 2024 vs. 25–26 $p=0.064$ (DE 4.12→1.51 \$/kg); SW $p<0.0001$ | **APROBADO CON LIMITACIONES** (homocedasticidad no rechazada al 5 %, pero caída visual de DE y no-normalidad; intervalos 95 % solo orientativos) |

## 4. Qué salió mal y cómo lo corregimos
**Defectos registrados en PSP (`calidad/defectos-*.csv`):**
- `defectos-Naomi.csv` **#9** (2026-11-27, 10 min): pérdida de acentos en normalización rápida rompió el merge de clima → se preservó normalización NFKD sobre el subconjunto filtrado.
- `defectos-Naomi.csv` **#10** (2026-11-27, 5 min): clave mock de mercado en `test_optimizacion.py` no coincidía con `COORDENADAS_DESTINO` → se homologó a `'DF: Central de Abasto de Iztapalapa DF'`.
- `defectos-Gonzalo.csv` **#5** (2 min), **#6** (10 min), **#7** (5 min) y **#8** (3 min): errata «víngenes» → «vínculos»; acotación legal de CC BY 4.0; ejecución de 16 pruebas con `unittest` por falta de `pytest` en su intérprete; y corrección de fuga de información en U3-E1 calculando ADF/KPSS/ACF/PACF solo sobre los 27 meses de entrenamiento (`2c299a5`).

**Limitaciones verificadas en los notebooks (pendientes / declaradas con honestidad):**
- **(a) E1 sección 13 sin salida guardada:** verificado en `docs/U3-E1/analisis_series_tiempo.ipynb`: las celdas de código 39, 40, 42, 44 y 46 tienen `outputs: []` (sus resultados están en la celda Markdown 47 y en `fig08`/`fig09`; la celda 50 de Puerta 3 sí tiene salida). **Pendiente** re-ejecutar esas celdas para guardar sus salidas.
- **(b) Atípicos de Mahalanobis en E3:** verificado en Capa Oro: solo `2024-09 Guerrero` ($D^2=62.12$, 16 cot., 1,108.1 mm, \$41.25/kg) es evento extremo de lluvia/precio; los otros 3 atípicos corresponden a **meses parciales** (`2026-11 Michoacán` con 18 cotizaciones vs. ~41 habituales; `2024-02 Colima` y `2026-10 Colima` con solo 4 cotizaciones cada uno).
- **(c) Dominio estructural en PC1 (E3):** `produccion_ton` (+0.540) y `precio_rural_kg` (+0.349) son valores anuales SIAP constantes por estado-año (2026 imputado con 2025) y `n_cotizaciones` (+0.492) depende de la captura SNIIM, lo que domina PC1 (39.56 %).
- **(d) Posible fuga temporal en E2:** `docs/E2/diseno_experimentos.ipynb` usa `KFold(n_splits=3, shuffle=True, random_state=42)` sobre cotizaciones diarias autocorrelacionadas, lo que mezcla días contiguos entre entrenamiento y prueba y puede subestimar el RMSE real (1.29–1.36 \$/kg).
- **(e) Cobertura de Colima:** la serie cuenta con **33 meses** (`2024-02` a `2026-10`), 3 meses por debajo de los 36 solicitados.

## 5. Qué aprendimos
### Ingeniería de Datos
Medir antes de optimizar reveló que 85 % del tiempo estaba en la lectura secuencial de 23 `.csv.gz` del SIAP; paralelizar con PyArrow y vectorizar Haversine redujo el tiempo 18.8 % y la varianza 5.6× sin alterar un solo registro, pero también mostró que optimizar cadenas sin cuidar acentos NFKD rompe llaves relacionales.

### Análisis Estadístico
Comprobar supuestos cambia conclusiones: en E2, tratar 3,490 días autocorrelacionados como independientes hizo parecer significativa la temporada y la interacción ($p<10^{-10}$), pero al agrupar errores en 136 clusters mensuales solo sobrevivió el efecto del estado ($p=1.3\times 10^{-32}$). Asimismo, los atípicos de Mahalanobis detectaron meses con captura incompleta y no solo choques climáticos.

### Calidad en los Sistemas de Información
Registrar tiempos y defectos en `calidad/*.csv` junto con la Puerta 3 formal (`puerta3_supuestos.md`), hashes SHA-256 y 16 pruebas unitarias permitió auditar cada cifra entre código y documentación y frenar la publicación de resultados paramétricos cuyos supuestos no se sostenían.

## 6. Evidencias
- **Commits clave:** `09ed0ba` (optimización E3), `a2bbc23` y `08e4b9a` (dataset/licencia E3), `c219c9c` y `2c299a5` (U3-E1), `04ce54a` (U4-E2), `5a6119a` (U5-E3 multivariado), `b390721` (Puerta 3).
- **Notebooks:** [`docs/U3-E1/analisis_series_tiempo.ipynb`](U3-E1/analisis_series_tiempo.ipynb) · [`docs/E2/diseno_experimentos.ipynb`](E2/diseno_experimentos.ipynb) · [`docs/E3/analisis_multivariado.ipynb`](E3/analisis_multivariado.ipynb).
- **Documentación y dataset:** [`docs/E3/ENTREGA.md`](E3/ENTREGA.md) · [`docs/E3/puerta3_supuestos.md`](E3/puerta3_supuestos.md) · [`docs/E3/datasheet.md`](E3/datasheet.md) · [`LICENSE-DATASET.txt`](../LICENSE-DATASET.txt) · `data/entrega-e3/` (`SHA256SUMS.txt`).
- **Gráficas y tablas:** `evidencias/E3/` (benchmarks y reporte), `evidencias/U3E1/` (`fig01`–`fig10`), `evidencias/U4E2/` (`fig01`–`fig05`, tablas DOE), `evidencias/U5E3/` (`fig01`–`fig05`, matrices y `resultados_manova.csv`).

## Uso de IA generativa
- **Naomi:** [ESCRIBE AQUÍ la herramienta o herramientas que usaste y para qué tarea concreta, p. ej. "Claude: revisión del repositorio contra el PDF del proyecto y redacción de prompts"].
- **Gonzalo:** pendiente de confirmación.
