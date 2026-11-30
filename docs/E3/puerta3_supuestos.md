# Puerta 3: Validación de Supuestos Estadísticos y Decisiones de Publicación
## Observatorio del Precio del Limón en Colima

- **Control de calidad:** Puerta 3 (Supuestos estadísticos previos a la publicación de resultados inferenciales)
- **Fecha de auditoría:** 29 de noviembre de 2026
- **Nivel de significancia de referencia:** $\alpha = 0.05$
- **Notebooks auditados y actualizados:**
  - `docs/E3/analisis_multivariado.ipynb` (MANOVA + PERMANOVA/PERMDISP)
  - `docs/E2/diseno_experimentos.ipynb` (ANOVA de dos vías + ART-ANOVA + errores agrupados por mes)
  - `docs/U3-E1/analisis_series_tiempo.ipynb` (Pronóstico ARIMA(2,0,0) + diagnóstico de varianza de residuos)

---

## 1. Matriz General de la Puerta 3 (Supuestos, Pruebas, Resultados y Decisiones)

| Análisis | Supuesto | Prueba | Resultado | Decisión |
|---|---|---|---|---|
| **MANOVA** (paramétrico clásico) | Normalidad multivariada | Mardia (asimetría y curtosis) y Henze-Zirkler ($n=136, p=7$) | Mardia asim.: $\chi^2 = 786.09, gl = 84, p < 0.0001$; curtosis: $z = 13.95, p < 0.0001$; Henze-Zirkler: $HZ = 2.7749, p < 0.0001$ (**rechazada**) | **EXPLORATORIO** (MANOVA clásico no se publica como inferencia confirmada; se sustituye por **PERMANOVA**: **APROBADO CON LIMITACIONES**) |
| **MANOVA** (paramétrico clásico) | Homogeneidad de matrices de covarianza | M de Box (4 estados, 4 variables dependientes) | $M = 159.61, \chi^2 = 150.84, gl = 30, p < 0.0001$ (**rechazada**); además autocorrelación temporal lag-1 en `[0.482, 0.761]` | **EXPLORATORIO** (no se justifica publicar solo por Pillai; se aplica **PERMANOVA + PERMDISP** y se documentan limitaciones) |
| **ANOVA de dos vías** (precio ~ estado × temporada) | Normalidad de residuos | Shapiro-Wilk ($n=1000$ muestra aleatoria de $3,490$) | Original: $W = 0.9514, p = 1.17 \times 10^{-17}$ (**rechazada**); `log(precio)`: $W = 0.9947, p = 0.0015$ (**sigue rechazada**) | **NO PUBLICABLE** (ANOVA clásico); sustituido por **modelo de 2 vías con errores agrupados por estado-mes** (**APROBADO CON LIMITACIONES** para estado; **EXPLORATORIO** para temporada e interacción) |
| **ANOVA de dos vías** (precio ~ estado × temporada) | Homogeneidad de varianzas e independencia | Levene (8 celdas) y Durbin-Watson | Original: Levene $F = 34.99, p = 1.70 \times 10^{-47}$, $DW = 0.0623$; `log(precio)`: Levene empeora a $F = 61.01, p = 5.14 \times 10^{-83}$ (**rechazadas**) | **NO PUBLICABLE** (ANOVA clásico); **HC3** y **Kruskal-Wallis** son insuficientes; se adopta **OLS de 2 vías con clusters por mes** (136 clusters) |
| **Pronóstico** (`ARIMA(2,0,0)`, Colima) | Estabilidad de varianza de residuos (y normalidad para IP 95 %) | ARCH-LM, Breusch-Pagan, Levene por año y Shapiro-Wilk ($n=31$) | ARCH-LM lag 2: $LM = 0.229, p = 0.892$; BP vs. ajustados: $LM = 0.023, p = 0.879$; BP vs. tiempo: $LM = 1.714, p = 0.190$; Levene 2024 vs. 2025–2026: $F = 3.710, p = 0.0639$ (DE baja de 4.12 a 1.51 \$/kg); Shapiro-Wilk: $W = 0.7898, p < 0.0001$ (**no normal**) | **APROBADO CON LIMITACIONES** (no se rechaza homocedasticidad formal al 5 %, pero sí hay caída visual de dispersión tras 2024 y no-normalidad; intervalos al 95 % son **orientativos**) |

