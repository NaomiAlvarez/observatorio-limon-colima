# Modelo de Negocio · Observatorio del Precio del Limón en Colima

**Proyecto:** Observatorio del precio del limón en Colima (TRUSTED DATA LAB · TecNM Campus Colima)  
**Fecha:** 30 de noviembre de 2026

> **Transparencia:** las cifras de infraestructura actual provienen de la arquitectura real del repositorio; los precios de suscripción, tasas de conversión y tamaños de mercado son **supuestos de negocio** explícitamente marcados como `(SUPUESTO)` para validación comercial posterior al Demo Day.

---

## 1. Propuesta de valor

Convertir datos públicos dispersos (SNIIM, SIAP, Open-Meteo) en **inteligencia de precios semanal y mensual auditable**, evitando que empacadoras, comercializadores y asociaciones agrícolas de Colima negocien a ciegas o con mitos estacionales.

- **Capa pública gratuita (bien público / adquisición):** tablero Streamlit con histórico, pronóstico general y transparencia de calidad de datos.
- **Capa profesional de pago (valor agregado):** reportes ejecutivos personalizados por plaza destino, alertas tempranas por WhatsApp/correo ante desviaciones fuera de banda y descarga estructurada vía API/Parquet.

---

## 2. ¿Quién paga y cuánto? (Segmentos y precios)

| Segmento de cliente | Dolor principal | Producto ofrecido | Precio mensual sugerido `(SUPUESTO)` |
|---|---|---|---|
| **Empacadoras y comercializadoras medianas** (Colima, Tecomán, Armería) | Negociación semanal sin referencia clara por origen/plaza y riesgo de caída brusca de precios. | Reporte quincenal por plaza destino + alertas de banda de pronóstico + soporte básico. | **\$1,500 MXN / mes** |
| **Asociaciones de productores / Consejos estatales / Gobierno local** | Necesidad de boletines periódicos transparentes y auditables para sus agremiados. | Licencia institucional + boletín mensual con marca conjunta + exportación de tablas Capa Oro. | **\$4,500 MXN / mes** |
| **Agroindustria / Exportadores / Financieras rurales** | Análisis ad-hoc de riesgo de precio, spreads regionales y cobertura. | Integración de datos + modelos a la medida por plaza y presentación. | **\$8,000 MXN / mes** |

---

## 3. Estructura de costos de operación

### Escenario A · Operación inicial actual (arquitectura del repositorio)

| Concepto | Herramienta actual | Costo mensual real | Notas |
|---|---|---:|---|
| Repositorio y CI/CD + captura diaria | GitHub Actions (repo público) | **\$0 MXN** | Pipeline tarda 22.2 s (~11 min/mes vs. límite amplio en repos públicos). |
| Tablero web público | Streamlit Community Cloud | **\$0 MXN** | Consume Parquet precalculado (RAM pico 10.64 MB). |
| Fuentes de datos | SNIIM, SIAP, Open-Meteo | **\$0 MXN** | Datos públicos abiertos. |
| Mantenimiento técnico básico | Equipo de 2 personas (4 h/mes) `(SUPUESTO)` | **\$2,000 MXN** (costo de oportunidad) | Monitoreo de cambios HTML en SNIIM y revisión de cuarentena. |
| **Total desembolso directo (Escenario A)** | — | **\$0 MXN / mes** | **\$2,000 MXN / mes** incluyendo tiempo técnico valorado `(SUPUESTO)`. |

### Escenario B · Operación comercial con clientes de pago `(SUPUESTO)`

| Concepto | Infraestructura estimada | Costo mensual estimado `(SUPUESTO)` |
|---|---|---:|
| Servidor VPS + dominio + SSL + respaldos | VPS Linux 2 vCPU / 4 GB RAM + dominio `.mx` | **\$450 MXN / mes** |
| Envío automatizado de alertas (correo / WhatsApp API) | Servicio transaccional bajo volumen | **\$350 MXN / mes** |
| Horas de mantenimiento, soporte y mejora continua | 12 h/mes de ingeniería de datos | **\$6,000 MXN / mes** |
| **Total costo mensual (Escenario B)** | — | **\$6,800 MXN / mes** |

---

## 4. Punto de equilibrio y viabilidad `(SUPUESTO)`

- En el **Escenario B** (\$6,800 MXN/mes de costo operativo incluyendo horas de ingeniería), el punto de equilibrio se alcanza con:
  - **5 empacadoras** en plan básico (\$1,500 × 5 = **\$7,500 MXN/mes**), o
  - **1 asociación institucional** (\$4,500) + **2 empacadoras** (\$3,000) = **\$7,500 MXN/mes**.
- **Supuestos críticos a validar tras el Demo Day:**
  1. Disposición real a pagar de empacadoras de Tecomán/Colima mediante 10 entrevistas de descubrimiento `(SUPUESTO)`.
  2. Estabilidad del portal SNIIM ante cambios de formato HTML sin requerir más de 4–6 horas/mes de mantenimiento `(SUPUESTO)`.
  3. Valor percibido de las alertas mensuales frente al tablero gratuito `(SUPUESTO)`.

---

## Uso de IA generativa (herramienta y para qué)

- **Naomi Alvarez:** empleó **Claude**, **ChatGPT** y **Gemini** para estructurar los segmentos de clientes, escenarios de costos y punto de equilibrio; los tiempos y memoria de operación provienen de los benchmarks reales del repositorio y todos los supuestos financieros quedaron marcados explícitamente como `(SUPUESTO)`.
- **Gonzalo Fletes:** pendiente de confirmación.
