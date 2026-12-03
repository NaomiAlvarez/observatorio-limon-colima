"""Graficas interactivas Plotly de nivel ejecutivo con paleta sobria verde-limon."""

from __future__ import annotations

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

from tablero.datos import MESES_ES

COLOR_PRIMARIO = "#2F6B1A"
COLOR_SECUNDARIO = "#65A30D"
COLOR_AREA_HIST = "rgba(47, 107, 26, 0.10)"
COLOR_ACENTO = "#D97706"
COLOR_BANDA = "rgba(217, 119, 6, 0.18)"
COLOR_BANDA_EST = "rgba(101, 163, 13, 0.18)"
COLOR_GRIS = "#64748B"
COLOR_GRID = "#E6EEE1"

PALETA_ESTADOS = {
    "Colima": "#2F6B1A",
    "Guerrero": "#C2410C",
    "Michoacán": "#1D4ED8",
    "Sinaloa": "#475569",
    "Yucatán": "#7C3AED",
}


def _estilo_base(fig: go.Figure, titulo: str, eje_x: str, eje_y: str) -> go.Figure:
    fig.update_layout(
        title={
            "text": f"<b>{titulo}</b>",
            "font": {"size": 16, "color": "#162213"},
            "x": 0.0,
            "xanchor": "left",
        },
        xaxis_title=eje_x,
        yaxis_title=eje_y,
        template="plotly_white",
        paper_bgcolor="#FFFFFF",
        plot_bgcolor="#FFFFFF",
        margin={"l": 18, "r": 24, "t": 56, "b": 42},
        legend={
            "orientation": "h",
            "yanchor": "bottom",
            "y": -0.26,
            "xanchor": "center",
            "x": 0.5,
            "bgcolor": "rgba(255,255,255,0.8)",
        },
        font={"family": "Inter, sans-serif", "size": 13, "color": "#1F2D1B"},
        hovermode="x unified",
        hoverlabel={
            "bgcolor": "#FFFFFF",
            "bordercolor": "#3F7D20",
            "font": {"size": 13, "color": "#162213"},
        },
    )
    fig.update_xaxes(showgrid=False, linecolor="#CBD8C4", zeroline=False)
    fig.update_yaxes(gridcolor=COLOR_GRID, zeroline=False)
    return fig


def grafica_precio_y_pronostico(
    df_hist: pd.DataFrame, df_pron: pd.DataFrame
) -> go.Figure:
    """Serie historica con area suave, linea de corte y pronostico ARIMA con banda 95%."""
    fig = go.Figure()

    fig.add_trace(
        go.Scatter(
            x=df_hist["fecha"],
            y=df_hist["precio_frec_media"],
            mode="lines+markers",
            name="Precio histórico Colima (MXN/kg)",
            line={"color": COLOR_PRIMARIO, "width": 3, "shape": "spline", "smoothing": 0.45},
            marker={"size": 6, "color": COLOR_PRIMARIO, "line": {"width": 1.5, "color": "#FFFFFF"}},
            fill="tozeroy",
            fillcolor=COLOR_AREA_HIST,
            hovertemplate="%{x|%b %Y}: <b>$%{y:.2f} MXN/kg</b><extra></extra>",
        )
    )

    if not df_pron.empty:
        ultima_fecha = df_hist["fecha"].iloc[-1]
        ultimo_precio = float(df_hist["precio_frec_media"].iloc[-1])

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
                name="Banda de predicción 95% (MXN/kg)",
                hovertemplate="%{x|%b %Y}: rango inf. $%{y:.2f} MXN/kg<extra></extra>",
            )
        )
        # Conectar suavemente el ultimo dato historico con el pronostico
        fechas_con = [ultima_fecha, *df_pron["fecha"].tolist()]
        valores_con = [ultimo_precio, *df_pron["pronostico"].tolist()]
        fig.add_trace(
            go.Scatter(
                x=fechas_con,
                y=valores_con,
                mode="lines+markers",
                name="Pronóstico ARIMA(2,0,0) (MXN/kg)",
                line={"color": COLOR_ACENTO, "width": 3, "dash": "dash"},
                marker={"size": 7, "symbol": "diamond", "color": COLOR_ACENTO},
                hovertemplate="%{x|%b %Y}: <b>$%{y:.2f} MXN/kg</b><extra></extra>",
            )
        )
        fig.add_vline(
            x=ultima_fecha,
            line_dash="dot",
            line_color="#94A3B8",
            line_width=1.5,
        )

    return _estilo_base(
        fig,
        titulo="El precio de Colima se proyecta estable entre $21.23 y $22.78 MXN/kg en los próximos 6 meses",
        eje_x="Mes",
        eje_y="Precio frecuente (MXN/kg)",
    )


