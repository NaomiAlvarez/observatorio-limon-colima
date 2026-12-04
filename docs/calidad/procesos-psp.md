# Autoevaluación de Procesos, Retrospectiva PSP y DataOps

**Proyecto:** Observatorio del precio del limón en Colima (TRUSTED DATA LAB · TecNM Campus Colima)  
**Equipo:** Naomi Alvarez, Gonzalo Fletes  
**Fecha:** 30 de noviembre de 2026

---

## 1. Autoevaluación de madurez de procesos (MoProSoft y CMMI)

### 1.1 Evaluación bajo MoProSoft (NMX-I-059-NYCE)

MoProSoft organiza los procesos de pequeñas organizaciones de software en tres categorías: Alta Dirección, Gerencia y Operación. Nivel estimado del equipo: **Nivel 1 (Realizado) con elementos sólidos de Nivel 2 (Gestionado)** en Operación y Administración de Proyectos.

| Proceso MoProSoft | Evidencia en el repositorio | Nivel estimado | Brecha identificada |
|---|---|---:|---|
| Administración de Proyectos Específicos (APE) | Relatorías E1/E2/E3, registro de horas (`calidad/tiempo-*.csv`) y cronograma de entregas E0–E3. | Nivel 2 | Estimaciones iniciales de tiempo no se contrastaron formalmente contra esfuerzo real al inicio de E0/E1. |
| Desarrollo y Mantenimiento de Software (DMS) | Requerimientos trazables (`requerimientos.md`), diseño modular en `src/`, pruebas automatizadas (`tests/`), CI (`ci.yml`). | Nivel 2 | Falta automatizar despliegue continuo del tablero y pruebas de interfaz (UI). |
| Gestión de Configuración y Calidad | Ramas temáticas, commits convencionales, `.gitignore`, Plan SQA (`plan-sqa.md`), cuarentena y Puerta 3. | Nivel 2 | Faltaba unificar el criterio de cadencia diaria en `captura.yml` antes del 30 nov. |
| Gestión de Procesos / Recursos (Gerencia) | Operado de forma académica en equipo de 2 personas sin auditoría externa independiente. | Nivel 1 | Sin repositorio histórico multiproyecto ni línea base organizacional formal. |

### 1.2 Evaluación bajo CMMI-DEV (Capacidad / Madurez)

Nivel global honesto: **Nivel 2 (Gestionado) en áreas técnicas clave** (REQM, PP, CM, PPQA, VER), y **Nivel 1 (Inicial)** en áreas de nivel 3 (definición organizacional de procesos y gestión cuantitativa).

- **Fortalezas verificadas:** Gestión de Requerimientos (`requerimientos.md`), Gestión de Configuración (Git + tags), Aseguramiento de Calidad de Proceso y Producto (Puerta 3, Pandera, CI), Verificación (26 pruebas unitarias y re-ejecución reproducible de notebooks).
- **Brechas concretas para alcanzar Nivel 3:** (1) ejecutar al menos 14 días continuos de captura diaria para validar disponibilidad operativa; (2) estandarizar revisiones de código con plantilla formal de Pull Request; (3) institucionalizar métricas de cobertura de código y auditoría de seguridad en cada PR desde el inicio del proyecto.

---

## 2. Comparativa de modelos y estándares de calidad de procesos

