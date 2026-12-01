"""Graficas interactivas Plotly reutilizables con paleta sobria verde-limon."""

from __future__ import annotations

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

from tablero.datos import MESES_ES

COLOR_PRIMARIO = "#3F7D20"
COLOR_SECUNDARIO = "#72B01D"
COLOR_ACENTO = "#D97706"
COLOR_BANDA = "rgba(217, 119, 6, 0.20)"
COLOR_GRIS = "#4B5563"

PALETA_ESTADOS = {
    "Colima": "#3F7D20",
    "Guerrero": "#B45309",
    "Michoacán": "#1D4ED8",
    "Sinaloa": "#6B7280",
    "Yucatán": "#7C3AED",
}


def _estilo_base(fig: go.Figure, titulo: str, eje_x: str, eje_y: str) -> go.Figure:
    fig.update_layout(
        title={"text": titulo, "font": {"size": 17, "color": "#1B2418"}},
        xaxis_title=eje_x,
        yaxis_title=eje_y,
        template="plotly_white",
        margin={"l": 20, "r": 20, "t": 58, "b": 36},
        legend={"orientation": "h", "yanchor": "bottom", "y": -0.28, "xanchor": "center", "x": 0.5},
        font={"family": "sans-serif", "size": 13, "color": "#1B2418"},
        hovermode="x unified",
    )
    return fig


def grafica_precio_y_pronostico(
    df_hist: pd.DataFrame, df_pron: pd.DataFrame
) -> go.Figure:
    """Serie historica de Colima junto con el pronostico ARIMA(2,0,0) y banda al 95%."""
    fig = go.Figure()

    fig.add_trace(
        go.Scatter(
            x=df_hist["fecha"],
            y=df_hist["precio_frec_media"],
            mode="lines+markers",
            name="Precio histórico Colima (MXN/kg)",
            line={"color": COLOR_PRIMARIO, "width": 2.8},
            marker={"size": 6},
            hovertemplate="%{x|%b %Y}: $%{y:.2f} MXN/kg<extra></extra>",
        )
    )

    if not df_pron.empty:
        # Banda de intervalo al 95%
        fig.add_trace(
            go.Scatter(
                x=df_pron["fecha"],
                y=df_pron["limite_superior"],
                mode="lines",
                line={"width": 0},
                showlegend=False,
                hoverinfo="skip",
            )
        )
        fig.add_trace(
            go.Scatter(
                x=df_pron["fecha"],
                y=df_pron["limite_inferior"],
                mode="lines",
                line={"width": 0},
                fill="tonexty",
                fillcolor=COLOR_BANDA,
                name="Intervalo de predicción 95% (MXN/kg)",
                hovertemplate="%{x|%b %Y}: límite inf. $%{y:.2f} MXN/kg<extra></extra>",
            )
        )
        fig.add_trace(
            go.Scatter(
                x=df_pron["fecha"],
                y=df_pron["pronostico"],
                mode="lines+markers",
                name="Pronóstico ARIMA(2,0,0) (MXN/kg)",
                line={"color": COLOR_ACENTO, "width": 2.8, "dash": "dash"},
                marker={"size": 7, "symbol": "diamond"},
                hovertemplate="%{x|%b %Y}: $%{y:.2f} MXN/kg<extra></extra>",
            )
        )

    return _estilo_base(
        fig,
        titulo="El precio de Colima se proyecta estable entre $21.23 y $22.78 MXN/kg en los próximos 6 meses",
        eje_x="Mes",
        eje_y="Precio frecuente (MXN/kg)",
    )


def grafica_estacionalidad_mensual(df_hist: pd.DataFrame) -> go.Figure:
    """Promedio mensual por mes calendario para la serie historica de Colima."""
    tmp = df_hist.copy()
    tmp["mes"] = tmp["fecha"].dt.month
    resumen = (
        tmp.groupby("mes", as_index=False)["precio_frec_media"]
        .agg(promedio="mean", n="count")
        .sort_values("mes")
    )
    resumen["mes_nombre"] = resumen["mes"].map(MESES_ES)

    fig = px.bar(
        resumen,
        x="mes_nombre",
        y="promedio",
        text=resumen["promedio"].map(lambda v: f"${v:.1f}"),
        color_discrete_sequence=[COLOR_SECUNDARIO],
        custom_data=["n"],
    )
    fig.update_traces(
        textposition="outside",
        hovertemplate="%{x}: promedio $%{y:.2f} MXN/kg (n=%{customdata[0]} años)<extra></extra>",
    )
    return _estilo_base(
        fig,
        titulo="Los repuntes históricos aparecen en febrero–abril y agosto–septiembre, sin patrón fijo anual",
        eje_x="Mes calendario",
        eje_y="Precio promedio histórico (MXN/kg)",
    )