def grafica_estacionalidad_mensual(df_hist: pd.DataFrame) -> go.Figure:
    """Curva suavizada con banda min-max por mes calendario y promedio anual."""
    tmp = df_hist.copy()
    tmp["mes"] = tmp["fecha"].dt.month
    resumen = (
        tmp.groupby("mes", as_index=False)["precio_frec_media"]
        .agg(promedio="mean", minimo="min", maximo="max", n="count")
        .sort_values("mes")
    )
    resumen["mes_nombre"] = resumen["mes"].map(MESES_ES)
    media_global = float(df_hist["precio_frec_media"].mean())

    fig = go.Figure()
    fig.add_trace(
        go.Scatter(
            x=resumen["mes_nombre"],
            y=resumen["maximo"],
            mode="lines",
            line={"width": 0},
            showlegend=False,
            hoverinfo="skip",
        )
    )
    fig.add_trace(
        go.Scatter(
            x=resumen["mes_nombre"],
            y=resumen["minimo"],
            mode="lines",
            line={"width": 0},
            fill="tonexty",
            fillcolor=COLOR_BANDA_EST,
            name="Rango observado entre años (mín–máx)",
            hovertemplate="%{x}: mín $%{y:.2f} MXN/kg<extra></extra>",
        )
    )
    fig.add_trace(
        go.Scatter(
            x=resumen["mes_nombre"],
            y=resumen["promedio"],
            mode="lines+markers+text",
            name="Promedio mensual (MXN/kg)",
            line={"color": COLOR_PRIMARIO, "width": 3, "shape": "spline", "smoothing": 0.5},
            marker={"size": 9, "color": COLOR_PRIMARIO, "line": {"width": 2, "color": "#FFFFFF"}},
            text=resumen["promedio"].map(lambda v: f"${v:.1f}"),
            textposition="top center",
            textfont={"size": 11, "color": "#162213"},
            customdata=resumen[["minimo", "maximo", "n"]],
            hovertemplate=(
                "%{x}: promedio <b>$%{y:.2f} MXN/kg</b><br>"
                "Rango: $%{customdata[0]:.2f} – $%{customdata[1]:.2f} (n=%{customdata[2]} años)"
                "<extra></extra>"
            ),
        )
    )
    fig.add_hline(
        y=media_global,
        line_dash="dot",
        line_color=COLOR_ACENTO,
        annotation_text=f"Promedio general: ${media_global:.2f}",
        annotation_position="bottom right",
    )
    return _estilo_base(
        fig,
        titulo="Repuntes históricos en feb–abr y ago–sep, con amplia variación entre años",
        eje_x="Mes calendario",
        eje_y="Precio histórico (MXN/kg)",
    )