| Modelo / Estándar | Enfoque principal | Escala / Estructura | Uso principal | Aplicación en este proyecto |
|---|---|---|---|---|
| **ISO 9001:2015** | Sistema de Gestión de Calidad organizacional (PHVA, satisfacción del cliente). | Certificable (requisitos transversales, sin niveles). | Empresas de cualquier sector. | Base conceptual de mejora continua y enfoque en preguntas del cliente (Demo Day). |
| **MoProSoft** | Procesos de software para PyMEs y equipos pequeños (norma mexicana NMX-I-059). | 5 niveles de capacidad (0 a 5) en 3 categorías. | PyMEs y áreas internas de TI en México. | Marco de autoevaluación principal por el tamaño del equipo (2 integrantes). |
| **ISO/IEC 15504 / 330xx (SPICE)** | Evaluación estandarizada de capacidad de procesos de software. | 6 niveles de capacidad (0 a 5) por proceso. | Auditorías y evaluación de proveedores (ej. automotriz). | Referencia conceptual para evaluar cada proceso por separado en lugar de una nota única. |
| **CMMI-DEV** | Madurez organizacional y mejora de ingeniería de sistemas/software. | 5 niveles de madurez (1 a 5) o representación continua. | Organizaciones medianas/grandes y contratos complejos. | Identificación de brechas en gestión cuantitativa y estandarización de procesos. |
| **PSP / TSP** | Disciplina personal (PSP) y de equipo autogestionado (TSP) basada en medición propia de tiempo y defectos. | Niveles PSP0–PSP3; bitácoras de tiempo, tamaño y defectos. | Desarrolladores y equipos técnicos pequeños. | **Aplicado directamente** en `calidad/tiempo-*.csv` y `calidad/defectos-*.csv`. |

---

## 3. Retrospectiva PSP (datos reales del repositorio)

Todos los valores siguientes provienen directamente de [`calidad/tiempo-naomi.csv`](../../calidad/tiempo-naomi.csv), [`calidad/tiempo-gonzalo.csv`](../../calidad/tiempo-gonzalo.csv), [`calidad/defectos-naomi.csv`](../../calidad/defectos-naomi.csv) y [`calidad/defectos-gonzalo.csv`](../../calidad/defectos-gonzalo.csv) al 30 de noviembre de 2026.

### 3.1 Esfuerzo registrado por fase

| Integrante | Sesiones | Tiempo neto | Plan | ETL | Test | Docs | Interrupciones |
|---|---:|---:|---:|---:|---:|---:|---:|
| **Naomi Alvarez** | 25 | **1,619 min (26.98 h)** | 220 min (13.6 %) | 979 min (60.5 %) | 265 min (16.4 %) | 155 min (9.6 %) | 4 |
| **Gonzalo Fletes** | 16 | **406 min (6.77 h)** | 34 min (8.4 %) | 138 min (34.0 %) | 46 min (11.3 %) | 188 min (46.3 %) | 7 |
| **Total equipo** | **41** | **2,025 min (33.75 h)** | **254 min (12.5 %)** | **1,117 min (55.2 %)** | **311 min (15.4 %)** | **343 min (16.9 %)** | **11** |

### 3.2 Defectos inyectados, removidos y tiempo de reparación

| Integrante | Defectos | Tiempo reparación | Promedio / defecto | Fase inyectado | Fase removido | Tipos principales |
|---|---:|---:|---:|---|---|---|
| **Naomi Alvarez** | 10 | 105 min | **10.5 min** | ETL (6), Plan (2), Test (2) | Test (8), ETL (2) | Datos (4), Entorno (3), Codificación (2), Configuración (1) |
| **Gonzalo Fletes** | 9 | 387 min | **43.0 min** | ETL (4), Docs (3), Test (2) | Test (6), Docs (3) | Contenido (3), Codificación (2), Automatización (1), Entorno (1), Metodología (1), Proceso (1) |
| **Total equipo** | **19** | **492 min** | **25.9 min** | **ETL (10), Docs (3), Test (4), Plan (2)** | **Test (14), Docs (3), ETL (2)** | **Datos (4), Entorno (4), Codificación (4), Contenido (3), Otros (4)** |

### 3.3 Lecciones aprendidas del ciclo PSP

1. **La fase `ETL` concentra 52.6 % de los defectos inyectados (10/19) y 55.2 % del tiempo total:** invertir en contratos Pandera y pruebas unitarias tempranas redujo el costo de reparación en E2–E3 (Naomi promedió 10.5 min/defecto; 14 de 19 defectos totales se removieron en `Test`).
2. **Los defectos de entorno y automatización sin CI son los más caros:** dos defectos tempranos de Gonzalo en E0 consumieron 360 min (73.2 % del tiempo total de reparación del equipo). La incorporación de `.github/workflows/ci.yml` y `requirements.txt` completo ataca directamente esa causa raíz.
3. **Asimetría de registro:** existe una diferencia notable en horas registradas entre integrantes (26.98 h vs. 6.77 h), lo que sugiere subregistro de sesiones cortas en etapas intermedias y refuerza la necesidad de registrar al cierre de cada bloque de trabajo.

