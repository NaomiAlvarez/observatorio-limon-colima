"""Vista 5: Estado honesto del Sello TRUSTED DATA LAB (TDL)."""

from __future__ import annotations

import pandas as pd
import streamlit as st

from tablero.componentes.tarjetas import tarjeta_kpi
from tablero.datos import cargar_criterios_sello

ETIQUETA_ESTADO = {
    "cumple": "Cumple",
    "pendiente": "Pendiente",
    "no cumple": "No cumple",
}


def render() -> None:
    st.title("Sello TRUSTED DATA LAB (TDL)")
    st.caption(
        "Evaluación transparente de los seis criterios de calidad e ingeniería. "
        "Ningún criterio se marca como cumplido sin evidencia verificada."
    )

    datos_sello = cargar_criterios_sello()
    criterios = datos_sello.get("criterios", [])

    if not criterios:
        st.warning("No se encontró `data/sello/criterios.json` o no contiene criterios.")
        return

    n_total = len(criterios)
    n_cumple = sum(1 for c in criterios if str(c.get("estado", "")).lower() == "cumple")
    n_pendiente = sum(1 for c in criterios if str(c.get("estado", "")).lower() == "pendiente")
    n_no = sum(1 for c in criterios if str(c.get("estado", "")).lower() == "no cumple")
    sello_ganado = n_total > 0 and n_cumple == n_total

    if sello_ganado:
        st.success("**Sello TDL obtenido:** los seis criterios cumplen con evidencia verificada.")
    else:
        st.warning(
            f"**Sello TDL en proceso ({n_cumple} de {n_total} criterios cumplidos):** "
            f"el sello no se muestra como ganado hasta que los seis criterios estén en estado `cumple`."
        )

    c1, c2, c3 = st.columns(3)
    with c1:
        tarjeta_kpi("Criterios cumplidos", f"{n_cumple} / {n_total}", "Con evidencia verificada")
    with c2:
        tarjeta_kpi("Pendientes", str(n_pendiente), "Requieren CI o ventana de 14 días")
    with c3:
        tarjeta_kpi("No cumple", str(n_no), f"Corte: {datos_sello.get('fecha_actualizacion', 'N/D')}")

    st.subheader("Detalle de los seis criterios")
    filas = []
    for item in criterios:
        est = str(item.get("estado", "pendiente")).lower()
        filas.append(
            {
                "Criterio": item.get("criterio", ""),
                "Umbral": item.get("umbral", ""),
                "Valor medido": item.get("valor_medido", ""),
                "Estado": ETIQUETA_ESTADO.get(est, est.title()),
                "Evidencia": item.get("evidencia", ""),
            }
        )
    df_tabla = pd.DataFrame(filas)
    st.dataframe(df_tabla, use_container_width=True, hide_index=True)

    with st.expander("Notas y observaciones por criterio"):
        for item in criterios:
            st.markdown(f"- **{item.get('criterio', '')}:** {item.get('observacion', '')}")


render()
