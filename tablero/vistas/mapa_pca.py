"""Vista 3: Mapa de perfiles entre estados productores (PCA y MANOVA)."""

from __future__ import annotations

import streamlit as st

from tablero.componentes.graficas import grafica_comparador_estados, grafica_pca_estados
from tablero.componentes.tarjetas import nota_que_significa
from tablero.datos import (
    cargar_manova,
    cargar_panel_estados,
    cargar_pca_cargas,
    cargar_pca_proyeccion,
    cargar_pca_varianza,
)

VARIABLES_COMPARADOR = {
    "Precio frecuente al mayoreo": ("precio_frec_media", "MXN/kg"),
    "Producción agrícola anual": ("produccion_ton", "ton"),
    "Temperatura media": ("temp_media_c", "°C"),
    "Precipitación mensual": ("precipitacion_mm", "mm"),
}


def render() -> None:
    st.title("Mapa de perfiles entre estados productores (PCA)")
    st.caption(
        "Cómo se agrupan Colima, Guerrero, Michoacán y Sinaloa al combinar precio, "
        "escala productiva, cotizaciones y clima."
    )

    df_pca = cargar_pca_proyeccion()
    df_var = cargar_pca_varianza()
    df_cargas = cargar_pca_cargas()
    df_manova = cargar_manova()
    df_panel = cargar_panel_estados()

    if df_pca.empty or df_var.empty:
        st.warning(
            "Faltan archivos de PCA (`data/pronostico/pca_proyeccion_estados.csv` o "
            "`evidencias/U5E3/pca_varianza_explicada.csv`). Ejecuta `python src/exportar_pronostico.py`."
        )
    else:
        var_pc1 = float(df_var.loc[df_var["Componente"] == "PC1", "Varianza_Explicada (%)"].iloc[0])
        var_pc2 = float(df_var.loc[df_var["Componente"] == "PC2", "Varianza_Explicada (%)"].iloc[0])
        var_pc3 = float(df_var.loc[df_var["Componente"] == "PC3", "Varianza_Explicada (%)"].iloc[0])
        acum_2 = float(df_var.loc[df_var["Componente"] == "PC2", "Varianza_Acumulada (%)"].iloc[0])

        fig_pca = grafica_pca_estados(df_pca, var_pc1, var_pc2)
        st.plotly_chart(fig_pca, use_container_width=True)
        nota_que_significa(
            f"PC1 y PC2 resumen **{acum_2:.1f}%** de la información total. Los estados no se comportan igual: "
            f"su posición cambia por escala productiva y actividad comercial (PC1) y por régimen de lluvias "
            f"y temperatura nocturna (PC2)."
        )

        st.subheader("Qué representa cada componente (según sus cargas reales)")
        c1, c2, c3 = st.columns(3)
        with c1:
            st.markdown(f"**PC1 ({var_pc1:.2f}% varianza)**")
            st.write(
                "**Escala productiva, cotizaciones y calidez:** carga en producción (+0.54), "
                "número de cotizaciones (+0.49), temperatura media (+0.45), temperatura mínima (+0.37) "
                "y precio rural (+0.35)."
            )
        with c2:
            st.markdown(f"**PC2 ({var_pc2:.2f}% varianza)**")
            st.write(
                "**Lluvias y temperatura nocturna:** carga en precipitación (+0.55), "
                "temperatura mínima (+0.52) y temperatura media (+0.37), con contraste moderado "
                "entre precio mayorista (+0.33) y precio rural (−0.32)."
            )
        with c3:
            st.markdown(f"**PC3 ({var_pc3:.2f}% varianza)**")
            st.write(
                "**Nivel de precio al mayoreo:** dominado casi por completo por `precio_frec_media` "
                "(carga +0.93), separando estados caros y baratos en centrales de abasto."
            )

        if not df_cargas.empty:
            with st.expander("Ver tabla de cargas (loadings) de PC1 a PC3"):
                cols = [c for c in ["variable", "PC1", "PC2", "PC3"] if c in df_cargas.columns]
                st.dataframe(df_cargas[cols], use_container_width=True, hide_index=True)

    st.subheader("¿Son reales las diferencias entre estados y temporadas?")
    st.info(
        "**Resumen para el cliente:** sí existen diferencias estadísticamente claras entre los "
        "estados productores y entre temporadas cuando se analizan en conjunto precio, producción y clima. "
        "En particular, el estado de origen es el factor que más explica las diferencias en precio al mayoreo."
    )
    with st.expander("Detalle técnico (MANOVA: Wilks' lambda y Pillai's trace)"):
        if df_manova.empty:
            st.warning("No se encontró `evidencias/U5E3/resultados_manova.csv`.")
        else:
            cols_m = [
                c
                for c in ["Factor", "Estadístico", "Valor", "F", "p_valor", "Decisión_5%"]
                if c in df_manova.columns
            ]
            st.dataframe(df_manova[cols_m], use_container_width=True, hide_index=True)
            st.caption(
                "Nota de Puerta 3: el resultado global se ratificó con PERMANOVA (1,999 permutaciones) "
                "sin exigir normalidad multivariada; el efecto de temporada se concentra en el clima, "
                "mientras que el estado explica ~59.8% de la varianza del precio mayorista."
            )

    st.subheader("Comparador interactivo por estado y variable")
    if df_panel.empty:
        st.warning("No se encontró `data/series_tiempo/panel_5_estados.csv`.")
        return

    estados_disp = sorted(df_panel["estado_nombre"].unique().tolist())
    col_s1, col_s2 = st.columns(2)
    with col_s1:
        estados_sel = st.multiselect(
            "Estados a comparar",
            options=estados_disp,
            default=[e for e in ["Colima", "Guerrero", "Michoacán", "Sinaloa"] if e in estados_disp],
        )
    with col_s2:
        var_etiqueta = st.selectbox("Variable", options=list(VARIABLES_COMPARADOR.keys()))

    if not estados_sel:
        st.warning("Selecciona al menos un estado para mostrar la comparación.")
        return

    var_col, unidad = VARIABLES_COMPARADOR[var_etiqueta]
    sub_panel = df_panel[df_panel["estado_nombre"].isin(estados_sel)].copy()
    fig_comp = grafica_comparador_estados(sub_panel, var_col, var_etiqueta, unidad)
    st.plotly_chart(fig_comp, use_container_width=True)
    nota_que_significa(
        f"Permite contrastar rápidamente el promedio de **{var_etiqueta.lower()} ({unidad})** entre "
        f"los estados seleccionados para ubicar la posición relativa de Colima."
    )


render()
