# Defensa Técnica de Ingeniería de Datos y Dominio Cruzado · Demo Day

**Proyecto:** Observatorio del precio del limón en Colima (TRUSTED DATA LAB · TecNM Campus Colima)  
**Equipo:** Laura Naomi Alvarez Neri y Gonzalo Fletes Vazquez  
**Fecha de actualización:** 2 de diciembre de 2026

---

## 1. Respuesta estructurada a las 10 preguntas de Ingeniería de Datos

1. **¿De dónde provienen los datos del proyecto?**  
   De tres fuentes públicas gubernamentales y científicas sin datos personales: el **SNIIM** (Secretaría de Economía), el **SIAP/DGSIAP** (SADER) y la API histórica de **Open-Meteo**, complementadas con un catálogo geoespacial propio de coordenadas representativas de huertas y centrales de abasto (`src/geoespacial.py`).
2. **¿Qué fuentes de datos se utilizan?**  
   - **SNIIM:** cotizaciones diarias al mayoreo de *Limón c/semilla # 4 Primera* en formato HTML (`src/sniim_captura.py`).
   - **SIAP:** cierres agrícolas municipales anuales (`cierre_AAAA.csv.gz`, 2003–2025) con superficie, producción, rendimiento y precio rural (`src/siap_captura.py`).
   - **Open-Meteo Archive API:** series diarias de temperatura media, mínima, máxima (°C) y precipitación acumulada (mm) por zona citrícola (`src/clima_captura.py`).
3. **¿Por qué se seleccionaron esas fuentes?**  
   Porque responden directamente a la pregunta del cliente (*¿qué explica y qué esperar del precio del limón en Colima?*) combinando precio mayorista real (SNIIM), oferta productiva anual (SIAP) y variables climáticas que afectan la cosecha (Open-Meteo), todas de acceso abierto y costo \$0.
4. **¿Qué fuentes especializadas se integraron?**  
   La API agroclimática georreferenciada **Open-Meteo** (peticiones por latitud/longitud de 5 zonas productoras: Colima, Michoacán, Guerrero, Sinaloa y Yucatán) y el **cálculo geodésico vectorizado (Haversine)** entre origen y central de abasto (`src/geoespacial.py`, `oro_mercados_geoespacial.parquet`).
5. **¿Cómo se realiza la captura automática?**  
   Mediante GitHub Actions en `.github/workflows/captura.yml`, programado diariamente (`0 12 * * *` UTC) y con disparo manual (`workflow_dispatch`). Ejecuta `src/ejecutar_captura_diaria.py` con control de concurrencia, `git pull --rebase --autostash` y registro de cada corrida en `calidad/bitacora_ejecuciones.csv`.
6. **¿Cómo se almacenan los datos originales en la capa Bronce?**  
   En `data/bronce/{sniim,siap,clima}/` **tal como llegan** (HTML, `.csv.gz`, JSON), sin modificar. Cada lote conserva un sidecar `.metadata.json` (`src/metadatos.py`) y una fila en `_bitacora.csv` con URL, fecha UTC, tamaño en bytes, código HTTP y hash **SHA-256**.
7. **¿Qué transformaciones y reglas de limpieza se aplican en Plata?**  
   Implementadas en `src/integracion.py` y `src/limpieza.py`: filtro estricto de cultivo (`limon`, `limon real`), normalización Unicode NFKD y equivalencias de estado, marcado de duplicados por traslape (`es_duplicado`), detección de atípicos con Z-Score robusto móvil (Hampel) e IQR, imputación MAR explícita del rezago SIAP 2026 con bandera `siap_imputado=True`, normalización Min-Max/Z-Score, discretización, reducción por correlación (> 0.95) y validación con **Pandera** (`src/calidad.py`).
8. **¿Qué información se prepara y publica en Oro?**  
   Tres tablas Parquet (y copias limpias CSV en `data/entrega-e3/` con `SHA256SUMS.txt`):
   - `oro_serie_mensual_observatorio.parquet` (**137 × 55**): serie mensual por estado con precios, producción, clima, rezagos (`lag_1m..3m`), variaciones y linaje.
   - `oro_mercados_geoespacial.parquet` (**174 × 24**): rutas origen→mercado con distancia Haversine (km) y spread de precio.
   - `oro_linaje_matriz.parquet` (**613 × 9**): trazabilidad auditable Bronce → Plata → Oro.
