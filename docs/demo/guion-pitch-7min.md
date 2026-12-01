# Guion de Pitch · Demo Day (7 minutos)

**Proyecto:** Observatorio del precio del limón en Colima (TRUSTED DATA LAB · TecNM Campus Colima)  
**Presentadores:** Naomi Alvarez y Gonzalo Fletes  
**Duración objetivo:** 7:00 minutos (estructurado alrededor de las 3 preguntas críticas del cliente)

---

## Cronograma rápido

| Bloque | Tiempo | Quién habla | Pregunta que responde | Apoyo visual |
|---|---:|---|---|---|
| 1. Gancho y problema | 0:00 – 0:45 | Gonzalo | ¿Por qué importa esto en Colima? | Portada / contexto de mercado |
| 2. Pregunta 1: ¿De dónde salen los datos? | 0:45 – 2:15 | Gonzalo | Origen, ética y arquitectura Medallón | Diagrama Bronce→Plata→Oro + `captura.yml` |
| 3. Pregunta 2: ¿Cómo sé que es verdad? | 2:15 – 4:15 | Naomi | Calidad de datos, cuarentena y Puerta 3 | Tablero (pág. Calidad + Pronóstico + PCA) |
| 4. Pregunta 3: ¿Por qué confiar en el sistema? | 4:15 – 5:45 | Naomi / Gonzalo | Ingeniería, CI, honestidad Sello TDL | Tablero (pág. Sello TDL) + `ci.yml` |
| 5. Hallazgos, modelo de negocio y cierre | 5:45 – 7:00 | Ambos | ¿Qué decido hoy y cómo se sostiene? | Reporte cliente + tabla de precios |

---

## Guion minuto a minuto

### 0:00 – 0:45 · Gancho y problema (Gonzalo)
> "En Colima el limón mexicano mueve economías familiares y empacadoras enteras, pero el precio mayorista cambia bruscamente cada mes. Hoy muchas decisiones se toman por intuición o con mitos como 'en lluvias baja y en secas sube'. Construimos el **Observatorio del Precio del Limón en Colima**: un sistema abierto, automatizado y auditable que convierte datos públicos en decisiones claras."

### 0:45 – 2:15 · Pregunta 1 del cliente: "¿De dónde salen los datos?" (Gonzalo)
> "Nuestra primera regla es trazabilidad total. Integramos tres fuentes públicas oficiales y abiertas:
> 1. **SNIIM** (Secretaría de Economía) para precios diarios en centrales de abasto.
> 2. **SIAP** (SADER) para producción y precios rurales por estado.
> 3. **Open-Meteo** para variables climáticas históricas.
>
> Respetamos `robots.txt`, pausas mínimas de 1 segundo entre peticiones y **cero datos personales**. Todo entra a una arquitectura **Medallón**: **Capa Bronce** inmutable tal como llega, **Capa Plata** normalizada y validada con contratos Pandera, y **Capa Oro** en formato Parquet con matriz de linaje completa al 100 %. Además, optimizamos el pipeline para correr en **22.2 segundos** usando solo **10.6 MB de RAM**."

### 2:15 – 4:15 · Pregunta 2 del cliente: "¿Cómo sé que lo que dicen es verdad?" (Naomi — demostración en vivo del tablero)
> "Por dos mecanismos concretos que puede ver en el tablero:
>
> **Primero, cuarentena explícita.** No borramos errores en silencio. Cuando el SNIIM trajo un registro incoherente el 5 de marzo de 2025 donde el precio mínimo superaba al máximo, Pandera lo aisló automáticamente en cuarentena con el motivo exacto. Así nuestra Capa Oro alcanza **98.56 % de completitud**.
>
> **Segundo, nuestra Puerta 3 de auditoría estadística.** Revisamos los supuestos de cada modelo y corregimos conclusiones viejas cuando los datos nos contradijeron:
> - Comprobamos que **el estado productor explica 59.8 % del precio** (Guerrero \$30.98/kg, Colima \$22.52/kg, Michoacán \$18.53/kg, Sinaloa \$13.74/kg).
> - Desmentimos el mito binario de **Lluvias vs. Secas**: explica solo **0.01 %** porque los picos de febrero–abril y agosto–septiembre se cancelan; por **12 meses calendario**, el mes explica **30.7 %** (exploratorio).
> - Y en pronóstico para Colima, **ARIMA(2,0,0)** ganó en prueba sin fuga de datos con **9.85 % de error (MAPE)**, proyectando **\$21.23 a \$22.64 /kg** a abril de 2027, siempre mostrando su banda de incertidumbre al 95 % (\$13.90 a \$31.39 /kg)."

### 4:15 – 5:45 · Pregunta 3 del cliente: "¿Por qué confiar en este sistema a largo plazo?" (Naomi y Gonzalo)
> "**Naomi:** Porque medimos la calidad del software y somos radicalmente honestos con lo que falta. Tenemos **26 pruebas unitarias** pasando, un workflow de integración continua (`ci.yml`) con `ruff`, cobertura mínima del 60 %, `gitleaks` y `pip-audit`, y bitácoras PSP reales con **33.7 horas** y **18 defectos resueltos** (0 críticos abiertos).
>
> **Gonzalo:** Y en la pestaña del **Sello TRUSTED DATA LAB** no maquillamos nada: mostramos en verde lo que ya cumple (completitud 98.56 %, rendimiento, Puerta 3, cuarentena) y marcamos en **pendiente / no cumple aún** nuestra disponibilidad de 14 días, porque hasta el 30 de noviembre la captura era semanal y apenas hoy inició en frecuencia diaria. En 14 días corridos el propio script `fiabilidad.py` emitirá el veredicto definitivo."

### 5:45 – 7:00 · Modelo de negocio y cierre (Ambos)
> "**Gonzalo:** Operar el sistema en la nube cuesta prácticamente **\$0 mensuales** en capas gratuitas (GitHub Actions + Streamlit Cloud) y menos de **\$500 MXN/mes** si se escala a servidor dedicado. Un servicio de alertas semanales y reportes a medida para empacadoras o asociaciones agrícolas en Colima puede sostenerse con suscripciones accesibles desde \$1,500 MXN/mes por organización.
>
> **Naomi:** En resumen: fuentes públicas auditables, errores visibles en cuarentena, estadística honesta con incertidumbre y código 100 % reproducible. Muchas gracias, quedamos atentos a sus preguntas."

---

## Uso de IA generativa (herramienta y para qué)

- **Naomi Alvarez:** utilizó **Claude**, **ChatGPT** y **Gemini** para estructurar los tiempos del guion y pulir las transiciones orales alrededor de las 3 preguntas del cliente; todas las cifras citadas coinciden con los documentos y salidas verificadas del repositorio.
- **Gonzalo Fletes:** pendiente de confirmación.
