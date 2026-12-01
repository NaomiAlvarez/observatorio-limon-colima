# Fiabilidad y Disponibilidad del Sistema · Observatorio del Precio del Limón en Colima

**Proyecto:** Observatorio del precio del limón en Colima (TRUSTED DATA LAB · TecNM Campus Colima)  
**Fecha de corte:** 30 de noviembre de 2026 (23:59 UTC)  
**Ventana evaluada:** últimos 14 días (`2026-11-16 23:59:59 UTC` a `2026-11-30 23:59:59 UTC`)  
**Script reproducible:** [`src/fiabilidad.py`](../../src/fiabilidad.py) · **Pruebas:** [`tests/test_fiabilidad.py`](../../tests/test_fiabilidad.py)

---

## 1. Definición de métricas

Para evaluar la confiabilidad operativa de las capturas automáticas se calculan cuatro indicadores estándar de ingeniería de confiabilidad sobre la ventana móvil de 14 días (336 horas):

- **Tasa de éxito (%):** proporción de eventos de captura finalizados en estado exitoso (`ok` o `no_disponible` esperado por rezago oficial de publicación anual del SIAP).
- **MTBF (Mean Time Between Failures, horas):** tiempo medio entre fallos reales (`error` o `fallo`). Cuando hay $k > 0$ fallos en una ventana de $W = 336\text{ h}$, se estima como $W / k$; cuando $k = 0$, se reporta el límite inferior observado ($W = 336.0\text{ h}$).
- **MTTR (Mean Time To Repair, horas):** tiempo promedio desde la marca temporal de un evento en estado `error` hasta el siguiente evento exitoso de la misma fuente. Con $0$ fallos reales, $\text{MTTR} = 0.0\text{ h}$.
- **Disponibilidad ($A$):**

$$
A = \frac{\text{MTBF}}{\text{MTBF} + \text{MTTR}} \times 100
$$

- **Meta del Sello TRUSTED DATA LAB:** disponibilidad $A \ge 95\,\%$ sobre una ventana de al menos 14 días con capturas diarias activas.

---

## 2. Fuentes de evidencia utilizadas

El cálculo lee exclusivamente registros persistidos en el repositorio (sin valores estimados a mano):

1. [`calidad/bitacora_ejecuciones.csv`](../../calidad/bitacora_ejecuciones.csv) — bitácora unificada creada el 30 de noviembre de 2026 para registrar cada ejecución diaria (`fecha_utc, fuente, resultado, duracion_seg, mensaje_error`).
2. Bitácoras históricas de la Capa Bronce:
   - `data/bronce/sniim/_bitacora.csv`
   - `data/bronce/siap/_bitacora.csv`
   - `data/bronce/clima/_bitacora.csv`

> **Nota sobre SIAP (`no_disponible`):** El SIAP publica el cierre agrícola anual con rezago institucional; las respuestas HTTP 404 para el ciclo 2026 aún no publicado se registran como `no_disponible` y no se contabilizan como caída del extractor, mientras que errores de red, timeouts o excepciones sí se registran como `error`.

---

## 3. Resultados medidos (ventana de 14 días)

Resultados obtenidos al ejecutar `python src/fiabilidad.py` sobre los registros reales del repositorio al 30 de noviembre de 2026:

| Indicador | Valor medido | Meta Sello TDL | Interpretación |
|---|---:|---:|---|
| Eventos totales en ventana (14 días) | **12** | ≥ 14 días con captura | 10 eventos de Clima (20 nov) + 1 SNIIM + 1 SIAP (23 nov) |
| Eventos exitosos (`ok` / `no_disponible`) | **12** | — | Sin fallos de ejecución registrados |
| Fallos reales (`error`) | **0** | 0 críticos | 0 caídas en las corridas ejecutadas |
| Tasa de éxito | **100.0 %** | ≥ 95.0 % | Cumple numéricamente sobre la muestra observada |
| MTBF (límite inferior observado) | **336.0 h** | — | Sin fallos en las 336 h de la ventana |
| MTTR | **0.0 h** | — | Sin incidentes por reparar en ventana |
| Disponibilidad ($A$) | **100.0 %** | ≥ 95.0 % | **Sujeto a limitación de muestra (ver §4)** |
| Días únicos con captura en ventana | **2 días** | ≥ 7–14 días diarios | **Muestra insuficiente (`muestra_suficiente = False`)** |

*(Nota: los eventos del 16 de noviembre a las 21:29 UTC quedaron 2.5 horas antes del corte exacto `2026-11-16 23:59:59 UTC`; aun incluyéndolos, solo habría 3 días únicos en la quincena.)*

---

## 4. Limitación de muestra y veredicto honesto

Aunque la tasa de éxito y la disponibilidad aritmética alcanzan **100.0 %**, **el criterio de disponibilidad del Sello TDL se marca honestamente como PENDIENTE / NO DEMOSTRADO AÚN**, por las siguientes razones verificables:

1. **Cadencia previa semanal:** hasta el 30 de noviembre de 2026, el flujo `.github/workflows/captura.yml` estuvo configurado con cron semanal (lunes `0 12 * * 1`), por lo que en los últimos 14 días solo existieron **2 días únicos** con registro de captura (20 y 23 de noviembre).
2. **Muestra insuficiente para MTBF/MTTR reales:** con 2 días de observación y 0 fallos, el MTBF de 336 h es un límite inferior trivial y el MTTR real ante una caída de SNIIM o Open-Meteo aún no se ha medido en producción continua.
3. **Acción correctiva implementada:** el 30 de noviembre de 2026 se actualizó `.github/workflows/captura.yml` a ejecución **diaria** (`0 12 * * *`), con control de concurrencia (`concurrency`), `git pull --rebase --autostash` y registro automático en [`calidad/bitacora_ejecuciones.csv`](../../calidad/bitacora_ejecuciones.csv) mediante [`src/ejecutar_captura_diaria.py`](../../src/ejecutar_captura_diaria.py). Con 14 corridas diarias consecutivas (hasta el 14 de diciembre de 2026) podrá emitirse un veredicto concluyente.

---

## 5. Cómo reproducir el cálculo

```bash
python src/fiabilidad.py
pytest tests/test_fiabilidad.py -v
```

---

## Uso de IA generativa (herramienta y para qué)

- **Naomi Alvarez:** apoyó la redacción técnica y la estructura del script de métricas con herramientas de IA generativa (**Claude**, **ChatGPT** y **Gemini**); todas las cifras fueron verificadas ejecutando `python src/fiabilidad.py` y `pytest` sobre las bitácoras reales del repositorio.
- **Gonzalo Fletes:** pendiente de confirmación.
