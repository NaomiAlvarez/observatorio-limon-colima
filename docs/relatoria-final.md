# Relatoría Final del Proyecto (E0 a E4) · Observatorio del Precio del Limón en Colima

**Equipo:** Laura Naomi Alvarez Neri y Gonzalo Fletes Vazquez  
**Periodo total:** 2 de noviembre al 4 de diciembre de 2026 (5 semanas · 5 entregas)  
**Repositorio:** <https://github.com/NaomiAlvarez/observatorio-limon-colima>

---

## 1. Historia completa del observatorio (E0 → E4)

| Etapa | Fechas | Qué construimos | Hito verificable |
|---|---|---|---|
| **E0 · Arranque** | 2–6 nov | Definición del sector (limón mexicano en Colima), entrevista, plan de recopilación, extractores SNIIM y SIAP en Capa Bronce con `_bitacora.csv` y apertura de bitácoras PSP individuales. | Tag `e0`, [`docs/E0/propuesta.md`](E0/propuesta.md), [`docs/E0/ENTREGA.md`](E0/ENTREGA.md) |
| **E1 · Datos de confianza y pronóstico** | 9–13 nov | Limpieza completa (`limpieza.py`), integración SNIIM+SIAP (`integracion.py`), Puerta de Calidad Pandera con cuarentena (`calidad.py`), sidecars SHA-256 (`metadatos.py`) y modelado de series de tiempo (`ARIMA(2,0,0)` ganador en prueba con MAPE 9.85 %). | Tag `e1`, [`docs/relatoria-E1.md`](relatoria-E1.md), `docs/U3-E1/analisis_series_tiempo.ipynb` |
| **E2 · Experimento y auditoría** | 17–23 nov | Integración de fuente especializada (**Open-Meteo** + catálogo geoespacial con distancia Haversine), Capa Oro (`oro.py`), declaración ética y `robots.txt` (`docs/etica-datos.md`) y diseño de experimentos ($2^3$, $2^4$ vs. $2^{4-1}$, ANOVA dos vías). | Tag `e2`, [`docs/relatoria-E2.md`](relatoria-E2.md), `docs/E2/diseno_experimentos.ipynb` |
| **E3 · Mapa multivariado, optimización y Sello** | 23–30 nov | PCA/MANOVA/PERMANOVA (`analisis_multivariado.ipynb`), auditoría **Puerta 3** (`puerta3_supuestos.md`) eliminando contradicciones en E2/E3, optimización del pipeline (**−18.8 %** tiempo total, **−57.7 %** Capa Oro), publicación del dataset limpio CC BY 4.0 (`data/entrega-e3/`, `datasheet.md`), Plan SQA, ISO 25010/25012 y retrospectiva PSP/DataOps. | Tag `e3`, [`docs/relatoria-E3.md`](relatoria-E3.md), [`docs/sello-tdl.md`](sello-tdl.md) |
| **E4 · Tablero, CI en verde, Demo Day y cierre** | 30 nov–4 dic | Tablero público multipágina de **6 vistas** (`tablero/app.py`) con simulador interactivo, Sankey y velocímetro de completitud; `exportar_pronostico.py`; CI en verde (**40 pruebas**, **61.51 %** cobertura, `ruff`, `gitleaks`, `pip-audit`); captura diaria resiliente; blindaje Demo Day y reporte técnico final. | Commits `2dd9395`, `ddbe595`, `4102a6a`, tag `e4`, [`docs/E4/ENTREGA.md`](E4/ENTREGA.md) |

---

## 2. Resumen cuantitativo del trabajo del equipo (datos reales PSP)

Consolidado de [`calidad/tiempo-Naomi.csv`](../calidad/tiempo-Naomi.csv), [`calidad/tiempo-Gonzalo.csv`](../calidad/tiempo-Gonzalo.csv), [`calidad/defectos-Naomi.csv`](../calidad/defectos-Naomi.csv) y [`calidad/defectos-Gonzalo.csv`](../calidad/defectos-Gonzalo.csv):

- **Esfuerzo registrado:** 41 sesiones, **2,025 min netos (33.75 h)** — Naomi: 25 sesiones (**26.98 h**); Gonzalo: 16 sesiones (**6.77 h**). La fase `ETL` concentró más de la mitad del tiempo y de los defectos inyectados.
- **Defectos gestionados:** **19 defectos registrados y cerrados** (Naomi: 10, promedio 10.5 min; Gonzalo: 9, promedio 43.0 min por 2 defectos iniciales de E0 en entorno/automatización), **0 defectos críticos abiertos**.
- **Evolución de calidad del sistema:** pasamos de 13 pruebas iniciales sin CI a **40 pruebas automatizadas** (incluyendo 6 pruebas `AppTest` de Streamlit), **61.51 %** de cobertura en `src/`, **98.56 %** de completitud en Capa Oro y **5 de 6** criterios del Sello TDL cumplidos con evidencia verificable.