*(Nota de referencia: el diseño factorial $2^4$ de U4-E2 y su confirmación se re-ejecutaron sin fuga en la Sección 18 de `docs/E2/diseno_experimentos.ipynb`: bajo `GroupKFold` por fecha el óptimo `B=+1` se sostuvo [RMSE `1.1077` / confirmación `1.1880 $/kg`], pero bajo **bloques cronológicos contiguos** el óptimo **CAMBIÓ** a `B=-1` [`max_depth=4`] con inversión del efecto de `B` a `+0.3738 $/kg` [$p = 1.45\times 10^{-5}$] y RMSE `6.5983` / confirmación `6.6210 ± 0.0163 $/kg`. Por cambiar el óptimo al eliminar fuga temporal, el $2^4$ se reclasifica como **EXPLORATORIO**).*

---

## 2. Auditoría Detallada — MANOVA (E3, Unidad 5)

### Supuestos evaluados e incumplidos
1. **Normalidad multivariada:** rechazada por Mardia (asimetría $b_{1,p} = 34.6802, \chi^2 = 786.09, p < 0.0001$; curtosis $b_{2,p} = 89.8580, z = 13.95, p < 0.0001$) y Henze-Zirkler ($HZ = 2.7749, p < 0.0001$). Causa: fuerte sesgo positivo en `precipitacion_mm` (ceros en secas y eventos extremos > 1,100 mm), precios con picos en 2024 y mezcla multimodal entre estados.
2. **Homogeneidad de matrices de covarianza:** rechazada por **M de Box** ($M = 159.61, \chi^2 = 150.84, gl = 30, p < 0.0001$).
3. **Independencia temporal:** las observaciones son series mensuales consecutivas con fuerte autocorrelación lag-1 en el precio (`colima`: 0.761, `guerrero`: 0.632, `sinaloa`: 0.576, `michoacan`: 0.482).

### Corrección metodológica (por qué no basta con Pillai)
Publicar el MANOVA paramétrico apoyándose únicamente en la robustez de la Traza de Pillai es insuficiente cuando fallan simultáneamente los tres supuestos. Por ello:
- El **MANOVA clásico** se reclasifica como **EXPLORATORIO** (se conserva únicamente como referencia descriptiva).
- Se implementa **PERMANOVA** (Anderson, 2001; 1,999 permutaciones sobre distancias euclidianas estandarizadas) junto con **PERMDISP** (prueba de dispersión multivariada), al no requerir normalidad multivariada ni matrices paramétricas iguales.

### Comparación de resultados (MANOVA clásico vs. PERMANOVA)

| Factor | MANOVA clásico (referencia exploratoria) | PERMANOVA (1,999 perm.) | PERMDISP (dispersión) |
|---|---|---|---|
| **`estado`** | Wilks $\Lambda = 0.0422$ ($F = 65.22$); Pillai $V = 1.5924$ ($F = 36.76, p < 0.0001$) | **$\text{pseudo-}F = 36.38, R^2 = 0.4526, p_{\text{perm}} = 0.0005$** | $F = 3.55, p = 0.0162$ (dispersión desigual: Sinaloa 1.54, Guerrero 1.46 vs. Colima 1.18, Michoacán 1.12) |
| **`temporada`** | Wilks $\Lambda = 0.3779$; Pillai $V = 0.6221$ ($F = 52.68, p < 0.0001$) | **$\text{pseudo-}F = 24.04, R^2 = 0.1521, p_{\text{perm}} = 0.0005$** | $F = 0.022, p = 0.8813$ (**dispersión homogénea**) |

- **Decisión final:**
  - **MANOVA paramétrico clásico:** **EXPLORATORIO**.
  - **PERMANOVA (alternativa no paramétrica):** **APROBADO CON LIMITACIONES** — confirma una separación fuerte del perfil multivariado por estado ($R^2 = 45.3\ \%$) y temporada ($R^2 = 15.2\ \%$), con dos limitaciones documentadas: dispersión desigual entre estados (PERMDISP $p = 0.0162$) y autocorrelación temporal entre meses consecutivos.
- **Descomposición por variables (ver Sección 7 de `docs/E3/analisis_multivariado.ipynb` y `evidencias/U5E3/permanova_por_variables.csv`):** el efecto de **`estado`** en precio solo alcanza $R^2 = 0.5982$ ($p = 0.0005$; $0.5962$ sin 6 meses parciales) y sin `n_cotizaciones` se mantiene fuerte ($R^2 = 0.3171, p = 0.0005$), mientras que el efecto de **`temporada` (`Lluvias/Secas`)** proviene del clima ($R^2 = 0.3016, p = 0.0005$) y es prácticamente nulo en el precio ($R^2 = 0.0001, p = 0.9210$). Por separado, los 12 meses calendario explican $R^2 = 0.3069$ ($p = 0.0005$) del precio centrado por estado (patrón **EXPLORATORIO** por contar solo con 2–3 observaciones por celda y autocorrelación temporal).

