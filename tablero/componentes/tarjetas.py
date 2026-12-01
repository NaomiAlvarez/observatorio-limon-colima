"""Tarjetas KPI, notas interpretativas y badges de estado para el tablero."""

from __future__ import annotations

import streamlit as st


def inyectar_estilos() -> None:
    """Aplica estilos sobrios de alto contraste con acento verde-limon y soporte movil."""
    st.markdown(
        """
        <style>
        .block-container {
            padding-top: 1.4rem;
            padding-bottom: 2.2rem;
            max-width: 1180px;
        }
        .kpi-card {
            background: #F4F7F1;
            border: 1px solid #D5E2CB;
            border-left: 5px solid #3F7D20;
            border-radius: 10px;
            padding: 1rem 1.1rem;
            margin-bottom: 0.75rem;
        }
        .kpi-label {
            font-size: 0.85rem;
            font-weight: 600;
            color: #42543B;
            text-transform: uppercase;
            letter-spacing: 0.03em;
            margin-bottom: 0.25rem;
        }
        .kpi-value {
            font-size: 1.85rem;
            font-weight: 700;
            color: #1B2418;
            line-height: 1.15;
        }
        .kpi-delta {
            font-size: 0.9rem;
            color: #355E22;
            margin-top: 0.3rem;
        }
        .que-significa {
            background: #F8FAF6;
            border-left: 4px solid #5A9E2F;
            padding: 0.75rem 1rem;
            border-radius: 6px;
            margin-top: 0.35rem;
            margin-bottom: 1.1rem;
            color: #1B2418;
            font-size: 0.96rem;
        }
        .badge-cumple {
            background: #DFF2D8;
            color: #1E5610;
            padding: 0.15rem 0.55rem;
            border-radius: 999px;
            font-weight: 600;
            font-size: 0.85rem;
        }
        .badge-pendiente {
            background: #FFF3CD;
            color: #7A5400;
            padding: 0.15rem 0.55rem;
            border-radius: 999px;
            font-weight: 600;
            font-size: 0.85rem;
        }
        .badge-no {
            background: #FADBD8;
            color: #8E1B12;
            padding: 0.15rem 0.55rem;
            border-radius: 999px;
            font-weight: 600;
            font-size: 0.85rem;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )


def tarjeta_kpi(etiqueta: str, valor: str, detalle: str = "") -> None:
    """Renderiza una tarjeta KPI legible en proyector y celular."""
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
