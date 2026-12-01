# Reporte de Inteligencia de Mercado · Precio del Limón Mexicano en Colima

**Para:** Productores, empacadoras y comercializadores de limón mexicano en Colima  
**Elaborado por:** Equipo TRUSTED DATA LAB — Naomi Alvarez y Gonzalo Fletes (TecNM Campus Colima)  
**Fecha:** 30 de noviembre de 2026 · **Corte de datos:** enero 2024 – octubre 2026 (fuentes públicas SNIIM, SIAP y Open-Meteo)

---

## Resumen ejecutivo

El precio mayorista del limón mexicano no se comporta como un promedio único nacional ni responde simplemente a si "llueve o no llueve". El análisis auditable de **137 observaciones mensuales** en cuatro estados productores clave (Colima, Guerrero, Michoacán y Sinaloa) muestra tres hechos accionables para la toma de decisiones comerciales y de cobertura:

1. **El origen geográfico manda en el precio:** el estado productor explica **59.8 %** de la variación del precio mayorista.
2. **La estacionalidad real es mensual, no de "lluvias vs. secas":** dividir el año en dos temporadas oculta los verdaderos picos de febrero–abril y agosto–septiembre.
3. **Pronóstico estable con banda de incertidumbre explícita:** para Colima se proyecta un rango central de **\$21.23 a \$22.64 /kg** entre noviembre de 2026 y abril de 2027, con una banda de confianza orientativa al 95 % que exige planear escenarios de volatilidad.

---

## Hallazgo 1 · El estado de origen explica casi 60 % del precio mayorista

Al comparar los cuatro principales orígenes en centrales de abasto del país (SNIIM), la diferencia estructural entre estados es estadísticamente robusta tanto en ANOVA con errores agrupados por estado-mes (136 clusters, $p = 1.32 \times 10^{-32}$) como en análisis multivariado PERMANOVA (1,999 permutaciones, $p = 0.0005$):

| Estado productor | Precio mayorista promedio (\$/kg) | Posición relativa frente a Colima |
|---|---:|---|
| **Guerrero** | **\$30.98 /kg** | +\$8.46 /kg (+37.6 %) |
| **Colima** | **\$22.52 /kg** | Referencia local |
| **Michoacán** | **\$18.53 /kg** | −\$3.99 /kg (−17.7 %) |
| **Sinaloa** | **\$13.74 /kg** | −\$8.78 /kg (−39.0 %) |

*Evidencia verificada:* el factor estado explica **59.8 %** de la varianza del precio ($R^2 = 0.5982$; **59.6 %** al excluir 6 meses parciales). En el mapa multivariado PCA, las diferencias entre regiones combinan precio, estacionalidad climática y estructura productiva.

**Implicación para el cliente:** negociar precios usando un "promedio nacional" castiga al limón de Colima frente a plazas de mayor valor (como las abastecidas por Guerrero) o lo expone a competencia directa con fruta de menor cotización (Michoacán/Sinaloa). La referencia comercial debe fijarse **por origen y plaza destino**.

---

## Hallazgo 2 · "Lluvias vs. Secas" no explica el precio; el calendario mensual sí

Una creencia extendida en el sector es que el precio se divide entre temporada de lluvias y de secas. Nuestros datos refutan esa simplificación:

- La división binaria **Lluvias / Secas explica solo 0.01 % del precio** ($R^2 = 0.0001$; $p = 0.3671$ tras corregir pseudorreplicación en E2).
- ¿Por qué ocurre esto? Porque el mercado presenta **dos ventanas de repunte en mitades opuestas del año** (**febrero–abril** y **agosto–septiembre**) que se cancelan al promediar en dos bloques gruesos.
- Al desagregar por los **12 meses calendario**, el mes explica **30.7 %** de la variación del precio ($R^2 = 0.3069$).

**Nota honesta de incertidumbre:** como la serie consolidada abarca 2 a 3 años por cada mes calendario, el patrón de 12 meses se reporta como **hallazgo exploratorio** que ganará mayor precisión conforme el observatorio acumule más ciclos anuales.

**Implicación para el cliente:** las decisiones de escalonamiento de cosecha, contratos anticipados o compra de insumos no deben basarse en "lluvias vs. secas", sino en el **calendario mensual específico**, monitoreando las ventanas de transición de febrero–abril y agosto–septiembre.

---

## Hallazgo 3 · Pronóstico para Colima (nov 2026 – abr 2027) y manejo del riesgo

Se evaluaron cuatro modelos de series de tiempo sin fuga de datos sobre la partición temporal de prueba (mayo–octubre 2026). El modelo ganador fue **ARIMA(2,0,0)**:

- **Desempeño en prueba (may–oct 2026):** MAE = **\$2.07 /kg**, RMSE = **\$2.08 /kg**, MAPE = **9.85 %** — superando con claridad a Suavizamiento Exponencial Simple (22.6 %), Holt (27.3 %) y Holt-Winters (46.9 %).
- **Proyección puntual (nov 2026 – abr 2027):** entre **\$21.23 /kg** y **\$22.64 /kg**.
- **Incertidumbre explícita (intervalo orientativo al 95 %):** hacia abril de 2027 la banda abarca de **\$13.90 /kg a \$31.39 /kg** (aprobado con limitaciones en la Puerta 3 por longitud de serie histórica).

**Implicación para el cliente:** utilice la proyección central (**~\$21–\$23 /kg**) como línea base presupuestal, pero realice pruebas de estrés de flujo de efectivo con el piso de **\$13.90 /kg** (escenario bajista) y evalúe ventanas de oportunidad si el mercado se acerca al techo de **\$31.39 /kg**.

---

## Confiabilidad de los datos detrás de este reporte

- **Fuentes 100 % públicas y trazables:** SNIIM (Secretaría de Economía), SIAP (SADER) y Open-Meteo.
- **Calidad verificada:** **98.56 %** de completitud en Capa Oro; registros incoherentes (como el caso del 2025-03-05 Colima→Cd. Obregón) se aíslan automáticamente en cuarentena antes de calcular promedios o modelos.
- **Limitación transparente:** el SIAP publica cierres agrícolas anuales con rezago (ciclo 2026 aún no disponible), y la captura automática diaria comenzó el 30 de noviembre de 2026 (antes era semanal).

---

## Recomendaciones accionables

1. **Cotizar por origen y plaza:** usar la brecha Colima vs. Michoacán/Guerrero en el tablero público como insumo semanal de negociación.
2. **Planear por mes calendario:** sustituir reglas de "lluvias/secas" por alertas mensuales en febrero–abril y agosto–septiembre.
3. **Presupuestar con bandas, no con un solo número:** tomar \$21.23–\$22.64 /kg como escenario base y \$13.90 /kg como prueba de resistencia financiera.

---

## Uso de IA generativa (herramienta y para qué)

- **Naomi Alvarez:** empleó **Claude**, **ChatGPT** y **Gemini** para redactar en lenguaje de negocio los tres hallazgos y recomendaciones; cada cifra ($R^2$, precios promedio, MAE/MAPE y pronóstico ARIMA) proviene directamente de los notebooks auditados y `evidencias/U3E1/pronostico_arima_colima.csv`.
- **Gonzalo Fletes:** pendiente de confirmación.