def grafica_pca_estados(
    df_pca: pd.DataFrame, var_pc1: float, var_pc2: float
) -> go.Figure:
    """Mapa de perfiles PC1 vs PC2 por estado productor."""
    fig = px.scatter(
        df_pca,
        x="PC1",
        y="PC2",
        color="estado_nombre",
        color_discrete_map=PALETA_ESTADOS,
        hover_data={
            "anio_mes": True,
            "precio_frec_media": ":.2f",
            "produccion_ton": ":,.0f",
            "temp_media_c": ":.1f",
            "precipitacion_mm": ":.1f",
            "estado_nombre": False,
        },
        labels={
            "estado_nombre": "Estado",
            "anio_mes": "Año-mes",
            "precio_frec_media": "Precio (MXN/kg)",
            "produccion_ton": "Producción (ton)",
            "temp_media_c": "Temp. media (°C)",
            "precipitacion_mm": "Precipitación (mm)",
        },
    )
    fig.update_traces(marker={"size": 9, "opacity": 0.82, "line": {"width": 0.8, "color": "white"}})
    fig.add_hline(y=0, line_dash="dot", line_color="#9CA3AF")
    fig.add_vline(x=0, line_dash="dot", line_color="#9CA3AF")
    fig.update_layout(hovermode="closest")
    return _estilo_base(
        fig,
        titulo="Cada estado ocupa una zona distinta por escala productiva (PC1) y clima (PC2)",
        eje_x=f"PC1: Escala productiva, cotizaciones y calidez ({var_pc1:.1f}% varianza)",
        eje_y=f"PC2: Lluvias y temperatura mínima ({var_pc2:.1f}% varianza)",
    )


def grafica_comparador_estados(
    df_panel: pd.DataFrame, variable: str, etiqueta_var: str, unidad: str
) -> go.Figure:
    """Comparador por estado para la variable seleccionada."""
    resumen = (
        df_panel.groupby("estado_nombre", as_index=False)[variable]
        .mean()
        .sort_values(variable, ascending=False)
    )
    fig = px.bar(
        resumen,
        x="estado_nombre",
        y=variable,
        color="estado_nombre",
        color_discrete_map=PALETA_ESTADOS,
        text=resumen[variable].map(lambda v: f"{v:,.1f}"),
    )
    fig.update_traces(textposition="outside", showlegend=False)
    return _estilo_base(
        fig,
        titulo=f"Diferencias entre estados productores en {etiqueta_var.lower()}",
        eje_x="Estado productor",
        eje_y=f"{etiqueta_var} ({unidad})",
    )


def grafica_motivos_cuarentena(df_cua: pd.DataFrame) -> go.Figure:
    """Barras horizontales con los motivos mas frecuentes de cuarentena."""
    conteo = (
        df_cua["motivo"]
        .fillna("Sin motivo especificado")
        .value_counts()
        .reset_index()
    )
    conteo.columns = ["motivo", "registros"]
    conteo["motivo_corto"] = conteo["motivo"].str.slice(0, 58)

    fig = px.bar(
        conteo,
        x="registros",
        y="motivo_corto",
        orientation="h",
        text="registros",
        color_discrete_sequence=[COLOR_ACENTO],
        hover_data={"motivo": True, "motivo_corto": False},
    )
    fig.update_traces(textposition="outside")
    return _estilo_base(
        fig,
        titulo="Los registros rechazados se aíslan con motivo explícito antes de llegar a Capa Oro",
        eje_x="Registros en cuarentena (conteo)",
        eje_y="Motivo de rechazo",
    )


def grafica_linea_tiempo_capturas(df_bit: pd.DataFrame) -> go.Figure:
    """Linea de tiempo de capturas por fuente (SNIIM, SIAP, Clima) y resultado."""
    colores_res = {"ok": COLOR_PRIMARIO, "no_disponible": "#D97706", "error": "#DC2626"}
    fig = px.scatter(
        df_bit,
        x="fecha_utc",
        y="fuente",
        color="resultado",
        color_discrete_map=colores_res,
        labels={"fecha_utc": "Fecha de captura (UTC)", "fuente": "Fuente", "resultado": "Resultado"},
    )
    fig.update_traces(marker={"size": 10, "opacity": 0.85})
    fig.update_layout(hovermode="closest")
    return _estilo_base(
        fig,
        titulo="Historial de capturas registradas por fuente en Capa Bronce",
        eje_x="Fecha (UTC)",
        eje_y="Fuente pública",
    )


def grafica_completitud_oro(df_comp: pd.DataFrame) -> go.Figure:
    """Muestra las columnas con menor completitud y el umbral del 95%."""
    # Para legibilidad en movil/proyector, mostrar las 12 columnas con menor completitud
    sub = df_comp.head(12).copy()
    fig = px.bar(
        sub,
        x="completitud_pct",
        y="columna",
        orientation="h",
        text=sub["completitud_pct"].map(lambda v: f"{v:.1f}%"),
        color_discrete_sequence=[COLOR_PRIMARIO],
    )
    fig.add_vline(x=95.0, line_dash="dash", line_color="#DC2626", annotation_text="Umbral 95%")
    fig.update_traces(textposition="outside")
    fig.update_xaxes(range=[0, 108])
    return _estilo_base(
        fig,
        titulo="Columnas con datos faltantes en Capa Oro (todas las demás están al 100%)",
        eje_x="Completitud (%)",
        eje_y="Columna",
    )