---

## 3. Auditoría Detallada — ANOVA de Dos Vías con Interacción (E2, Unidad 4)

### Supuestos evaluados e incumplidos ($n = 3,490$ cotizaciones diarias)
1. **Normalidad de residuos:** Shapiro-Wilk $W = 0.9514, p = 1.17 \times 10^{-17}$ (**no cumple**). Consecuencia: los valores $p$ exactos de la distribución $F$ pueden distorsionarse en las colas.
2. **Homogeneidad de varianzas:** Levene $F = 34.99, p = 1.70 \times 10^{-47}$ (**no cumple**). Consecuencia: el error cuadrático medio agrupado sesga los estadísticos $F$ y las comparaciones post hoc.
3. **Independencia de observaciones:** Durbin-Watson **$DW = 0.0623$** (autocorrelación diaria severa). Consecuencia crítica: tratar 3,490 cotizaciones diarias autocorrelacionadas como independientes genera **pseudorreplicación** e infla drásticamente los estadísticos $F$ (falsos positivos).

### Evaluación crítica de las soluciones previas
- **Transformación `log(precio)`:** **no resuelve los supuestos** — Shapiro-Wilk sigue rechazándose ($W = 0.9947, p = 0.0015$) y **Levene empeora** de $F = 34.99$ a **$F = 61.01$ ($p = 5.14 \times 10^{-83}$)**.
- **Kruskal-Wallis ($H = 1645.31$):** **no sustituye al ANOVA de dos vías** porque colapsa los factores en 8 grupos planos y **pierde la evaluación independiente de Factor A, Factor B y la interacción A × B**.
- **Errores robustos HC3:** corrigen la heterocedasticidad, pero **ignoran la autocorrelación serial diaria** ($DW = 0.0623$).

### Alternativas evaluadas que SÍ conservan A, B e Interacción A × B

| Método | `origen_estado` (A) | `temporada` (B) | Interacción `A × B` | ¿Qué corrige? |
|---|---|---|---|---|
| **ANOVA clásico** | $F = 1049.47, p < 0.0001$ | $F = 19.38, p = 1.1 \times 10^{-5}$ | $F = 30.52, p = 1.8 \times 10^{-19}$ | Nada (inválido) |
| **HC3** | $F = 1142.27, p < 0.0001$ | $F = 34.58, p < 0.0001$ | $F = 37.90, p < 0.0001$ | Solo heterocedasticidad |
| **ART-ANOVA** (Wobbrock) | $F = 1014.12, p < 0.0001$ | $F = 11.24, p = 0.0008$ | $F = 17.67, p = 2.2 \times 10^{-11}$ | No normalidad (conserva interacción), pero no autocorrelación |
| **OLS de 2 vías con errores agrupados por `estado + anio_mes` (136 clusters)** | **$\chi^2(3) = 151.39, p = 1.32 \times 10^{-32}$** | **$\chi^2(1) = 0.81, p = 0.3671$ (NO sig.)** | **$\chi^2(3) = 6.31, p = 0.0973$ (NO sig. al 5 %)** | **Heterocedasticidad + correlación serial intra-mes**, conservando A, B y A × B |

### Conclusión corregida y decisión final
Al corregir la pseudorreplicación diaria mediante **errores agrupados por estado-mes (136 clusters)**, **solo las diferencias entre estados de origen (`origen_estado`, $p = 1.32 \times 10^{-32}$) permanecen confirmadas**. El efecto principal de `temporada` ($p = 0.367$) y la interacción `origen_estado × temporada` ($p = 0.097$) **dejan de ser significativos al 5 %** (la aparente significancia en ANOVA clásico, HC3 y ART-ANOVA se debía a tratar días consecutivos como observaciones independientes).

- **ANOVA de dos vías clásico:** **NO PUBLICABLE** como prueba inferencial válida.
- **Modelo de dos vías con errores agrupados por estado-mes (método válido):**
  - Diferencia entre **estados de origen**: **APROBADO CON LIMITACIONES** ($p < 10^{-31}$).
  - Efecto de **temporada** e **interacción Estado × Temporada**: **EXPLORATORIO** (no confirmados al 5 % tras corregir autocorrelación diaria).

