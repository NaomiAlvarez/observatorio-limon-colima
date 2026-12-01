"""Punto de entrada del tablero publico multipagina (Streamlit)."""

from __future__ import annotations

import sys
from pathlib import Path

import streamlit as st

RAIZ_REPO = Path(__file__).resolve().parent.parent
if str(RAIZ_REPO) not in sys.path:
    sys.path.insert(0, str(RAIZ_REPO))

from tablero.componentes.tarjetas import inyectar_estilos  # noqa: E402
from tablero.datos import obtener_ultima_captura  # noqa: E402

st.set_page_config(
    page_title="Observatorio del Limón · Colima",
    page_icon="🍋",
    layout="wide",
    initial_sidebar_state="expanded",
)

inyectar_estilos()

DIR_VISTAS = Path(__file__).resolve().parent / "vistas"

paginas = [
    st.Page(str(DIR_VISTAS / "resumen.py"), title="Resumen", icon="🍋", default=True),
    st.Page(str(DIR_VISTAS / "precio_pronostico.py"), title="Precio y pronóstico", icon="📈"),
    st.Page(str(DIR_VISTAS / "mapa_pca.py"), title="Mapa de perfiles (PCA)", icon="🗺️"),
    st.Page(str(DIR_VISTAS / "calidad_datos.py"), title="Calidad de los datos", icon="🛡️"),
    st.Page(str(DIR_VISTAS / "sello_tdl.py"), title="Sello TDL", icon="🏅"),
    st.Page(str(DIR_VISTAS / "acerca_de.py"), title="Acerca de", icon="ℹ️"),
]

with st.sidebar:
    st.markdown("### Observatorio del Limón")
    st.caption("Colima · TRUSTED DATA LAB (TecNM)")
    st.caption(f"Última captura: {obtener_ultima_captura()}")

navegacion = st.navigation(paginas)
navegacion.run()
