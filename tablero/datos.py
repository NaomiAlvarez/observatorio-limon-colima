"""Capa de carga de datos para el tablero publico del Observatorio del Limon en Colima.

Todas las rutas son relativas a la raiz del repositorio. Las funciones devuelven
DataFrames o diccionarios vacios cuando un archivo falta para que el tablero muestre
avisos claros con st.warning sin romperse en vivo.
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

import pandas as pd

try:
    import streamlit as st

    cache_data = st.cache_data(show_spinner=False)
except Exception:  # pragma: no cover - entorno sin streamlit instalado
    def cache_data(func):  # type: ignore[misc]
        return func


RAIZ_REPO = Path(__file__).resolve().parent.parent
DIR_DATA = RAIZ_REPO / "data"
DIR_EVIDENCIAS = RAIZ_REPO / "evidencias"

MESES_ES = {
    1: "Ene",
    2: "Feb",
    3: "Mar",
    4: "Abr",
    5: "May",
    6: "Jun",
    7: "Jul",
    8: "Ago",
    9: "Sep",
    10: "Oct",
    11: "Nov",
    12: "Dic",
}

ESTADOS_ETIQUETA = {
    "colima": "Colima",
    "guerrero": "Guerrero",
    "michoacan": "Michoacán",
    "sinaloa": "Sinaloa",
    "yucatan": "Yucatán",
}


def _leer_csv_seguro(ruta: Path, **kwargs: Any) -> pd.DataFrame:
    if not ruta.exists():
        return pd.DataFrame()
    return pd.read_csv(ruta, **kwargs)


def _leer_parquet_seguro(ruta: Path) -> pd.DataFrame:
    if not ruta.exists():
        return pd.DataFrame()
    return pd.read_parquet(ruta)


@cache_data
def cargar_serie_colima() -> pd.DataFrame:
    """Serie mensual univariada de precio frecuente en Colima (MXN/kg)."""
    df = _leer_csv_seguro(
        DIR_DATA / "series_tiempo" / "serie_colima_univariada.csv",
        parse_dates=["fecha"],
    )
    if not df.empty:
        df = df.sort_values("fecha").reset_index(drop=True)
    return df


@cache_data
def cargar_serie_colima_multivariada() -> pd.DataFrame:
    """Serie mensual de Colima con variables climaticas."""
    df = _leer_csv_seguro(
        DIR_DATA / "series_tiempo" / "serie_colima_multivariada.csv",
        parse_dates=["fecha"],
    )
    if not df.empty:
        df = df.sort_values("fecha").reset_index(drop=True)
    return df


@cache_data
def cargar_panel_estados() -> pd.DataFrame:
    """Panel mensual por estado productor (precios, clima y produccion)."""
    df = _leer_csv_seguro(DIR_DATA / "series_tiempo" / "panel_5_estados.csv")
    if not df.empty and "estado" in df.columns:
        df["estado_nombre"] = df["estado"].map(ESTADOS_ETIQUETA).fillna(df["estado"].str.title())
    return df


@cache_data
def cargar_pronostico_colima() -> pd.DataFrame:
    """Pronostico exportado de 6 meses para Colima con intervalo al 95%."""
    df = _leer_csv_seguro(
        DIR_DATA / "pronostico" / "pronostico_colima.csv",
        parse_dates=["fecha"],
    )
    if not df.empty:
        df = df.sort_values("fecha").reset_index(drop=True)
    return df


@cache_data
def cargar_metricas_modelos() -> pd.DataFrame:
    """Comparativa de modelos en conjunto de prueba (MAE, RMSE, MAPE)."""
    return _leer_csv_seguro(DIR_DATA / "pronostico" / "metricas_modelos.csv")


@cache_data
def cargar_pca_proyeccion() -> pd.DataFrame:
    """Proyeccion PC1, PC2 y PC3 por estado productor."""
    df = _leer_csv_seguro(DIR_DATA / "pronostico" / "pca_proyeccion_estados.csv")
    if not df.empty and "estado" in df.columns:
        df["estado_nombre"] = df["estado"].map(ESTADOS_ETIQUETA).fillna(df["estado"].str.title())
    return df


@cache_data
def cargar_pca_varianza() -> pd.DataFrame:
    """Varianza explicada por componente principal (evidencias/U5E3)."""
    return _leer_csv_seguro(DIR_EVIDENCIAS / "U5E3" / "pca_varianza_explicada.csv")


@cache_data
def cargar_pca_cargas() -> pd.DataFrame:
    """Cargas (loadings) de variables en cada componente principal."""
    ruta = DIR_EVIDENCIAS / "U5E3" / "pca_cargas_loadings.csv"
    if not ruta.exists():
        return pd.DataFrame()
    df = pd.read_csv(ruta, index_col=0)
    df.index.name = "variable"
    return df.reset_index()


@cache_data
def cargar_manova() -> pd.DataFrame:
    """Resultados MANOVA (Wilks' lambda y Pillai's trace)."""
    return _leer_csv_seguro(DIR_EVIDENCIAS / "U5E3" / "resultados_manova.csv")


@cache_data
def cargar_cuarentena_sniim() -> pd.DataFrame:
    """Registros diarios del SNIIM rechazados por la puerta de calidad."""
    return _leer_csv_seguro(DIR_DATA / "cuarentena" / "sniim_diario.csv")


@cache_data
def cargar_cuarentena_integrado() -> pd.DataFrame:
    """Registros integrados archivados en cuarentena."""
    return _leer_csv_seguro(DIR_DATA / "cuarentena" / "integrado_reducido.csv")


@cache_data
def cargar_conteo_puerta_calidad() -> dict[str, int]:
    """Cuenta registros que pasaron la puerta de calidad vs. cuarentena."""
    sniim_val = _leer_parquet_seguro(DIR_DATA / "plata" / "sniim_diario_validado.parquet")
    int_val = _leer_parquet_seguro(DIR_DATA / "plata" / "integrado_reducido_validado.parquet")
    sniim_cua = cargar_cuarentena_sniim()
    int_cua = cargar_cuarentena_integrado()
    return {
        "sniim_validados": int(len(sniim_val)),
        "sniim_cuarentena": int(len(sniim_cua)),
        "integrado_validados": int(len(int_val)),
        "integrado_cuarentena": int(len(int_cua)),
        "total_validados": int(len(sniim_val) + len(int_val)),
        "total_cuarentena": int(len(sniim_cua) + len(int_cua)),
    }


@cache_data
def cargar_bitacoras_captura() -> pd.DataFrame:
    """Unifica las bitacoras de captura de SNIIM, SIAP y Clima en Capa Bronce."""
    fuentes = [
        ("SNIIM", DIR_DATA / "bronce" / "sniim" / "_bitacora.csv"),
        ("SIAP", DIR_DATA / "bronce" / "siap" / "_bitacora.csv"),
        ("Clima", DIR_DATA / "bronce" / "clima" / "_bitacora.csv"),
    ]
    partes = []
    for nombre, ruta in fuentes:
        df = _leer_csv_seguro(ruta)
        if df.empty or "fecha_captura_utc" not in df.columns:
            continue
        sub = pd.DataFrame(
            {
                "fecha_utc": pd.to_datetime(df["fecha_captura_utc"], utc=True, errors="coerce"),
                "fuente": nombre,
                "resultado": df["resultado"].astype(str) if "resultado" in df.columns else "ok",
            }
        ).dropna(subset=["fecha_utc"])
        partes.append(sub)
    if not partes:
        return pd.DataFrame(columns=["fecha_utc", "fuente", "resultado"])
    return pd.concat(partes, ignore_index=True).sort_values("fecha_utc").reset_index(drop=True)


def obtener_ultima_captura() -> str:
    """Devuelve la fecha de la ultima captura registrada en bitacoras (YYYY-MM-DD)."""
    bit = cargar_bitacoras_captura()
    if bit.empty:
        return "Sin registro"
    ultima = bit["fecha_utc"].max()
    return ultima.strftime("%Y-%m-%d %H:%M UTC")


@cache_data
def cargar_completitud_oro() -> tuple[float, pd.DataFrame]:
    """Calcula la completitud global de Capa Oro y el detalle por columna de la serie mensual."""
    rutas = [
        DIR_DATA / "oro" / "oro_serie_mensual_observatorio.parquet",
        DIR_DATA / "oro" / "oro_mercados_geoespacial.parquet",
        DIR_DATA / "oro" / "oro_linaje_matriz.parquet",
    ]
    celdas_totales = 0
    celdas_validas = 0
    for ruta in rutas:
        df = _leer_parquet_seguro(ruta)
        if not df.empty:
            celdas_totales += int(df.size)
            celdas_validas += int(df.notna().sum().sum())

    global_pct = round((celdas_validas / celdas_totales) * 100.0, 2) if celdas_totales else 0.0

    df_mensual = _leer_parquet_seguro(DIR_DATA / "oro" / "oro_serie_mensual_observatorio.parquet")
    if df_mensual.empty:
        return global_pct, pd.DataFrame(columns=["columna", "completitud_pct", "faltantes"])

    filas = []
    n = len(df_mensual)
    for col in df_mensual.columns:
        faltantes = int(df_mensual[col].isna().sum())
        filas.append(
            {
                "columna": col,
                "completitud_pct": round(((n - faltantes) / n) * 100.0, 2),
                "faltantes": faltantes,
            }
        )
    detalle = pd.DataFrame(filas).sort_values(["completitud_pct", "columna"]).reset_index(drop=True)
    return global_pct, detalle


@cache_data
def cargar_criterios_sello() -> dict[str, Any]:
    """Lee data/sello/criterios.json con los seis criterios del Sello TDL."""
    ruta = DIR_DATA / "sello" / "criterios.json"
    if not ruta.exists():
        return {"fecha_actualizacion": "Sin archivo", "sello_obtenido": False, "criterios": []}
    return json.loads(ruta.read_text(encoding="utf-8"))


def listar_datasets_entrega() -> list[Path]:
    """Lista los CSV limpios disponibles en data/entrega-e3/."""
    carpeta = DIR_DATA / "entrega-e3"
    if not carpeta.exists():
        return []
    return sorted(carpeta.glob("*_clean.csv"))