---

## 4. Auditoría Detallada — Estabilidad de Varianza del Pronóstico (U3-E1)

Sobre los residuos del modelo ganador **`ARIMA(2,0,0)`** ajustado a la serie mensual de Colima ($n = 31$ residuos tras omitir los 2 iniciales de AR(2)):

![Diagnóstico de estabilidad de varianza de residuos ARIMA(2,0,0)](../../evidencias/U3E1/fig10_diagnostico_varianza_pronostico.png)

### Pruebas estadísticas ejecutadas
- **ARCH-LM (heterocedasticidad condicional):** lag 1 ($LM = 0.1432, p = 0.7051$), lag 2 ($LM = 0.2292, p = 0.8917$), lag 3 ($LM = 0.2251, p = 0.9734$) → no se rechaza homocedasticidad condicional.
- **Breusch-Pagan:** contra valores ajustados ($LM = 0.0233, p = 0.8787$) y contra el tiempo ($LM = 1.7142, p = 0.1904$) → no se rechaza homocedasticidad.
- **Levene por año:** 2024 vs. 2025 vs. 2026 ($F = 1.8242, p = 0.1800$); 2024 vs. 2025–2026 ($F = 3.7101, p = 0.0639$, marginal al 10 %).
- **Cambio observado en la dispersión:** DE en 2024 = **4.12 \$/kg** (pico extremo de 11.04 \$/kg en ago–sep 2024) frente a **1.75 \$/kg** en 2025 y **1.51 \$/kg** en 2026 (2.7× menor). Con $n = 31$, la potencia estadística es limitada.
- **Normalidad de residuos (Shapiro-Wilk):** $W = 0.7898, p < 0.0001$ (**rechazada**, colas pesadas por 2024; `log-ARIMA(2,0,0)` mejora ligeramente Levene a $p = 0.1069$, pero sigue rechazando normalidad con $p = 0.0003$).

### Validez de los intervalos de predicción y decisión final
- Aunque no hay evidencia estadística formal de heterocedasticidad al 5 % (ARCH-LM, Breusch-Pagan y Levene $p > 0.05$) y los residuos carecen de autocorrelación (Ljung-Box $p = 0.644$), la **caída visual de volatilidad tras 2024** y la **falta de normalidad ($p < 0.0001$)** implican que los intervalos de predicción paramétricos al 95 % (`13.90` a `31.39` \$/kg en abril 2027) **no son cotas probabilísticas exactas**, sino **bandas orientativas** que subestiman choques extremos y sobreestiman la incertidumbre en periodos estables.
- **Decisión final (Pronóstico):** **APROBADO CON LIMITACIONES**.

---

## 5. Resumen Clasificado de Decisiones de Publicación

| Estatus | Análisis |
|---|---|
| **APROBADO** | Ninguno (todos los análisis vigentes mantienen limitaciones documentadas). |
| **APROBADO CON LIMITACIONES** | **PCA estandarizado** (U5-E3: no requiere normalidad, pero PC1 está dominada por variables anuales constantes por estado y `n_cotizaciones`, e incluye meses parciales); **PERMANOVA** por estado y temporada (sustituto no paramétrico del MANOVA; PERMDISP `estado` $p = 0.0162$ y autocorrelación temporal); **modelo lineal de 2 vías con errores agrupados por estado-mes** para efecto de `origen_estado` ($p = 1.32 \times 10^{-32}$); **pronóstico ARIMA(2,0,0)** con intervalos al 95 % presentados como orientativos. |
| **EXPLORATORIO** | **Diseño factorial $2^4$ y confirmación** (U4-E2: el óptimo `B=+1` se sostuvo en `GroupKFold` por fecha [`1.11` / `1.19 $/kg`], pero **cambió** a `B=-1` con inversión de signo [`+0.3738 $/kg`, $p = 1.45\times 10^{-5}$] y RMSE `6.60` / confirmación `6.62 $/kg` en bloques temporales contiguos); **MANOVA paramétrico clásico** (incluyendo Pillai); efecto principal de **`temporada`** e **interacción `origen_estado × temporada`** en el análisis diario de precios (dejan de ser significativos al 5 % al controlar autocorrelación diaria). |
| **NO PUBLICABLE** | **ANOVA de dos vías paramétrico clásico** como prueba inferencial confirmada sobre precios diarios (incumple normalidad, homocedasticidad e independencia); **Kruskal-Wallis** como sustituto del ANOVA de dos vías (omite la interacción). |
