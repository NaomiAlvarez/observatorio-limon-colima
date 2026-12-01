"""Tablero público del Observatorio del Precio del Limón en Colima (Streamlit).

Ejecución local:
    streamlit run tablero/app.py

Lee únicamente productos de data/oro/, data/cuarentena/, bitácoras y evidencias/,
sin recalcular modelos pesados en tiempo de ejecución.
"""
from __future__ import annotations

from pathlib import Path
import pandas as pd
import plotly.graph_objects as go
import streamlit as st

from datos import (
    RAIZ,
    calcular_completitud_oro,
    cargar_cuarentena,
    cargar_pronostico_colima,
    cargar_serie_oro,
    obtener_ultimas_capturas,
)

st.set_page_config(
    page_title="Observatorio del Precio del Limón en Colima · TDL",
    page_icon="🍋",
    layout="wide",
)

st.title("🍋 Observatorio del Precio del Limón en Colima")
st.caption("TRUSTED DATA LAB · TecNM Campus Colima · Arquitectura Bronce → Plata → Oro")

pagina = st.sidebar.radio(
    "Secciones del tablero",
    [
        "1. Precio y pronóstico",
        "2. Mapa de componentes (PCA)",
        "3. Calidad de datos y cuarentena",
        "4. Sello TDL",
    ],
)

if pagina == "1. Precio y pronóstico":
    st.header("Precio mayorista del limón con semilla y pronóstico (Colima)")
    df_oro = cargar_serie_oro()
    colima = df_oro[df_oro["estado"] == "colima"].sort_values("anio_mes")
    pron = cargar_pronostico_colima()

    c1, c2, c3 = st.columns(3)
    c1.metric("Último precio observado (Colima)", f"${colima['precio_frec_media'].iloc[-1]:.2f} /kg")
    c2.metric("Pronóstico Nov 2026 (ARIMA 2,0,0)", f"${pron['pronostico_mxn_kg'].iloc[0]:.2f} /kg")
    c3.metric("Pronóstico Abr 2027 (IC 95%)", f"${pron['pronostico_mxn_kg'].iloc[-1]:.2f} /kg")

    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=colima["anio_mes"], y=colima["precio_frec_media"],
        mode="lines+markers", name="Histórico SNIIM ($/kg)", line=dict(color="#1D4ED8", width=2.5),
    ))
    fig.add_trace(go.Scatter(
        x=pron["fecha"], y=pron["limite_superior_95"],
        mode="lines", line=dict(width=0), showlegend=False,
    ))
    fig.add_trace(go.Scatter(
        x=pron["fecha"], y=pron["limite_inferior_95"],
        mode="lines", line=dict(width=0), fill="tonexty",
        fillcolor="rgba(220, 38, 38, 0.18)", name="Intervalo de predicción 95% (orientativo)",
    ))
    fig.add_trace(go.Scatter(
        x=pron["fecha"], y=pron["pronostico_mxn_kg"],
        mode="lines+markers", name="Pronóstico ARIMA(2,0,0)", line=dict(color="#DC2626", width=2.5),
    ))
    fig.update_layout(
        xaxis_title="Mes", yaxis_title="Precio mayorista frecuente ($/kg)",
        hovermode="x unified", height=430,
    )
    st.plotly_chart(fig, use_container_width=True)

    st.info(
        "**Frase ejecutiva para el cliente:** Para los próximos 6 meses (noviembre 2026 – abril 2027), "
        "el precio frecuente del limón en Colima se proyecta de **$21.23 a $22.64 /kg**, con un intervalo "
        "orientativo del 95 % de **$13.90 a $31.39 /kg** en abril de 2027. Este escenario sirve para "
        "planeación de compras y debe actualizarse con cada nueva captura (aprobado con limitaciones en "
        "la Puerta 3 por no-normalidad residual y cambio de volatilidad tras 2024)."
    )
    st.dataframe(pron, use_container_width=True, hide_index=True)

