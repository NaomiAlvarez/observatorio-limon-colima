"""Vista 4: Calidad de los datos, cuarentena, capturas y descarga CC BY 4.0."""

from __future__ import annotations

import pandas as pd
import streamlit as st

from tablero.componentes.graficas import (
    grafica_completitud_oro,
    grafica_linea_tiempo_capturas,
    grafica_motivos_cuarentena,
)
from tablero.componentes.tarjetas import nota_que_significa, tarjeta_kpi
from tablero.datos import (
    cargar_bitacoras_captura,
    cargar_completitud_oro,
    cargar_conteo_puerta_calidad,
    cargar_cuarentena_integrado,
    cargar_cuarentena_sniim,
    cargar_serie_colima,
    listar_datasets_entrega,
)


def render() -> None:
    st.title("Calidad de los datos (por qué confiar)")
    st.caption(
        "Transparencia operativa: qué pasó la puerta de calidad Pandera, qué se envió a cuarentena, "
        "cuándo se capturó cada fuente y qué limitaciones tiene la serie."
    )

    df_colima = cargar_serie_colima()
    n_periodos = len(df_colima)
    if 0 < n_periodos < 36:
        st.warning(
            f"**Aviso de longitud de serie:** la serie mensual de Colima tiene actualmente "
            f"**{n_periodos} periodos** (menor al mínimo ideal de 36 meses para 3 ciclos anuales completos). "
            f"Por eso los pronósticos y patrones mensuales se presentan con bandas de incertidumbre explícitas."
        )

    conteos = cargar_conteo_puerta_calidad()
    global_pct, df_comp = cargar_completitud_oro()

    c1, c2, c3 = st.columns(3)
    with c1:
        tarjeta_kpi(
            "Registros validados (Plata)",
            f"{conteos['total_validados']:,}",
            f"SNIIM diario: {conteos['sniim_validados']:,} · Integrado: {conteos['integrado_validados']:,}",
        )
    with c2:
        tarjeta_kpi(
            "Enviados a cuarentena",
            f"{conteos['total_cuarentena']:,}",
            f"SNIIM: {conteos['sniim_cuarentena']:,} · Integrado histórico: {conteos['integrado_cuarentena']:,}",
        )
    with c3:
        tarjeta_kpi(
            "Completitud Capa Oro",
            f"{global_pct:.2f}%",
            "Meta Sello TDL: >= 95.0%",
        )

    st.subheader("Motivos de cuarentena (nunca borramos errores en silencio)")
    df_cua_sniim = cargar_cuarentena_sniim()
    df_cua_int = cargar_cuarentena_integrado()
    partes_cua = []
    for df_c in (df_cua_sniim, df_cua_int):
        if not df_c.empty and "motivo" in df_c.columns:
            partes_cua.append(df_c[["fuente", "fecha_cuarentena", "motivo"]].copy())

    if not partes_cua:
        st.info("No hay registros en cuarentena en este momento.")
    else:
        df_cua_all = pd.concat(partes_cua, ignore_index=True)
        fig_cua = grafica_motivos_cuarentena(df_cua_all)
        st.plotly_chart(fig_cua, use_container_width=True)
        nota_que_significa(
            "Cada registro que viola una regla lógica (por ejemplo, precio mínimo mayor al máximo "
            "en SNIIM o clima faltante en corridas históricas) queda archivado en `data/cuarentena/` "
            "con su motivo y fecha, sin contaminar los promedios ni el pronóstico."
        )

    st.subheader("Línea de tiempo de capturas por fuente")
    df_bit = cargar_bitacoras_captura()
    if df_bit.empty:
        st.warning("No se encontraron bitácoras de captura en `data/bronce/*/_bitacora.csv`.")
    else:
        fig_bit = grafica_linea_tiempo_capturas(df_bit)
        st.plotly_chart(fig_bit, use_container_width=True)
        nota_que_significa(
            "Muestra cada corrida registrada de SNIIM, SIAP y Open-Meteo. Los puntos en ámbar "
            "(`no_disponible`) corresponden al ciclo 2026 del SIAP aún no publicado oficialmente."
        )

    st.subheader("Completitud por columna en Capa Oro")
    if df_comp.empty:
        st.warning("No se encontró `data/oro/oro_serie_mensual_observatorio.parquet`.")
    else:
        fig_comp = grafica_completitud_oro(df_comp)
        st.plotly_chart(fig_comp, use_container_width=True)
        nota_que_significa(
            "La completitud global de Capa Oro es "
            f"**{global_pct:.2f}%**. Los pocos faltantes en la serie mensual corresponden a rezagos "
            "estructurales del inicio de la serie (`lag` y variaciones intermensuales/interanuales) "
            "y al rezago oficial del SIAP para el año 2026."
        )

    st.subheader("Descarga del dataset limpio (CC BY 4.0)")
    st.info(
        "**Licencia del dataset derivado:** Creative Commons Atribución 4.0 Internacional (**CC BY 4.0**). "
        "Puedes descargar, reutilizar y compartir los archivos limpios citando al Observatorio del precio "
        "del limón en Colima (TecNM Campus Colima) y respetando las condiciones de las fuentes originales."
    )
    archivos_e3 = listar_datasets_entrega()
    if not archivos_e3:
        st.warning("No se encontraron archivos `*_clean.csv` en `data/entrega-e3/`.")
    else:
        cols_dl = st.columns(min(3, len(archivos_e3)))
        for idx, ruta in enumerate(archivos_e3):
            with cols_dl[idx % len(cols_dl)]:
                st.download_button(
                    label=f"Descargar {ruta.name}",
                    data=ruta.read_bytes(),
                    file_name=ruta.name,
                    mime="text/csv",
                    use_container_width=True,
                )


render()
