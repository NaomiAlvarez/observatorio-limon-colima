# Ficha de Entrega E3 (Unidad 5) — Análisis Multivariado
## Observatorio del Precio del Limón en Colima

- **Etapa:** E3 (Unidad 5) — Análisis Multivariado
- **Fecha:** 29 de noviembre de 2026
- **Responsable:** Naomi Alvarez (`Rama-Naomi`)
- **Dataset real utilizado:** `data/oro/oro_serie_mensual_observatorio.parquet` (4 estados principales, $n = 136$ meses, 7 variables numéricas, 0 faltantes, 0 duplicados)
- **Notebook ejecutable completo:** `docs/E3/analisis_multivariado.ipynb`
- **Evidencias (CSV + PNG):** `evidencias/U5E3/`

---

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

---

## 2. Resumen de resultados estadísticos

### A) Covarianzas y correlaciones (`fig01_heatmaps_cov_corr.png`)
- **Correlaciones positivas más fuertes:** `produccion_ton`–`n_cotizaciones` ($r = +0.874$), `temp_media_c`–`temp_min_c` ($r = +0.836$), `precio_rural_kg`–`produccion_ton` ($r = +0.575$), `produccion_ton`–`temp_media_c` ($r = +0.448$) y `temp_min_c`–`precipitacion_mm` ($r = +0.422$).
- **Correlaciones negativas:** `precio_rural_kg`–`precipitacion_mm` ($r = -0.250$), `produccion_ton`–`precipitacion_mm` ($r = -0.195$) y `precio_frec_media`–`n_cotizaciones` ($r = -0.170$).
- **Correlaciones débiles:** `precio_frec_media` frente a `temp_media_c` ($r = +0.088$) y `precipitacion_mm` ($r = +0.162$).

### B) Normalidad multivariada (`fig02_qq_mahalanobis.png`)
- **Mardia (Asimetría):** $b_{1,p} = 34.6802, \chi^2 = 786.09, gl = 84, p < 0.0001$ → **Rechaza $H_0$**.
- **Mardia (Curtosis):** $b_{2,p} = 89.8580, z = 13.95, p < 0.0001$ → **Rechaza $H_0$**.
- **Henze-Zirkler:** $HZ = 2.7749, p < 0.0001$ → **Rechaza $H_0$**.
- **Atípicos multivariados (Mahalanobis, $\chi^2_{7, 0.99} = 18.48$):** 4 observaciones reales (`2024-09 Guerrero` con 1,108.1 mm y \$41.25/kg, $D^2 = 62.12$; `2026-11 Michoacán`, $D^2 = 33.17$; `2026-10 Colima`, $D^2 = 24.44$; `2024-02 Colima`, $D^2 = 19.24$).
- **Efecto en análisis posteriores:** no invalida el PCA geométrico; en MANOVA obliga a priorizar la **Traza de Pillai** por su robustez.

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
- **Supuesto de covarianzas (Prueba M de Box):** $M = 159.61, \chi^2 = 150.84, gl = 30, p < 0.0001$ (heterogeneidad presente; la Traza de Pillai confirma las diferencias con máxima robustez).

---

## 3. Mapa de Componentes Principales y Presentación para el Cliente

![Mapa de Componentes Principales del Observatorio del Limón](../../evidencias/U5E3/fig05_mapa_componentes_cliente.png)

### Lectura ejecutiva para el cliente
1. **Patrones clave:** Cada estado productor tiene un perfil propio y bien separado; el mercado del limón no es homogéneo entre regiones ni entre temporadas.
2. **Variables relacionadas:** Mayor producción estatal se traduce directamente en mayor flujo de cotizaciones en centrales de abasto ($r = 0.87$); la temporada de lluvias coincide con temperaturas nocturnas más cálidas. En contraste, el precio mayorista mensual no se explica de forma lineal por la lluvia o temperatura del mismo mes.
3. **Significado de los ejes:** El eje horizontal (**PC1, 39.6 %**) representa el **tamaño productivo y dinamismo comercial**; el eje vertical (**PC2, 26.4 %**) refleja la **estacionalidad climática (Lluvias arriba, Secas abajo)**; un tercer eje (**PC3, 12.8 %**) captura el **nivel propio del precio mayorista**.
4. **Grupos observables:** **Michoacán** lidera en escala y volumen (derecha); **Colima** ocupa una posición intermedia-alta con estabilidad térmica; **Guerrero** combina menor volumen con lluvias intensas y precios mayoristas más elevados; **Sinaloa** destaca por inviernos más frescos y precios mayoristas más bajos.
5. **Toma de decisiones:** Permite diseñar estrategias diferenciadas por origen (diversificando compras entre estados complementarios para amortiguar picos de precio) y simplificar el tablero del observatorio de 7 métricas a 3 indicadores principales sin perder casi el 80 % de la información.
