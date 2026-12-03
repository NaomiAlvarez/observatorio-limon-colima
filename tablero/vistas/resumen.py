"""Vista 1: Resumen ejecutivo interactivo (portada del observatorio)."""

from __future__ import annotations

import streamlit as st

from tablero.componentes.graficas import grafica_precio_y_pronostico
from tablero.componentes.tarjetas import hero_portada, nota_que_significa, tarjeta_kpi
from tablero.datos import (
    cargar_panel_estados,
    cargar_pronostico_colima,
    cargar_serie_colima,
    obtener_ultima_captura,
)


def render() -> None:
    ultima_captura = obtener_ultima_captura()
    hero_portada(
        kicker=f"TRUSTED DATA LAB · Última captura: {ultima_captura}",
        titulo="Observatorio del precio del limón en Colima",
        subtitulo=(
            "¿Qué esperar del precio al mayoreo del limón mexicano de Colima, en qué se diferencia "
            "de otros estados productores y qué tan confiables son los datos?"
        ),
    )

    df_hist = cargar_serie_colima()
    df_pron = cargar_pronostico_colima()
    df_panel = cargar_panel_estados()

    if df_hist.empty:
        st.warning(
            "No se encontró `data/series_tiempo/serie_colima_univariada.csv`. "
            "Ejecuta el pipeline para ver las métricas de portada."
        )
        return

    ultimo = df_hist.iloc[-1]
    anterior = df_hist.iloc[-2] if len(df_hist) >= 2 else ultimo
    precio_actual = float(ultimo["precio_frec_media"])
    cambio_abs = precio_actual - float(anterior["precio_frec_media"])
    cambio_pct = (
        (cambio_abs / float(anterior["precio_frec_media"])) * 100.0
        if anterior["precio_frec_media"]
        else 0.0
    )
    fecha_actual = ultimo["fecha"].strftime("%b %Y")

    if not df_pron.empty:
        pron_1m = float(df_pron.iloc[0]["pronostico"])
        li_1m = float(df_pron.iloc[0]["limite_inferior"])
        ls_1m = float(df_pron.iloc[0]["limite_superior"])
        fecha_1m = df_pron.iloc[0]["fecha"].strftime("%b %Y")
        texto_pron = f"${pron_1m:.2f} MXN/kg"
        detalle_pron = f"{fecha_1m} · rango 95%: ${li_1m:.2f} a ${ls_1m:.2f} MXN/kg"
    else:
        texto_pron = "Sin exportar"
        detalle_pron = "Ejecuta src/exportar_pronostico.py"

    col1, col2, col3 = st.columns(3)
    with col1:
        tarjeta_kpi(
            "Precio actual (Colima)",
            f"${precio_actual:.2f} MXN/kg",
            f"Último mes observado: {fecha_actual}",
        )
    with col2:
        signo = "+" if cambio_abs > 0 else ""
        tarjeta_kpi(
            "Cambio vs. mes anterior",
            f"{signo}${cambio_abs:.2f} MXN/kg",
            f"{signo}{cambio_pct:.1f}% frente a {anterior['fecha'].strftime('%b %Y')}",
        )
    with col3:
        tarjeta_kpi(
            "Pronóstico a 1 mes",
            texto_pron,
            detalle_pron,
        )

    st.subheader("Qué conviene vigilar hoy")
    if not df_pron.empty:
        li_fin = float(df_pron.iloc[-1]["limite_inferior"])
        ls_fin = float(df_pron.iloc[-1]["limite_superior"])
        st.success(
            f"Conviene usar el rango central de **${df_pron['pronostico'].min():.2f} a "
            f"${df_pron['pronostico'].max():.2f} MXN/kg** como referencia de presupuesto para los próximos "
            f"6 meses, pero vigilar los repuntes históricos de **febrero–abril** y **agosto–septiembre** "
            f"y comparar siempre contra el precio por estado de origen (el rango orientativo al 95% llega "
            f"de ${li_fin:.2f} a ${ls_fin:.2f} MXN/kg en abril 2027)."
        )
    else:
        st.warning("No se encontró el archivo de pronóstico para generar la recomendación.")

    # Controles interactivos en portada
    col_a, col_b = st.columns([2, 1])
    with col_a:
        anios_disp = sorted(df_hist["fecha"].dt.year.unique().tolist())
        anios_sel = st.multiselect(
            "Filtrar años históricos en la gráfica",
            options=anios_disp,
            default=anios_disp,
        )
    with col_b:
        mostrar_banda = st.toggle("Banda de incertidumbre 95%", value=True)

    df_hist_vis = (
        df_hist[df_hist["fecha"].dt.year.isin(anios_sel)] if anios_sel else df_hist
    )
    fig = grafica_precio_y_pronostico(df_hist_vis, df_pron, mostrar_banda=mostrar_banda)
    st.plotly_chart(fig, use_container_width=True)
    nota_que_significa(
        "La línea verde muestra el precio mensual real del limón de Colima en centrales de abasto "
        "(SNIIM) y la línea naranja proyecta los próximos 6 meses con su banda de incertidumbre del 95%."
    )

    if not df_panel.empty:
        st.subheader("Comparación rápida: Colima vs. otro estado productor")
        otros = [e for e in sorted(df_panel["estado_nombre"].unique()) if e != "Colima"]
        if otros:
            rival = st.selectbox("Comparar precio promedio histórico de Colima contra:", options=otros)
            prom_col = float(df_panel[df_panel["estado_nombre"] == "Colima"]["precio_frec_media"].mean())
            prom_riv = float(df_panel[df_panel["estado_nombre"] == rival]["precio_frec_media"].mean())
            brecha = prom_col - prom_riv
            signo_b = "+" if brecha > 0 else ""
            b1, b2, b3 = st.columns(3)
            with b1:
                tarjeta_kpi("Promedio Colima", f"${prom_col:.2f} MXN/kg", "Serie 2024–2026")
            with b2:
                tarjeta_kpi(f"Promedio {rival}", f"${prom_riv:.2f} MXN/kg", "Mismo periodo")
            with b3:
                tarjeta_kpi("Brecha Colima vs. rival", f"{signo_b}${brecha:.2f} MXN/kg", "Diferencia promedio")


render()