---

## 3. Decisiones más importantes y qué salió mal

1. **Corregir conclusiones viejas en lugar de maquillar la estadística (Puerta 3):** al corregir la pseudorreplicación del ANOVA de E2 con 136 clusters estado-mes, la interacción estado×temporada dejó de ser significativa ($p = 0.728$). En lugar de ocultar el resultado, actualizamos los notebooks y el mensaje al cliente para mostrar que el estado manda (59.8 %) y que la estacionalidad es mensual (30.7 % exploratorio), no "Lluvias vs. Secas" (0.01 %).
2. **Saneamiento real de CI y captura diaria:** al activar `.github/workflows/ci.yml` descubrimos un error YAML en línea 39, cobertura inicial de 34.8 % y luego un fallo en `captura.yml` #11 que omitía guardar la bitácora. Corregimos los tres problemas con pruebas reales (`test_cobertura_modulos.py`, `if: ${{ !cancelled() }}`), logrando CI #13 en verde.
3. **Honestidad en el Sello TDL y en licencias:** nunca marcamos el Sello como ganado (5/6 mientras se acumulan los 14 días de captura diaria) ni declaramos permisos comerciales falsos sobre SNIIM/SIAP.

---

## 4. Reflexión individual sobre las tres materias

### Laura Naomi Alvarez Neri
- **Ingeniería de Datos:** construir el flujo Bronce → Plata → Oro me demostró que el valor real no está solo en descargar datos, sino en garantizar trazabilidad (SHA-256), cuarentena sin borrado silencioso y optimización medida (PyArrow + Haversine vectorizado) para que cualquier tercero reproduzca el resultado en segundos.
- **Análisis Estadístico para Ciencia de Datos:** la Puerta 3 cambió por completo mi forma de interpretar modelos; comprobar supuestos (Ljung-Box, clusters por estado-mes, PERMANOVA por permutaciones) evitó vender al cliente hallazgos falsos y nos obligó a comunicar la incertidumbre de forma honesta.
- **Calidad en los Sistemas de Información:** llevar bitácoras PSP, automatizar CI con cobertura ≥ 60 % y `gitleaks`, y evaluar el sistema bajo ISO/IEC 25010 y 25012 me enseñó que la confianza en un producto de datos se demuestra con métricas verificables y reconociendo con transparencia lo que aún está pendiente.

### Gonzalo Fletes Vazquez
- **Ingeniería de Datos:** Al trabajar con las capas Bronce, Plata y Oro entendí que integrar fuentes no consiste solo en unir archivos: también hay que conservar el origen de cada dato y poder repetir el proceso. La trazabilidad, las validaciones y la optimización medida hicieron que el resultado fuera más confiable y fácil de revisar.
- **Análisis Estadístico para Ciencia de Datos:** La revisión de supuestos de la Puerta 3 me mostró que un resultado inicial puede cambiar cuando se corrige la forma de agrupar o evaluar los datos. Prefiero reportar una conclusión más limitada, respaldada por la evidencia, antes que presentar como certeza un efecto que no se sostiene.
- **Calidad en los Sistemas de Información:** Registrar tiempos y defectos me ayudó a ver cuánto puede costar un problema de entorno o automatización y por qué conviene probar el flujo completo. Las pruebas, la integración continua y una documentación coherente hacen más sencillo detectar errores y entregar un proyecto que otras personas puedan reproducir.

---

## 5. Evidencias consolidadas

- Relatorías de etapa: [`docs/relatoria-E1.md`](relatoria-E1.md), [`docs/relatoria-E2.md`](relatoria-E2.md), [`docs/relatoria-E3.md`](relatoria-E3.md).
- Reporte técnico final: [`docs/E4/reporte-tecnico-final.md`](E4/reporte-tecnico-final.md).
- Paquete Demo Day: [`docs/demo/reporte-inteligencia-cliente.md`](demo/reporte-inteligencia-cliente.md), [`docs/demo/guion-pitch-7min.md`](demo/guion-pitch-7min.md), [`docs/demo/modelo-negocio.md`](demo/modelo-negocio.md), [`docs/demo/defensa-caso-negocio.md`](demo/defensa-caso-negocio.md), [`docs/demo/plan-contingencia.md`](demo/plan-contingencia.md).
- CI en verde (`main`, #13): <https://github.com/NaomiAlvarez/observatorio-limon-colima/actions/runs/46995461901>.

---

## Uso de IA generativa (herramienta y para qué)

- **Naomi Alvarez:** empleó **Claude**, **ChatGPT** y **Gemini** para integrar la cronología de etapas, sintetizar cifras PSP y redactar la relatoría final; todos los datos y enlaces fueron verificados contra los archivos y commits reales del repositorio.
- **Gonzalo Fletes:** empleó **Copilot** y **Gemini** para apoyo en desarrollo, ejecución y documentación durante el proyecto.
