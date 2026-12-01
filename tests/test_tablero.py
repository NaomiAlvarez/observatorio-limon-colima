"""Pruebas unitarias y de humo (AppTest) para el tablero publico de Streamlit."""

from __future__ import annotations

import importlib.util
from pathlib import Path

import pytest

from tablero import datos

RAIZ = Path(__file__).resolve().parent.parent
DIR_VISTAS = RAIZ / "tablero" / "vistas"
TIENE_STREAMLIT_Y_PLOTLY = (
    importlib.util.find_spec("streamlit") is not None
    and importlib.util.find_spec("plotly") is not None
)


def test_datos_carga_archivos_principales() -> None:
    """Verifica que datos.py cargue cada archivo real del repositorio sin errores."""
    serie = datos.cargar_serie_colima()
    assert len(serie) == 33
    assert {"fecha", "precio_frec_media"}.issubset(serie.columns)

    multi = datos.cargar_serie_colima_multivariada()
    assert not multi.empty

    panel = datos.cargar_panel_estados()
    assert not panel.empty
    assert {"anio_mes", "estado", "precio_frec_media", "produccion_ton"}.issubset(panel.columns)

    pca_proj = datos.cargar_pca_proyeccion()
    assert len(pca_proj) == 136
    assert {"estado", "PC1", "PC2", "PC3"}.issubset(pca_proj.columns)

    pca_var = datos.cargar_pca_varianza()
    assert not pca_var.empty

    pca_cargas = datos.cargar_pca_cargas()
    assert not pca_cargas.empty

    manova = datos.cargar_manova()
    assert not manova.empty

    bit = datos.cargar_bitacoras_captura()
    assert not bit.empty
    assert datos.obtener_ultima_captura() != "Sin registro"

    global_pct, detalle_oro = datos.cargar_completitud_oro()
    assert global_pct >= 95.0
    assert not detalle_oro.empty

    conteos = datos.cargar_conteo_puerta_calidad()
    assert conteos["total_validados"] > 0
    assert len(datos.listar_datasets_entrega()) >= 1


def test_pronostico_y_metricas_coherentes() -> None:
    """Comprueba columnas y coherencia del intervalo: inferior <= pronostico <= superior."""
    pron = datos.cargar_pronostico_colima()
    assert list(pron.columns) == [
        "fecha",
        "pronostico",
        "limite_inferior",
        "limite_superior",
        "nivel_confianza",
    ]
    assert len(pron) == 6
    assert (pron["limite_inferior"] <= pron["pronostico"]).all()
    assert (pron["pronostico"] <= pron["limite_superior"]).all()
    assert (pron["nivel_confianza"] == 0.95).all()

    met = datos.cargar_metricas_modelos()
    assert {"modelo", "MAE", "RMSE", "MAPE", "ganador"}.issubset(met.columns)
    assert len(met) == 4
    assert int(met["ganador"].sum()) == 1


def test_criterios_sello_tiene_seis_criterios() -> None:
    """Valida que data/sello/criterios.json tenga los 6 criterios y estados validos."""
    sello = datos.cargar_criterios_sello()
    criterios = sello.get("criterios", [])
    assert len(criterios) == 6

    estados_validos = {"cumple", "no cumple", "pendiente"}
    for item in criterios:
        assert {"criterio", "umbral", "valor_medido", "estado", "evidencia"}.issubset(item.keys())
        assert item["estado"] in estados_validos

    todos_cumplen = all(item["estado"] == "cumple" for item in criterios)
    assert sello.get("sello_obtenido") is todos_cumplen


@pytest.mark.skipif(
    not TIENE_STREAMLIT_Y_PLOTLY,
    reason="streamlit y plotly no estan instalados en este entorno",
)
@pytest.mark.parametrize(
    "archivo_vista",
    [
        "resumen.py",
        "precio_pronostico.py",
        "mapa_pca.py",
        "calidad_datos.py",
        "sello_tdl.py",
        "acerca_de.py",
    ],
)
def test_vistas_streamlit_sin_excepciones(archivo_vista: str) -> None:
    """Ejecuta cada pagina con AppTest de Streamlit y comprueba cero excepciones."""
    from streamlit.testing.v1 import AppTest

    ruta = DIR_VISTAS / archivo_vista
    assert ruta.exists()
    at = AppTest.from_file(str(ruta), default_timeout=20)
    at.run()
    assert not at.exception, f"Excepcion en {archivo_vista}: {at.exception}"
