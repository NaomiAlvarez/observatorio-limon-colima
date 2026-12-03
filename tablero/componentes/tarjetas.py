"""Tarjetas KPI, hero banner, notas interpretativas y estilos modernos para el tablero."""

from __future__ import annotations

import streamlit as st


def inyectar_estilos() -> None:
    """Aplica un tema claro editorial de alto contraste con acentos verde-limon."""
    st.markdown(
        """
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

        html, body, [class*="css"] {
            font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
        }
        .block-container {
            padding-top: 1.5rem;
            padding-bottom: 2.5rem;
            max-width: 1200px;
        }
        /* Hero banner */
        .hero-box {
            background: linear-gradient(135deg, #1B3B14 0%, #2E621C 58%, #4F8F28 100%);
            color: #FFFFFF;
            border-radius: 16px;
            padding: 1.65rem 1.9rem;
            margin-bottom: 1.35rem;
            box-shadow: 0 10px 24px rgba(27, 59, 20, 0.14);
        }
        .hero-kicker {
            display: inline-block;
            background: rgba(255, 255, 255, 0.16);
            color: #E9F7DF;
            font-size: 0.78rem;
            font-weight: 600;
            letter-spacing: 0.06em;
            text-transform: uppercase;
            padding: 0.25rem 0.7rem;
            border-radius: 999px;
            margin-bottom: 0.65rem;
        }
        .hero-title {
            font-size: 2.0rem;
            font-weight: 800;
            line-height: 1.15;
            margin: 0 0 0.45rem 0;
            color: #FFFFFF;
        }
        .hero-sub {
            font-size: 1.0rem;
            line-height: 1.45;
            color: #E4F2DA;
            margin: 0;
            max-width: 820px;
        }
        /* Tarjetas KPI */
        .kpi-card {
            background: #FFFFFF;
            border: 1px solid #DFE8D9;
            border-top: 4px solid #3F7D20;
            border-radius: 14px;
            padding: 1.15rem 1.25rem;
            margin-bottom: 0.85rem;
            box-shadow: 0 4px 14px rgba(27, 36, 24, 0.05);
            transition: transform 0.15s ease, box-shadow 0.15s ease;
        }
        .kpi-card:hover {
            transform: translateY(-2px);
            box-shadow: 0 8px 20px rgba(27, 36, 24, 0.09);
        }
        .kpi-label {
            font-size: 0.78rem;
            font-weight: 700;
            color: #53664C;
            text-transform: uppercase;
            letter-spacing: 0.05em;
            margin-bottom: 0.35rem;
        }
        .kpi-value {
            font-size: 1.95rem;
            font-weight: 800;
            color: #162213;
            line-height: 1.15;
            letter-spacing: -0.02em;
        }
        .kpi-delta {
            font-size: 0.88rem;
            font-weight: 500;
            color: #35661E;
            margin-top: 0.38rem;
        }
        /* Nota interpretativa */
        .que-significa {
            background: linear-gradient(90deg, #F4F9F0 0%, #FAFCF8 100%);
            border: 1px solid #DCEAD2;
            border-left: 4px solid #4F8F28;
            padding: 0.85rem 1.1rem;
            border-radius: 10px;
            margin-top: 0.25rem;
            margin-bottom: 1.3rem;
            color: #1D2B19;
            font-size: 0.95rem;
            line-height: 1.5;
        }
        .que-significa strong {
            color: #2B5E16;
        }
        /* Sidebar pulido */
        section[data-testid="stSidebar"] {
            background-color: #F6F9F4;
            border-right: 1px solid #E1EADC;
        }
        .sidebar-badge {
            background: #E6F2DE;
            color: #1F4E11;
            border-radius: 10px;
            padding: 0.6rem 0.75rem;
            font-size: 0.82rem;
            font-weight: 600;
            margin-top: 0.4rem;
        }
        /* Badges Sello TDL */
        .badge-cumple {
            background: #DFF2D8;
            color: #1E5610;
            padding: 0.18rem 0.6rem;
            border-radius: 999px;
            font-weight: 600;
            font-size: 0.84rem;
        }
        .badge-pendiente {
            background: #FFF3CD;
            color: #7A5400;
            padding: 0.18rem 0.6rem;
            border-radius: 999px;
            font-weight: 600;
            font-size: 0.84rem;
        }
        .badge-no {
            background: #FADBD8;
            color: #8E1B12;
            padding: 0.18rem 0.6rem;
            border-radius: 999px;
            font-weight: 600;
            font-size: 0.84rem;
        }
        @media (max-width: 640px) {
            .hero-title { font-size: 1.5rem; }
            .kpi-value { font-size: 1.55rem; }
        }
        </style>
        """,
        unsafe_allow_html=True,
    )


def hero_portada(kicker: str, titulo: str, subtitulo: str) -> None:
    """Banner superior editorial para la portada del observatorio."""
    st.markdown(
        f"""
        <div class="hero-box">
            <div class="hero-kicker">{kicker}</div>
            <div class="hero-title">{titulo}</div>
            <p class="hero-sub">{subtitulo}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )


def tarjeta_kpi(etiqueta: str, valor: str, detalle: str = "") -> None:
    """Renderiza una tarjeta KPI ejecutiva legible en proyector y celular."""
    detalle_html = f'<div class="kpi-delta">{detalle}</div>' if detalle else ""
    st.markdown(
        f"""
        <div class="kpi-card">
            <div class="kpi-label">{etiqueta}</div>
            <div class="kpi-value">{valor}</div>
            {detalle_html}
        </div>
        """,
        unsafe_allow_html=True,
    )


def nota_que_significa(texto: str) -> None:
    """Muestra la linea interpretativa 'Que significa' debajo de cada grafica."""
    st.markdown(
        f'<div class="que-significa"><strong>Qué significa:</strong> {texto}</div>',
        unsafe_allow_html=True,
    )