elif pagina == "2. Mapa de componentes (PCA)":
    st.header("Mapa de Componentes Principales (Unidad 5 · E3)")
    ev_u5 = RAIZ / "evidencias" / "U5E3"

    img_mapa = ev_u5 / "fig05_mapa_componentes_cliente.png"
    if img_mapa.exists():
        st.image(str(img_mapa), caption="Mapa PCA (PC1 39.56% vs PC2 26.41%, acumulado 65.97%; 3 ejes = 78.77%)")

    st.markdown("""
    ### Interpretación de negocio (alineada con Puerta 3)
    - **Hallazgo firme:** el **estado productor** explica **59.8 %** de la variación del precio mayorista (`R² = 0.5982`, y **59.6 %** al excluir 6 meses de captura parcial; respaldado por PERMANOVA con limitaciones por dispersión desigual y autocorrelación).
    - **Clima vs. precio:** la división `Lluvias/Secas` explica solo **0.01 %** del precio (`R² = 0.0001`), pero **30.2 %** del clima; el efecto de temporada del análisis conjunto es climático.
    - **Patrón mensual exploratorio:** al desagregar por los 12 meses calendario (descontando el nivel de cada estado), el mes explica **30.7 %** (`R² = 0.3069`), porque los picos de febrero–abril y agosto–septiembre se cancelan en la división binaria (exploratorio por 2–3 años por mes).
    - **Lectura de ejes:** PC1 (39.56 %) mezcla escala productiva anual y volumen de captura SNIIM; PC2 (26.41 %) captura el régimen pluvial y térmico; PC3 (12.80 %) aísla el nivel propio del precio mayorista.
    """)

    col1, col2 = st.columns(2)
    with col1:
        ruta_var = ev_u5 / "pca_varianza_explicada.csv"
        if ruta_var.exists():
            st.subheader("Varianza explicada (PCA estandarizado)")
            st.dataframe(pd.read_csv(ruta_var), use_container_width=True, hide_index=True)
    with col2:
        ruta_perm = ev_u5 / "permanova_por_variables.csv"
        if ruta_perm.exists():
            st.subheader("Descomposición PERMANOVA por variables")
            st.dataframe(pd.read_csv(ruta_perm), use_container_width=True, hide_index=True)

    img_mes = ev_u5 / "fig06_precio_por_mes_y_estado.png"
    if img_mes.exists():
        st.image(str(img_mes), caption="Precio mayorista medio por mes calendario y estado (patrón exploratorio)")

elif pagina == "3. Calidad de datos y cuarentena":
    st.header("Calidad de datos, última captura y cuarentena")
    st.subheader("Última captura registrada por fuente (Capa Bronce)")
    st.dataframe(obtener_ultimas_capturas(), use_container_width=True, hide_index=True)

    st.subheader("Completitud de la Capa Oro (ISO/IEC 25012)")
    st.dataframe(calcular_completitud_oro(), use_container_width=True, hide_index=True)

    cuarentena = cargar_cuarentena()
    st.subheader("Registros rechazados en cuarentena y motivo")
    for nombre, df_c in cuarentena.items():
        st.markdown(f"**Archivo:** `data/cuarentena/{nombre}` — **{len(df_c)}** registros archivados")
        if not df_c.empty:
            cols_ver = [c for c in ["fecha_cuarentena", "fecha", "anio_mes", "estado", "origen_estado", "destino_mercado", "precio_frec", "precio_frec_media", "motivo"] if c in df_c.columns]
            st.dataframe(df_c[cols_ver].tail(15), use_container_width=True, hide_index=True)

elif pagina == "4. Sello TDL":
    st.header("Solicitud del Sello TRUSTED DATA LAB (TDL)")
    st.caption("Estado real medido sobre el repositorio (ver detalle completo en `docs/sello-tdl.md`).")
    criterios = pd.DataFrame([
        ["Disponibilidad (14 días)", ">= 95%", "100% en 2 corridas semanales SNIIM (sin 14 días diarios continuos aún)", "docs/calidad/fiabilidad.md", "PENDIENTE"],
        ["Completitud Capa Oro", ">= 95%", "98.56% global (Serie 98.93%, Geo 96.05%, Linaje 100.00%)", "docs/calidad/iso-25010-25012.md", "CUMPLE"],
        ["Cobertura de pruebas", ">= 60%", "Medida en CI (.github/workflows/ci.yml) y suite ampliada", "tests/ + ci.yml", "VERIFICADO EN CI"],
        ["Cero secretos expuestos", "0 secretos", "0 hallazgos en escaneo local (gitleaks en CI)", ".github/workflows/ci.yml", "CUMPLE"],
        ["Hallazgos críticos abiertos", "0 críticos", "0 defectos críticos abiertos en calidad/defectos-*.csv", "calidad/defectos-*.csv", "CUMPLE"],
        ["Reproducibilidad", "Clonar y correr", "Pipeline, pruebas, tablero y requirements.txt verificables", "README.md", "CUMPLE"],
    ], columns=["Criterio", "Umbral", "Valor medido", "Evidencia", "Estado"])
    st.dataframe(criterios, use_container_width=True, hide_index=True)
