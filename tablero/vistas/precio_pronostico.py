"""Vista 2: Precio historico, pronostico ARIMA y estacionalidad."""

from __future__ import annotations

import streamlit as st

from tablero.componentes.graficas import (
    grafica_estacionalidad_mensual,
    grafica_precio_y_pronostico,
)
from tablero.componentes.tarjetas import nota_que_significa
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

    fig_pron = grafica_precio_y_pronostico(df_hist, df_pron)
    st.plotly_chart(fig_pron, use_container_width=True)

    if not df_pron.empty:
        primero = df_pron.iloc[0]
        ultimo = df_pron.iloc[-1]
        conf = int(round(float(primero["nivel_confianza"]) * 100))
        nota_que_significa(
            f"Para **{primero['fecha'].strftime('%B %Y')}**, con **{conf}% de confianza** el precio "
            f"estará entre **${primero['limite_inferior']:.2f} y ${primero['limite_superior']:.2f} MXN/kg** "
            f"(valor central: **${primero['pronostico']:.2f} MXN/kg**). Hacia el sexto mes "
            f"(**{ultimo['fecha'].strftime('%B %Y')}**), el intervalo orientativo al {conf}% se amplía "
            f"de **${ultimo['limite_inferior']:.2f} a ${ultimo['limite_superior']:.2f} MXN/kg** porque "
            f"la incertidumbre crece al alejarse en el tiempo."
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
        "cierre de verano (ago–sep), lo que explica por qué dividir el año en 'lluvias vs. secas' "
        "no captura el comportamiento real del mercado."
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
