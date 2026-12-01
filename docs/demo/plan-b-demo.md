# Plan B para la Demostración en Vivo · Demo Day

**Proyecto:** Observatorio del precio del limón en Colima (TRUSTED DATA LAB · TecNM Campus Colima)  
**Fecha del Demo Day:** 2 de diciembre de 2026

Si durante la presentación falla el Wi-Fi del auditorio, Streamlit Community Cloud entra en reposo (*cold start*) o GitHub presenta lentitud, el equipo ejecutará este **Plan B sin improvisar y sin perder tiempo del pitch de 7 minutos**.

---

## 1. Tres niveles de contingencia (en orden de activación)

| Nivel | Escenario | Acción inmediata (< 15 segundos) |
|---|---|---|
| **Nivel 0 (Principal)** | Internet estable + Streamlit Cloud activo | Abrir URL pública del tablero (precargada 15 min antes para despertar el contenedor). |
| **Nivel 1 (Local offline)** | Sin internet o caída de Streamlit Cloud | Ejecutar localmente `streamlit run tablero/app.py` desde la laptop (lee 100 % de `data/oro/` y `evidencias/` locales, sin conexión). |
| **Nivel 2 (Video respaldado)** | Falla de entorno Python, proyector o cambio de equipo | Reproducir video MP4 pregrabado en pantalla completa (`evidencias/demo/demo_flujo_completo.mp4`, en USB + laptop) mientras se narra en vivo el guion. |

---

## 2. Pasos para grabar el video de respaldo (flujo completo)

Grabar el **1 de diciembre de 2026** (un día antes del Demo Day) con **OBS Studio** o **Windows Snipping Tool / Clipchamp** en resolución **1920×1080 a 30 fps**, sin audio de fondo (para poder narrar en vivo si se usa en el escenario; opcionalmente guardar una segunda copia con voz grabada).

### Checklist de tomas a incluir (duración total del video: ~2 min 30 s)

1. **Toma 1 · Repositorio y pruebas en verde (25 s):**
   - Mostrar terminal ejecutando `pytest -v` (26 pruebas pasando) y `python src/fiabilidad.py`.
   - Mostrar brevemente `.github/workflows/ci.yml` y `.github/workflows/captura.yml` (cron diario).
2. **Toma 2 · Tablero Página 1: Precio y pronóstico ARIMA (35 s):**
   - Abrir `http://localhost:8501` (o URL de Streamlit Cloud).
   - Recorrer la gráfica histórica de Colima + pronóstico ARIMA(2,0,0) (\$21.23–\$22.64 /kg) + banda del 95 % (\$13.90–\$31.39 /kg) y señalar la frase de interpretación para el cliente.
3. **Toma 3 · Tablero Página 2: Mapa PCA y estacionalidad (30 s):**
   - Cambiar a la página *Mapa PCA*.
   - Mostrar el gráfico de perfiles por estado y el hallazgo clave (estado explica 59.8 %; Lluvias/Secas 0.01 % vs. 12 meses 30.7 %).
4. **Toma 4 · Tablero Página 3: Calidad de datos y cuarentena (30 s):**
   - Cambiar a *Calidad de datos*.
   - Mostrar completitud global de Capa Oro (**98.56 %**), última captura registrada y la tabla de registros en cuarentena con motivo explícito (`orden_precios; precio_incoherente`).
5. **Toma 5 · Tablero Página 4: Estado del Sello TDL (30 s):**
   - Cambiar a *Sello TDL*.
   - Mostrar la tabla de criterios en verde y señalar explícitamente la transparencia en los criterios marcados como pendientes / muestra insuficiente.

---

## 3. Verificación previa al Demo Day (checklist del 2 de diciembre)

- [ ] Probar `streamlit run tablero/app.py` en la laptop de presentación sin Wi-Fi (modo avión).
- [ ] Verificar que el video MP4 se reproduzca en VLC o Media Player sin códecs faltantes y copiarlo a una memoria USB de respaldo.
- [ ] Tener abiertas en pestañas separadas: (1) URL de Streamlit Cloud ya despierta, (2) `http://localhost:8501`, (3) repositorio en GitHub con pestaña *Actions*, (4) PDF/Markdown del reporte de inteligencia para cliente.
- [ ] Llevar adaptador HDMI/USB-C y cargador de la laptop.

---

## Uso de IA generativa (herramienta y para qué)

- **Naomi Alvarez:** utilizó **Claude**, **ChatGPT** y **Gemini** para estructurar los niveles de contingencia y el checklist de grabación del video de respaldo; los comandos, páginas del tablero y cifras mencionadas corresponden exactamente al estado actual del repositorio.
- **Gonzalo Fletes:** pendiente de confirmación.
