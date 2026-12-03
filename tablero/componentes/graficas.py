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
            "font": {"size": 15, "color": "#162213"},
            "x": 0.0,
            "xanchor": "left",
        },
        xaxis_title=eje_x,
        yaxis_title=eje_y,
        template="plotly_white",
        paper_bgcolor="#FFFFFF",
        plot_bgcolor="#FFFFFF",
        margin={"l": 20, "r": 32, "t": 72, "b": 56},
        legend={
            "orientation": "h",
            "yanchor": "bottom",
            "y": 1.02,
            "xanchor": "right",
            "x": 1.0,
            "bgcolor": "rgba(255,255,255,0.85)",
        },
        font={"family": "Inter, sans-serif", "size": 13, "color": "#1F2D1B"},
        hovermode="x unified",
        hoverlabel={
            "bgcolor": "#FFFFFF",
            "bordercolor": "#3F7D20",
            "font": {"size": 13, "color": "#162213"},
        },
    )
    fig.update_xaxes(showgrid=False, linecolor="#CBD8C4", zeroline=False, automargin=True)
    fig.update_yaxes(gridcolor=COLOR_GRID, zeroline=False, automargin=True)
    return fig


def grafica_precio_y_pronostico(
    df_hist: pd.DataFrame,
    df_pron: pd.DataFrame,
    mostrar_banda: bool = True,
) -> go.Figure:
    """Serie historica con area suave, linea de corte y pronostico ARIMA con banda 95%."""
    fig = go.Figure()

    fig.add_trace(
        go.Scatter(
            x=df_hist["fecha"],
            y=df_hist["precio_frec_media"],
            mode="lines+markers",
            name="Histórico Colima",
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

        if mostrar_banda:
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
                    name="Intervalo 95%",
                    hovertemplate="%{x|%b %Y}: inf. $%{y:.2f} MXN/kg<extra></extra>",
                )
            )
        fechas_con = [ultima_fecha, *df_pron["fecha"].tolist()]
        valores_con = [ultimo_precio, *df_pron["pronostico"].tolist()]
        fig.add_trace(
            go.Scatter(
                x=fechas_con,
                y=valores_con,
                mode="lines+markers",
                name="Pronóstico ARIMA(2,0,0)",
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
        titulo="Precio histórico de Colima y pronóstico ARIMA(2,0,0)",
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
            name="Rango mín–máx entre años",
            hovertemplate="%{x}: mín $%{y:.2f} MXN/kg<extra></extra>",
        )
    )
    fig.add_trace(
        go.Scatter(
            x=resumen["mes_nombre"],
            y=resumen["promedio"],
            mode="lines+markers+text",
            name="Promedio mensual",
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
        annotation_text=f"Promedio: ${media_global:.2f}",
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
        eje_x=f"PC1: Escala productiva, cotizaciones y calidez ({var_pc1:.1f}%)",
        eje_y=f"PC2: Lluvias y temperatura mínima ({var_pc2:.1f}%)",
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
    fig.update_xaxes(range=[0, max_x * 1.32], showgrid=True, gridcolor=COLOR_GRID)
    fig.update_yaxes(showgrid=False)
    fig.update_layout(hovermode="closest", showlegend=False)
    return _estilo_base(
        fig,
        titulo=f"Perfil comparado entre estados en {etiqueta_var.lower()} (promedio y rango)",
        eje_x=f"{etiqueta_var} ({unidad})",
        eje_y="Estado productor",
    )


def grafica_motivos_cuarentena(df_cua: pd.DataFrame) -> go.Figure:
    """Diagrama de Sankey: Puerta de Calidad -> Fuente -> Motivo de cuarentena."""
    tmp = df_cua.copy()
    tmp["fuente_limpia"] = tmp["fuente"].fillna("otra").map(
        lambda f: "SNIIM diario" if "sniim" in str(f).lower() else "Integrado histórico"
    )
    tmp["motivo_limpio"] = tmp["motivo"].fillna("Sin motivo").map(
        lambda m: "Clima faltante (histórico)"
        if "clima" in str(m).lower()
        else ("Orden lógico de precios" if "orden_precios" in str(m).lower() else str(m)[:40])
    )

    por_fuente = tmp.groupby("fuente_limpia", as_index=False).size()
    por_par = tmp.groupby(["fuente_limpia", "motivo_limpio"], as_index=False).size()
    total = int(len(tmp))

    fuentes = por_fuente["fuente_limpia"].tolist()
    motivos = por_par["motivo_limpio"].unique().tolist()

    nodos = [f"Puerta Pandera ({total} en cuarentena)", *fuentes, *motivos]
    idx = {nombre: i for i, nombre in enumerate(nodos)}

    colores_nodos = ["#1B3B14"]
    for f in fuentes:
        colores_nodos.append("#D97706" if "Integrado" in f else "#2F6B1A")
    for m in motivos:
        colores_nodos.append("#F59E0B" if "Clima" in m else "#4F8F28")

    sources: list[int] = []
    targets: list[int] = []
    values: list[int] = []
    link_colors: list[str] = []

    for _, row in por_fuente.iterrows():
        f = row["fuente_limpia"]
        sources.append(0)
        targets.append(idx[f])
        values.append(int(row["size"]))
        link_colors.append(
            "rgba(217, 119, 6, 0.28)" if "Integrado" in f else "rgba(47, 107, 26, 0.32)"
        )

    for _, row in por_par.iterrows():
        f = row["fuente_limpia"]
        m = row["motivo_limpio"]
        sources.append(idx[f])
        targets.append(idx[m])
        values.append(int(row["size"]))
        link_colors.append(
            "rgba(245, 158, 11, 0.26)" if "Clima" in m else "rgba(79, 143, 40, 0.34)"
        )

    fig = go.Figure(
        data=[
            go.Sankey(
                arrangement="snap",
                node={
                    "pad": 22,
                    "thickness": 22,
                    "line": {"color": "#FFFFFF", "width": 1.5},
                    "label": nodos,
                    "color": colores_nodos,
                },
                link={
                    "source": sources,
                    "target": targets,
                    "value": values,
                    "color": link_colors,
                    "hovertemplate": "%{source.label} → %{target.label}: <b>%{value} registros</b><extra></extra>",
                },
            )
        ]
    )
    fig.update_layout(
        title={
            "text": "<b>Flujo de aislamiento en cuarentena: Puerta Pandera → Fuente → Motivo</b>",
            "font": {"size": 15, "color": "#162213"},
            "x": 0.0,
            "xanchor": "left",
        },
        font={"family": "Inter, sans-serif", "size": 13, "color": "#162213"},
        height=310,
        margin={"l": 16, "r": 16, "t": 54, "b": 18},
        paper_bgcolor="#FFFFFF",
    )
    return fig


def grafica_linea_tiempo_capturas(df_bit: pd.DataFrame) -> go.Figure:
    """Linea de tiempo limpia de capturas por fuente sin solapamiento de leyenda."""
    etiquetas_res = {"ok": "Exitosa (ok)", "no_disponible": "SIAP 2026 no publicado", "error": "Error"}

    tmp = df_bit.copy()
    tmp["estado_legible"] = tmp["resultado"].map(lambda r: etiquetas_res.get(str(r), str(r)))
    colores_legibles = {
        "Exitosa (ok)": COLOR_PRIMARIO,
        "SIAP 2026 no publicado": COLOR_ACENTO,
        "Error": "#DC2626",
    }

    fig = px.scatter(
        tmp,
        x="fecha_utc",
        y="fuente",
        color="estado_legible",
        color_discrete_map=colores_legibles,
        labels={
            "fecha_utc": "Fecha de captura (UTC)",
            "fuente": "Fuente pública",
            "estado_legible": "",
        },
    )
    fig.update_traces(
        marker={"size": 13, "opacity": 0.9, "line": {"width": 1.6, "color": "#FFFFFF"}},
        hovertemplate="<b>%{y}</b><br>%{x|%d %b %Y %H:%M UTC}<extra></extra>",
    )
    fig = _estilo_base(
        fig,
        titulo="Historial de capturas registradas por fuente en Capa Bronce",
        eje_x="Fecha de captura (UTC)",
        eje_y="Fuente pública",
    )
    fig.update_layout(
        height=340,
        hovermode="closest",
        legend_title_text="",
        margin={"l": 20, "r": 24, "t": 78, "b": 60},
    )
    return fig


def grafica_gauge_completitud_oro(global_pct: float) -> go.Figure:
    """Velocimetro ejecutivo (Gauge) de completitud global de Capa Oro vs. umbral 95%."""
    fig = go.Figure(
        go.Indicator(
            mode="gauge+number+delta",
            value=global_pct,
            number={"suffix": "%", "font": {"size": 36, "color": "#162213"}},
            delta={"reference": 95.0, "suffix": "% vs meta", "increasing": {"color": COLOR_PRIMARIO}},
            title={"text": "<b>Completitud global Capa Oro</b>", "font": {"size": 15, "color": "#162213"}},
            gauge={
                "axis": {"range": [0, 100], "tickwidth": 1, "tickcolor": "#64748B"},
                "bar": {"color": COLOR_PRIMARIO, "thickness": 0.65},
                "bgcolor": "#F4F7F1",
                "borderwidth": 0,
                "steps": [
                    {"range": [0, 80], "color": "#FEE2E2"},
                    {"range": [80, 95], "color": "#FEF3C7"},
                    {"range": [95, 100], "color": "#DCFCE7"},
                ],
                "threshold": {
                    "line": {"color": "#DC2626", "width": 3},
                    "thickness": 0.85,
                    "value": 95.0,
                },
            },
        )
    )
    fig.update_layout(
        height=300,
        margin={"l": 24, "r": 24, "t": 54, "b": 18},
        paper_bgcolor="#FFFFFF",
        font={"family": "Inter, sans-serif"},
    )
    return fig


def grafica_completitud_oro(df_comp: pd.DataFrame, umbral_filtro: float = 100.0) -> go.Figure:
    """Grafica limpia de burbujas/progreso enfocada en columnas con faltantes (sin recortes)."""
    sub = df_comp[df_comp["completitud_pct"] <= umbral_filtro].copy()
    if sub.empty:
        sub = df_comp.head(5).copy()
    sub = sub.head(10).iloc[::-1]

    fig = go.Figure()
    # Fondo de pista al 100% para dar efecto de barra de progreso ejecutiva
    fig.add_trace(
        go.Scatter(
            x=[100] * len(sub),
            y=sub["columna"],
            mode="markers",
            marker={"size": 1, "opacity": 0},
            showlegend=False,
            hoverinfo="skip",
        )
    )
    for _, row in sub.iterrows():
        pct = float(row["completitud_pct"])
        color = COLOR_PRIMARIO if pct >= 95.0 else COLOR_ACENTO
        fig.add_trace(
            go.Scatter(
                x=[0, 100],
                y=[row["columna"], row["columna"]],
                mode="lines",
                line={"color": "#EDF2EA", "width": 10},
                showlegend=False,
                hoverinfo="skip",
            )
        )
        fig.add_trace(
            go.Scatter(
                x=[0, pct],
                y=[row["columna"], row["columna"]],
                mode="lines",
                line={"color": color, "width": 10},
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
            customdata=sub[["faltantes"]],
            hovertemplate="<b>%{y}</b><br>Completitud: %{x:.2f}% (%{customdata[0]} faltantes)<extra></extra>",
        )
    )
    fig.add_vline(
        x=95.0,
        line_dash="dash",
        line_color="#DC2626",
        line_width=1.8,
        annotation_text="Meta 95%",
        annotation_position="top left",
    )
    fig = _estilo_base(
        fig,
        titulo="Columnas con menor completitud en Capa Oro (rezagos estructurales)",
        eje_x="Completitud (%)",
        eje_y="",
    )
    fig.update_xaxes(range=[0, 118], showgrid=True, gridcolor=COLOR_GRID)
    fig.update_yaxes(showgrid=False)
    fig.update_layout(height=max(280, 42 * len(sub) + 90), hovermode="closest")
    return fig