9. **¿Cómo se garantiza la calidad de los datos?**  
   Con tres puertas automáticas: (1) **Puerta Pandera** (`src/calidad.py`) que envía registros inválidos a `data/cuarentena/` con motivo explícito y verifica conservación (`entrada = Plata + cuarentena`); (2) **CI en GitHub Actions** (`.github/workflows/ci.yml`) con `ruff`, `pytest --cov=src --cov-fail-under=60`, `pip-audit` y `gitleaks` (corrida #12 en verde); y (3) **Puerta 3 estadística** (`docs/E3/puerta3_supuestos.md`).
10. **¿Cómo se puede comprobar que el pipeline funciona?**  
    Ejecutando `python src/pipeline.py` (corrida verificada el 2 dic 2026: **15.83 s**, 0 errores, 3,706/3,707 SNIIM válidos + 1 cuarentena, 137/137 Oro válidos, 613 vínculos de linaje, 0 discrepancias), `pytest -v` (**40 pruebas**, cobertura **61.51 %**) y verificando la corrida **#12 en verde** en GitHub Actions.

---

## 2. Diagrama del flujo de datos (Arquitectura Medallion)

```mermaid
flowchart LR
    subgraph Fuentes["Fuentes Públicas"]
        F1["SNIIM (HTML diario)"]
        F2["SIAP (CSV.gz anual)"]
        F3["Open-Meteo (JSON clima)"]
    end

    subgraph Bronce["Capa Bronce (data/bronce/)"]
        B1["Archivos crudos inmutables\n+ _bitacora.csv + .metadata.json (SHA-256)"]
    end

    subgraph Plata["Capa Plata (data/plata/)"]
        P1["integracion.py + limpieza.py\n(NFKD, Hampel, MAR, reducción)"]
        P2["Puerta de Calidad Pandera\n(calidad.py)"]
        Q1["Cuarentena (data/cuarentena/)\nRegistros rechazados con motivo"]
    end

    subgraph Oro["Capa Oro (data/oro/ + data/pronostico/)"]
        O1["oro_serie_mensual (137x55)\noro_mercados_geo (174x24)\noro_linaje_matriz (613x9)"]
        O2["exportar_pronostico.py\nARIMA(2,0,0) + PCA"]
    end

    subgraph Consumo["Consumo Público"]
        T1["Tablero Streamlit (6 vistas)\ntablero/app.py"]
        D1["Dataset limpio CC BY 4.0\ndata/entrega-e3/"]
    end

    F1 & F2 & F3 -->|"captura.yml (diario)"| B1
    B1 --> P1 --> P2
    P2 -->|"Válidos"| O1
    P2 -->|"Rechazados"| Q1
    O1 --> O2 --> T1
    O1 --> D1
```

---

## 3. Preguntas y respuestas rápidas para el jurado

| Pregunta del jurado | Respuesta breve y verificable | Evidencia en el repo |
|---|---|---|
| **¿Por qué eligieron esas fuentes?** | SNIIM da el precio mayorista diario real, SIAP aporta volumen de oferta y Open-Meteo da clima georreferenciado; son oficiales, reproducibles y de costo \$0. | `docs/E3/datasheet.md`, `docs/etica-datos.md` |
| **¿Cómo saben que los datos son confiables?** | Cada registro cruza contratos Pandera (`calidad.py`), la Capa Oro tiene **98.56 %** de completitud y `oro_linaje_matriz` audita 274 fechas de ingesta con 0 discrepancias. | `src/calidad.py`, `docs/calidad/iso-25010-25012.md` |
| **¿Qué pasa cuando una API deja de funcionar?** | El extractor captura la excepción, registra `error` o `no_disponible` en bitácora sin sobrescribir Bronce, y el pipeline sigue operando con el último lote válido. | `src/clima_captura.py`, `src/ejecutar_captura_diaria.py` |
| **¿Cómo evitan duplicados?** | En SNIIM los traslapes de fechas se marcan con `es_duplicado` sobre `(fecha, presentacion, origen_estado, destino_mercado)` sin borrarlos, y se excluyen al agregar a mensual. | `src/integracion.py` (líneas 192–195, 358) |
| **¿Qué sucede cuando un registro no pasa la validación?** | Nunca se borra en silencio: se archiva de forma idempotente en `data/cuarentena/` con su `motivo` y `fecha_cuarentena` (ej. el registro 2025-03-05 con `orden_precios`). | `src/calidad.py`, `data/cuarentena/sniim_diario.csv` |
| **¿Cómo saben que los datos llegaron correctamente a Oro?** | Pandera valida también `oro_serie_mensual` (137/137), `verificar_conservacion_fechas_ingesta` comprueba 0 discrepancias y `test_linaje.py` verifica rastreo bidireccional. | `src/oro.py`, `tests/test_linaje.py` |
| **¿Qué diferencia existe entre almacenar datos y transformarlos?** | Almacenar en Bronce preserva el dato crudo e inmutable con SHA-256 para auditoría; transformar en Plata/Oro aplica limpieza, tipado y agregación reproducibles desde Bronce. | `data/bronce/` vs. `data/plata/` y `data/oro/` |
| **¿Cómo se puede reproducir la ejecución del pipeline?** | Clonar el repo, `pip install -r requirements.txt`, correr `python src/pipeline.py`, `python src/exportar_pronostico.py`, `pytest -v` y `streamlit run tablero/app.py`. | `README.md`, `.github/workflows/ci.yml` |

---

## 4. Guía de dominio cruzado de roles (Naomi y Gonzalo)

Cualquier integrante debe poder explicar en 30–60 segundos cualquiera de estos 8 bloques sin depender del otro:

| Bloque técnico | Qué debe explicar cualquiera de los dos | Archivo clave para mostrar |
|---|---|---|
| **1. Extractores** | `sniim_captura.py` consulta HTML cada 14 días respetando `robots.txt` y pausa ≥ 1 s; `siap_captura.py` descarga `.csv.gz` anuales (HTTP 404 para 2026 = `no_disponible`); `clima_captura.py` consulta Open-Meteo por lat/lon. | `src/sniim_captura.py`, `src/siap_captura.py`, `src/clima_captura.py` |
| **2. Limpieza** | Filtro solo limón, NFKD de acentos, Hampel móvil para atípicos (conserva original y crea `*_corr`), imputación MAR para SIAP 2026 con bandera `siap_imputado`. | `src/limpieza.py`, `src/integracion.py` |
| **3. Puerta de calidad** | Pandera en modo `lazy=True` valida tipos, rangos y $P_{\min} \le P_{\text{frec}} \le P_{\max}$; lo inválido va a `data/cuarentena/` con motivo; conserva `entrada = Plata + cuarentena`. | `src/calidad.py`, `data/cuarentena/sniim_diario.csv` |
| **4. Capas Medallion** | Bronce = crudo inmutable + SHA-256; Plata = validado e integrado; Oro = 3 tablas analíticas listas (mensual 137×55, geo 174×24, linaje 613×9). | `src/oro.py`, `src/pipeline.py` |
| **5. Optimización** | PyArrow multihilo en SIAP, Haversine vectorizado en NumPy, hashmaps O(1) de linaje y Parquet Snappy: **27.38 s → 22.24 s** (−18.8 %, 5.61× más estable) y Capa Oro **−57.7 %**. | `docs/E3/optimizacion-antes-despues.md` |
| **6. Estadística y Puerta 3** | ARIMA(2,0,0) gana en prueba (MAPE 9.85 %); estado explica 59.8 % del precio; Lluvias/Secas explica 0.01 % pero 12 meses explican 30.7 % (exploratorio). | `docs/E3/puerta3_supuestos.md` |
| **7. Tablero Streamlit** | 6 páginas en `tablero/vistas/`, lee solo CSV/Parquet precalculados (no entrena modelos en vivo), validado con 6 pruebas `AppTest`. | `tablero/app.py`, `tests/test_tablero.py` |
| **8. Errores y Plan B** | Si falla red/API: usar Bronce respaldado (`python src/pipeline.py` offline), tablero local (`localhost:8501`) o video respaldo, aclarando siempre que son datos previamente capturados. | `docs/demo/plan-contingencia.md` |

### Preguntas cruzadas de práctica (entrenamiento previo al Demo Day)
- *Para Naomi (sobre infraestructura/extractores):* ¿Cómo evita `sniim_captura.py` saturar el servidor y dónde se guarda el SHA-256 de cada HTML?
- *Para Gonzalo (sobre estadística/tablero):* ¿Por qué se rechazó el hallazgo original de interacción estado×temporada en el ANOVA de E2 y qué significa la banda al 95 % del ARIMA?
- *Para ambos:* ¿Por qué el Sello TDL muestra 5 de 6 criterios cumplidos y no 6 de 6? *(Respuesta: honestidad — la captura diaria arrancó el 30 nov y requiere 14 días consecutivos para demostrar disponibilidad ≥ 95 %).*

---

## Uso de IA generativa (herramienta y para qué)

- **Naomi Alvarez:** empleó **Claude**, **ChatGPT** y **Gemini** para estructurar la guía de defensa, el diagrama Mermaid y la matriz de dominio cruzado; todas las rutas, conteos y resultados fueron verificados ejecutando `python src/pipeline.py` y `pytest` el 2 de diciembre de 2026.
- **Gonzalo Fletes:** Copilot y Gemini como apoyo en documentación y revisión técnica previa del proyecto.