---

## 4. DataOps y Observabilidad de Datos aplicada al Observatorio

DataOps traslada los principios de DevOps, control estadístico de procesos y manufactura esbelta al ciclo de vida completo de los datos: desde la ingesta hasta el consumo analítico y el tablero público. En un observatorio económico que depende de fuentes externas públicas (SNIIM, SIAP, Open-Meteo), el código puede estar libre de errores y, sin embargo, los datos pueden degradarse silenciosamente por cambios de formato HTML, caídas temporales o rezagos institucionales.

### 4.1 Los cinco pilares de observabilidad de datos en este proyecto

1. **Frescura (*Freshness*):** controla cuándo llegó el último lote válido. En el Observatorio se monitorea mediante [`calidad/bitacora_ejecuciones.csv`](../../calidad/bitacora_ejecuciones.csv), las bitácoras de Capa Bronce y la métrica de "última captura registrada" visible en la página *Calidad de datos* del tablero Streamlit. Al pasar `.github/workflows/captura.yml` a frecuencia diaria (`0 12 * * *`), cualquier brecha superior a 24 h queda expuesta automáticamente.
2. **Volumen (*Volume*):** verifica que el número de filas capturadas e integradas no caiga abruptamente (por ejemplo, que la serie mensual mantenga sus 137 registros base y crezca con cada nuevo mes). Las pruebas en `tests/test_oro.py` y `tests/test_limpieza_integracion.py` validan dimensiones mínimas esperadas.
3. **Esquema (*Schema*):** protege contra cambios inesperados en columnas, tipos de dato o codificación Unicode. `src/calidad.py` impone contratos **Pandera** explícitos y `src/limpieza.py` normaliza acentos (NFKD), enviando a `data/cuarentena/` todo registro que viole el contrato sin corromper Capa Plata/Oro.
4. **Distribución (*Distribution*):** detecta anomalías estadísticas o valores incoherentes en precios (por ejemplo, $P_{\min} > P_{\max}$ o precios fuera de rango plausible). Esto permitió aislar el registro anómalo del 2025-03-05 (Colima → Cd. Obregón) y mantener la completitud de Capa Oro en **98.56 %**.
5. **Linaje (*Lineage*):** garantiza trazabilidad de punta a punta desde el archivo crudo en `data/bronce/` hasta cada indicador mostrado al cliente, materializada en `data/oro/oro_linaje_matriz.parquet` (599 filas, 100 % completa) y en las referencias explícitas de `docs/E3/puerta3_supuestos.md`.

### 4.2 Ciclo DataOps implementado y próximos pasos

Actualmente el proyecto integra: **(a)** control de versiones de código, esquemas y bitácoras en Git; **(b)** pruebas automatizadas + puerta de calidad + seguridad en `.github/workflows/ci.yml`; **(c)** orquestación diaria desatendida en `.github/workflows/captura.yml` con control de concurrencia y rebase seguro; y **(d)** monitoreo cuantitativo de disponibilidad en `src/fiabilidad.py`. El siguiente paso operativo tras el Demo Day es acumular 14 días consecutivos de corridas diarias y activar alertas automáticas (GitHub Issues o notificación por correo) cuando `resultado == "error"` aparezca en `bitacora_ejecuciones.csv`.

---

## Uso de IA generativa (herramienta y para qué)

- **Naomi Alvarez:** empleó **Claude**, **ChatGPT** y **Gemini** para redactar la tabla comparativa de modelos de procesos, la sección de DataOps y la síntesis de la retrospectiva PSP; todas las cifras de sesiones, minutos, interrupciones y defectos se calcularon directamente sobre `calidad/tiempo-*.csv` y `calidad/defectos-*.csv`.
- **Gonzalo Fletes:** pendiente de confirmación.
