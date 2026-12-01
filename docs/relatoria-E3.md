# Relatoría E3 · Observatorio del precio del limón en Colima
Equipo: Naomi Alvarez, Gonzalo Fletes · Periodo: 2026-11-27 a 2026-11-29

## 1. Qué nos propusimos
Optimizar el pipeline Bronce–Plata–Oro con 100 % de integridad (0 errores, 16 pruebas), publicar el dataset limpio de Capa Oro con CC BY 4.0, datasheet y SHA-256, y completar el análisis multivariado (Unidad 5: correlaciones, normalidad, PCA, MANOVA y mapa cliente) aplicando la Puerta 3 de supuestos.

## 2. Qué hicimos
Registro `calidad/tiempo-Naomi.csv` (525 min / 8.75 h) y `calidad/tiempo-Gonzalo.csv` (46 min / 0.77 h; total: 571 min / 9.52 h):

- **2026-11-27 · Naomi (235 min):** Benchmarking ($N=5$, 27.379 s) y optimización en `src/integracion.py`, `geoespacial.py`, `oro.py` y `pipeline.py`: **22.236 s** (−18.8 %), DE 2.357→**0.420 s** (5.61×), Oro −57.7 %, pico 10.64 MB, 0 errores, 16/16 pruebas (`09ed0ba`).
- **2026-11-27 · Gonzalo (35 min):** Exportación de 3 CSV limpios (`137` filas, `174` rutas, `599` vínculos) y `SHA256SUMS.txt` en `data/entrega-e3/`; `LICENSE-DATASET.txt` (CC BY 4.0), `datasheet.md`, `ENTREGA.md` y relatoría inicial (`a2bbc23`, `08e4b9a`).
- **2026-11-28 · Naomi (100 min) y Gonzalo (11 min, est.):** Entrega U3-E1 (series de tiempo y ARIMA(2,0,0)) en `docs/U3-E1/analisis_series_tiempo.ipynb` (`c219c9c`, `2c299a5`, `791b1a0`).
- **2026-11-29 · Naomi (70 min):** Entrega U4-E2 (DOE: $2^3$, ANOVA 2 vías, $2^4$, $2^{4-1}$ y confirmación real) en `docs/E2/diseno_experimentos.ipynb` (`04ce54a`).
- **2026-11-29 · Naomi (65 min):** Análisis multivariado U5-E3 en `docs/E3/analisis_multivariado.ipynb` ($n=136$, 7 variables, 4 estados): Mardia/Henze-Zirkler rechazan normalidad ($p<0.0001$); PCA estandarizado retiene **78.77 %** (**PC1 39.56 %**, **PC2 26.41 %**, **PC3 12.80 %**); MANOVA (Wilks $0.0422$, Pillai $1.5924$) y mapa cliente (`5a6119a`).
- **2026-11-29 · Naomi (55 min):** Puerta 3 en `docs/E3/puerta3_supuestos.md` y los 3 notebooks: **PERMANOVA** (`estado` $R^2=0.453$, `temporada` $R^2=0.152$, $p=0.0005$), 136 clusters estado-mes (`origen_estado` $p=1.3\times 10^{-32}$; `temporada` $p=0.367$; interacción $p=0.097$) y pruebas de varianza del ARIMA (`b390721`).

## 3. Qué decidimos y por qué
1. **CC BY 4.0 acotada a la compilación y entrega en GitHub:** se descartó Zenodo/Kaggle porque SNIIM y SIAP carecen de licencia reutilizable explícita (a diferencia de Open-Meteo); publicación externa pendiente de revisión jurídica.
2. **Sustituir pruebas paramétricas al fallar supuestos:** se descartó publicar MANOVA clásico solo por Pillai y ANOVA clásico/Kruskal-Wallis; se adoptaron **PERMANOVA** (1,999 permutaciones) y **OLS de 2 vías con 136 clusters estado-mes**.
3. **Estandarizar antes del PCA y conservar faltantes estructurales:** se descartó PCA sin escalar (`produccion_ton` varianza $1.54\times 10^{11}$ vs. $3.0$ en `precio_rural_kg`) e imputar con cero los 81 rezagos vacíos.

Puerta 3 de supuestos: detalle completo en [`docs/E3/puerta3_supuestos.md`](E3/puerta3_supuestos.md) (MANOVA clásico y factorial $2^4$ exploratorios; PERMANOVA, clusters estado-mes para estado, ARIMA y PCA aprobados con limitaciones; ANOVA 2 vías clásico no publicable).