def grafica_pca_estados(
    df_pca: pd.DataFrame, var_pc1: float, var_pc2: float
) -> go.Figure:
    """Mapa de perfiles PC1 vs PC2 con centroides destacados por estado."""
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
    fig.update_traces(marker={"size": 9, "opacity": 0.72, "line": {"width": 0.9, "color": "#FFFFFF"}})

    # Agregar centroides por estado para lectura inmediata en proyector
    centroides = df_pca.groupby("estado_nombre", as_index=False)[["PC1", "PC2"]].mean()
    for _, row in centroides.iterrows():
        est = row["estado_nombre"]
        fig.add_trace(
            go.Scatter(
                x=[row["PC1"]],
                y=[row["PC2"]],
                mode="markers+text",
                marker={
                    "size": 16,
                    "symbol": "star",
                    "color": PALETA_ESTADOS.get(est, COLOR_PRIMARIO),
                    "line": {"width": 1.8, "color": "#FFFFFF"},
                },
                text=[est],
                textposition="top center",
                textfont={"size": 12, "color": "#162213"},
                showlegend=False,
                hovertemplate=f"<b>Centroide {est}</b><br>PC1: %{{x:.2f}} | PC2: %{{y:.2f}}<extra></extra>",
            )
        )

    fig.add_hline(y=0, line_dash="dot", line_color="#CBD5E1")
    fig.add_vline(x=0, line_dash="dot", line_color="#CBD5E1")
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
    """Cleveland Dot Plot (Lollipop + rango min-max) por estado productor."""
    resumen = (
        df_panel.groupby("estado_nombre", as_index=False)[variable]
        .agg(promedio="mean", minimo="min", maximo="max")
        .sort_values("promedio", ascending=True)
    )

    fig = go.Figure()
    for _, row in resumen.iterrows():
        est = row["estado_nombre"]
        color = PALETA_ESTADOS.get(est, COLOR_GRIS)
        # Segmento de rango min -> max
        fig.add_trace(
            go.Scatter(
                x=[row["minimo"], row["maximo"]],
                y=[est, est],
                mode="lines",
                line={"color": color, "width": 5},
                opacity=0.28,
                showlegend=False,
                hoverinfo="skip",
            )
        )
        # Tallo desde 0 hasta promedio
        fig.add_trace(
            go.Scatter(
                x=[0, row["promedio"]],
                y=[est, est],
                mode="lines",
                line={"color": color, "width": 2.2},
                showlegend=False,
                hoverinfo="skip",
            )
        )

    fig.add_trace(
        go.Scatter(
            x=resumen["promedio"],
            y=resumen["estado_nombre"],
            mode="markers+text",
            marker={
                "size": 15,
                "color": [PALETA_ESTADOS.get(e, COLOR_PRIMARIO) for e in resumen["estado_nombre"]],
                "line": {"width": 2.2, "color": "#FFFFFF"},
            },
            text=resumen["promedio"].map(lambda v: f"  {v:,.1f} {unidad}"),
            textposition="middle right",
            textfont={"size": 12, "color": "#162213"},
            name=f"Promedio ({unidad})",
            customdata=resumen[["minimo", "maximo"]],
            hovertemplate=(
                "<b>%{y}</b><br>Promedio: %{x:,.2f} "
                + unidad
                + "<br>Rango observado: %{customdata[0]:,.1f} – %{customdata[1]:,.1f} "
                + unidad
                + "<extra></extra>"
            ),
        )
    )
    max_x = float(resumen["maximo"].max()) if not resumen.empty else 1.0
    fig.update_xaxes(range=[0, max_x * 1.22], showgrid=True, gridcolor=COLOR_GRID)
    fig.update_yaxes(showgrid=False)
    fig.update_layout(hovermode="closest", showlegend=False)
    return _estilo_base(
        fig,
        titulo=f"Perfil comparado entre estados en {etiqueta_var.lower()} (promedio y rango)",
        eje_x=f"{etiqueta_var} ({unidad})",
        eje_y="Estado productor",
    )


