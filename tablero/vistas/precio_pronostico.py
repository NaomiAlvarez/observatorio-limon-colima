"""Vista 2: Precio historico, pronostico ARIMA, simulador interactivo y estacionalidad."""

from __future__ import annotations

import streamlit as st

from tablero.componentes.graficas import (
    grafica_estacionalidad_mensual,
    grafica_precio_y_pronostico,
)
from tablero.componentes.tarjetas import nota_que_significa, tarjeta_kpi
from tablero.datos import (
    cargar_metricas_modelos,
    cargar_pronostico_colima,
    cargar_serie_colima,
)


def render() -> None:
    st.title("Precio y pronóstico en Colima")
    st.caption("Serie histórica mensual del SNIIM (feb 2024 – oct 2026) y proyección ARIMA(2,0,0) a 6 meses.")

    df_hist = cargar_serie_colima()
    df_pron = cargar_pronostico_colima()
    df_met = cargar_metricas_modelos()

    if df_hist.empty:
        st.warning("No se encontró la serie histórica `data/series_tiempo/serie_colima_univariada.csv`.")
        return

    if df_pron.empty:
        st.warning(
            "No se encontró `data/pronostico/pronostico_colima.csv`. "
            "Ejecuta `python src/exportar_pronostico.py` para generarlo."
        )
        df_pron_vis = df_pron
        mostrar_banda = True
    else:
        col_ctrl1, col_ctrl2 = st.columns([2, 1])
        with col_ctrl1:
            horizonte = st.slider(
                "Horizonte de pronóstico a visualizar (meses)",
                min_value=1,
                max_value=len(df_pron),
                value=len(df_pron),
            )
        with col_ctrl2:
            mostrar_banda = st.toggle("Mostrar banda de incertidumbre 95%", value=True)
        df_pron_vis = df_pron.head(horizonte).copy()

    fig_pron = grafica_precio_y_pronostico(df_hist, df_pron_vis, mostrar_banda=mostrar_banda)
    st.plotly_chart(fig_pron, use_container_width=True)

    if not df_pron_vis.empty:
        primero = df_pron_vis.iloc[0]
        ultimo = df_pron_vis.iloc[-1]
        conf = round(float(primero["nivel_confianza"]) * 100)
        nota_que_significa(
            f"Para **{primero['fecha'].strftime('%B %Y')}**, con **{conf}% de confianza** el precio "
            f"estará entre **${primero['limite_inferior']:.2f} y ${primero['limite_superior']:.2f} MXN/kg** "
            f"(valor central: **${primero['pronostico']:.2f} MXN/kg**). Al horizonte seleccionado "
            f"(**{ultimo['fecha'].strftime('%B %Y')}**), el intervalo orientativo al {conf}% abarca "
            f"de **${ultimo['limite_inferior']:.2f} a ${ultimo['limite_superior']:.2f} MXN/kg**."
        )

        st.subheader("Simulador interactivo de presupuesto para productor / empacadora")
        col_sim1, col_sim2 = st.columns(2)
        with col_sim1:
            volumen_kg = st.number_input(
                "Volumen mensual a comercializar (kg)",
                min_value=100,
                max_value=500000,
                value=5000,
                step=500,
            )
        with col_sim2:
            meses_opc = df_pron["fecha"].dt.strftime("%Y-%m").tolist()
            mes_sel = st.selectbox("Mes proyectado a simular", options=meses_opc, index=0)

        fila_sim = df_pron[df_pron["fecha"].dt.strftime("%Y-%m") == mes_sel].iloc[0]
        s1, s2, s3 = st.columns(3)
        with s1:
            tarjeta_kpi(
                "Escenario conservador (límite inf. 95%)",
                f"${volumen_kg * float(fila_sim['limite_inferior']):,.0f} MXN",
                f"A ${fila_sim['limite_inferior']:.2f} MXN/kg ({mes_sel})",
            )
        with s2:
            tarjeta_kpi(
                "Escenario base (ARIMA)",
                f"${volumen_kg * float(fila_sim['pronostico']):,.0f} MXN",
                f"A ${fila_sim['pronostico']:.2f} MXN/kg ({mes_sel})",
            )
        with s3:
            tarjeta_kpi(
                "Escenario alto (límite sup. 95%)",
                f"${volumen_kg * float(fila_sim['limite_superior']):,.0f} MXN",
                f"A ${fila_sim['limite_superior']:.2f} MXN/kg ({mes_sel})",
            )

        with st.expander("Ver tabla completa del pronóstico a 6 meses"):
            vista_pron = df_pron.copy()
            vista_pron["fecha"] = vista_pron["fecha"].dt.strftime("%Y-%m")
            vista_pron = vista_pron.rename(
                columns={
                    "fecha": "Mes",
                    "pronostico": "Pronóstico (MXN/kg)",
                    "limite_inferior": "Límite inferior 95% (MXN/kg)",
                    "limite_superior": "Límite superior 95% (MXN/kg)",
                    "nivel_confianza": "Confianza",
                }
            )
            st.dataframe(vista_pron, use_container_width=True, hide_index=True)

    st.subheader("Estacionalidad promedio por mes calendario")
    st.warning(
        "**Aviso honesto:** la serie de Colima tiene 33 meses (2 a 3 años por mes calendario). "
        "El análisis estadístico muestra que el patrón mensual **no se repite de forma estable entre años**; "
        "úsalo como referencia orientativa, no como regla rígida."
    )
    fig_est = grafica_estacionalidad_mensual(df_hist)
    st.plotly_chart(fig_est, use_container_width=True)
    nota_que_significa(
        "Históricamente se observan precios promedio más altos en primavera temprana (feb–abr) y "
        "cierre de verano (ago–sep), pero la banda verde muestra que el rango entre años es amplio."
    )

    st.subheader("Comparación de modelos en el conjunto de prueba (may–oct 2026)")
    if df_met.empty:
        st.warning("No se encontró `data/pronostico/metricas_modelos.csv`.")
    else:
        vista_met = df_met.copy()
        if "ganador" in vista_met.columns:
            vista_met["Estado"] = vista_met["ganador"].map(
                lambda g: "Ganador" if bool(g) else "Evaluado"
            )
            vista_met = vista_met.drop(columns=["ganador"])
        vista_met = vista_met.rename(
            columns={
                "modelo": "Modelo",
                "MAE": "MAE (MXN/kg)",
                "RMSE": "RMSE (MXN/kg)",
                "MAPE": "MAPE (%)",
            }
        )
        st.dataframe(vista_met, use_container_width=True, hide_index=True)
        nota_que_significa(
            "ARIMA(2,0,0) obtuvo el menor error en los 6 meses de prueba (error medio de ~$2.07 MXN/kg, "
            "equivalente a 9.85%), superando con claridad a los modelos de suavizamiento exponencial."
        )


render()