## 4. Qué salió mal y cómo lo corregimos
**Defectos (`calidad/defectos-*.csv`):**
- `defectos-Naomi.csv` **#9** (2026-11-27, 10 min): pérdida de acentos rompió merge de clima → conservada normalización NFKD.
- `defectos-Naomi.csv` **#10** (2026-11-27, 5 min): clave mock en `test_optimizacion.py` no coincidía con catálogo → homologada a `'DF: Central de Abasto de Iztapalapa DF'`.
- `defectos-Gonzalo.csv` **#5** (2026-11-27, 2 min): errata «víngenes» en `ENTREGA.md` → corregida a «vínculos».
- `defectos-Gonzalo.csv` **#6** (2026-11-27, 10 min): licencia ambigua para SNIIM/SIAP → acotada en `LICENSE-DATASET.txt` y `datasheet.md`.
- `defectos-Gonzalo.csv` **#7** (2026-11-27, 5 min): `pytest` ausente en su entorno → 16 pruebas verificadas con `unittest`.
- `defectos-Gonzalo.csv` **#8** (2026-11-28, 3 min): fuga de datos al diagnosticar ARIMA en toda la serie → recalculado solo en 27 meses de entrenamiento (`2c299a5`).

**Limitaciones verificadas:**
- **(a)** En `docs/U3-E1/analisis_series_tiempo.ipynb`, sección 13 re-ejecutada completa con 0 celdas vacías y 0 discrepancias (`3ffd603`); **corregido**.
- **(b)** En `docs/E3/analisis_multivariado.ipynb`, 3 de 4 atípicos de Mahalanobis son meses parciales (`2026-11 Michoacán` 18 cot.; `2024-02` y `2026-10 Colima` 4 cot. c/u); **declarado**.
- **(c)** En E3, `produccion_ton` (+0.540) y `precio_rural_kg` (+0.349) son anuales por estado-año y `n_cotizaciones` (+0.492) depende de captura, dominando PC1 (39.56 %); **declarado**.
- **(d)** Fuga en E2 **revisada con GroupKFold y bloques temporales** (Sec. 18): en `GroupKFold` se sostuvo `B=+1` (RMSE `1.11` / conf. `1.19`), pero en bloques cronológicos **cambió** a `B=-1` (efecto `+0.3738`, RMSE `6.60` / conf. `6.62 $/kg`) → $2^4$ pasa a **EXPLORATORIO**.
- **(e)** Colima suma **33 meses** (`2024-02` a `2026-10`), 3 bajo los 36 pedidos; **declarado**.

## 5. Qué aprendimos
### Ingeniería de Datos
Medir antes de optimizar ubicó 85 % del tiempo en leer 23 `.csv.gz` del SIAP; paralelizar con PyArrow y vectorizar Haversine redujo 18.8 % el tiempo y 5.6× la varianza sin perder registros, pero omitir acentos NFKD rompe llaves.

### Análisis Estadístico
Validar supuestos cambia conclusiones: agrupar 3,490 días en 136 clusters mensuales en E2 eliminó la significancia de temporada e interacción y mantuvo solo `origen_estado` ($p=1.3\times 10^{-32}$). Mahalanobis también delató meses con captura incompleta.

### Calidad en los Sistemas de Información
Unir registros PSP (`calidad/*.csv`), Puerta 3 (`puerta3_supuestos.md`), SHA-256 y 16 pruebas permitió auditar cada cifra y frenar inferencias paramétricas sin sustento.

## 6. Evidencias
- **Commits:** `09ed0ba`, `a2bbc23`, `08e4b9a`, `c219c9c`, `2c299a5`, `791b1a0`, `04ce54a`, `5a6119a`, `b390721`.
- **Notebooks:** [`docs/U3-E1/analisis_series_tiempo.ipynb`](U3-E1/analisis_series_tiempo.ipynb) · [`docs/E2/diseno_experimentos.ipynb`](E2/diseno_experimentos.ipynb) · [`docs/E3/analisis_multivariado.ipynb`](E3/analisis_multivariado.ipynb).
- **Documentos y dataset:** [`docs/E3/ENTREGA.md`](E3/ENTREGA.md) · [`docs/E3/puerta3_supuestos.md`](E3/puerta3_supuestos.md) · [`docs/E3/datasheet.md`](E3/datasheet.md) · [`LICENSE-DATASET.txt`](../LICENSE-DATASET.txt) · `data/entrega-e3/SHA256SUMS.txt`.
- **Evidencias:** `evidencias/E3/`, `evidencias/U3E1/`, `evidencias/U4E2/`, `evidencias/U5E3/`.

## Uso de IA generativa
- **Naomi:** Claude, para la revisión de los temas del proyecto contra los requisitos del PDF; ChatGPT, para redactar prompts; Gemini, para realizar los temas del proyecto (desarrollo del análisis y la documentación). Los resultados fueron ejecutados y revisados por mí.
- **Gonzalo:** Copilot, para el apoyo en la creación, edición y corrección de código dentro del proyecto. Gemini, para la revisión, comprehensión e identificación de actividades y pruebas a realizar a través de los PDF así como también para consultas y dudas sobre los temas.