def grafica_motivos_cuarentena(df_cua: pd.DataFrame) -> go.Figure:
    """Grafica de dona ejecutiva con los motivos de cuarentena y total al centro."""
    conteo = (
        df_cua["motivo"]
        .fillna("Sin motivo especificado")
        .value_counts()
        .reset_index()
    )
    conteo.columns = ["motivo", "registros"]
    conteo["motivo_corto"] = conteo["motivo"].map(
        lambda m: "Clima faltante (histórico integrado)"
        if "clima" in str(m).lower()
        else ("Orden lógico de precios (SNIIM)" if "orden_precios" in str(m).lower() else str(m)[:42])
    )
    agrupado = conteo.groupby("motivo_corto", as_index=False)["registros"].sum()
    total = int(agrupado["registros"].sum())

    fig = go.Figure(
        data=[
            go.Pie(
                labels=agrupado["motivo_corto"],
                values=agrupado["registros"],
                hole=0.58,
                marker={"colors": ["#D97706", "#2F6B1A", "#475569", "#94A3B8"]},
                textinfo="percent+value",
                textfont={"size": 13},
                hovertemplate="<b>%{label}</b><br>Registros: %{value} (%{percent})<extra></extra>",
            )
        ]
    )
    fig.add_annotation(
        text=f"<b>{total}</b><br><span style='font-size:12px;color:#53664C'>aislados</span>",
        x=0.5,
        y=0.5,
        font={"size": 22, "color": "#162213"},
        showarrow=False,
    )
    fig.update_layout(
        title={
            "text": "<b>Distribución de registros enviados a cuarentena por motivo</b>",
            "font": {"size": 16, "color": "#162213"},
            "x": 0.0,
            "xanchor": "left",
        },
        template="plotly_white",
        margin={"l": 16, "r": 16, "t": 54, "b": 36},
        legend={"orientation": "h", "yanchor": "bottom", "y": -0.18, "xanchor": "center", "x": 0.5},
        font={"family": "Inter, sans-serif", "size": 13, "color": "#1F2D1B"},
    )
    return fig


def grafica_linea_tiempo_capturas(df_bit: pd.DataFrame) -> go.Figure:
    """Linea de tiempo de capturas por fuente (SNIIM, SIAP, Clima) y resultado."""
    colores_res = {"ok": COLOR_PRIMARIO, "no_disponible": COLOR_ACENTO, "error": "#DC2626"}
    fig = px.scatter(
        df_bit,
        x="fecha_utc",
        y="fuente",
        color="resultado",
        color_discrete_map=colores_res,
        labels={"fecha_utc": "Fecha de captura (UTC)", "fuente": "Fuente", "resultado": "Resultado"},
    )
    fig.update_traces(marker={"size": 11, "opacity": 0.88, "line": {"width": 1.2, "color": "#FFFFFF"}})
    fig.update_layout(hovermode="closest")
    return _estilo_base(
        fig,
        titulo="Historial de capturas registradas por fuente en Capa Bronce",
        eje_x="Fecha (UTC)",
        eje_y="Fuente pública",
    )


def grafica_completitud_oro(df_comp: pd.DataFrame) -> go.Figure:
    """Grafica Lollipop horizontal de completitud por columna frente al umbral del 95%."""
    sub = df_comp.head(12).copy().iloc[::-1]

    fig = go.Figure()
    for _, row in sub.iterrows():
        pct = float(row["completitud_pct"])
        color = COLOR_PRIMARIO if pct >= 95.0 else COLOR_ACENTO
        fig.add_trace(
            go.Scatter(
                x=[0, pct],
                y=[row["columna"], row["columna"]],
                mode="lines",
                line={"color": color, "width": 3},
                opacity=0.45,
                showlegend=False,
                hoverinfo="skip",
            )
        )

    fig.add_trace(
        go.Scatter(
            x=sub["completitud_pct"],
            y=sub["columna"],
            mode="markers+text",
            marker={
                "size": 13,
                "color": [COLOR_PRIMARIO if v >= 95.0 else COLOR_ACENTO for v in sub["completitud_pct"]],
                "line": {"width": 2, "color": "#FFFFFF"},
            },
            text=sub["completitud_pct"].map(lambda v: f"  {v:.1f}%"),
            textposition="middle right",
            textfont={"size": 12, "color": "#162213"},
            showlegend=False,
            hovertemplate="<b>%{y}</b>: %{x:.2f}% completo<extra></extra>",
        )
    )
    fig.add_vline(
        x=95.0,
        line_dash="dash",
        line_color="#DC2626",
        annotation_text="Umbral 95%",
        annotation_position="top right",
    )
    fig.update_xaxes(range=[0, 114], showgrid=True, gridcolor=COLOR_GRID)
    fig.update_yaxes(showgrid=False)
    fig.update_layout(hovermode="closest")
    return _estilo_base(
        fig,
        titulo="Completitud por columna en Capa Oro (todas las demás están al 100%)",
        eje_x="Completitud (%)",
        eje_y="Columna",
    )
