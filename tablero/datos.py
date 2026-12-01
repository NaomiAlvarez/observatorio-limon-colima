"""Capa de lectura ligera para el tablero público (lee solo data/oro, data/cuarentena, bitácoras y evidencias)."""
from __future__ import annotations

from pathlib import Path
import pandas as pd

RAIZ = Path(__file__).resolve().parent.parent


def cargar_serie_oro(raiz: Path = RAIZ) -> pd.DataFrame:
    df = pd.read_parquet(raiz / "data" / "oro" / "oro_serie_mensual_observatorio.parquet")
    df["anio_mes"] = pd.to_datetime(df["anio_mes"])
    return df.sort_values(["estado", "anio_mes"]).reset_index(drop=True)


def cargar_pronostico_colima(raiz: Path = RAIZ) -> pd.DataFrame:
    df = pd.read_csv(raiz / "evidencias" / "U3E1" / "pronostico_arima_colima.csv")
    df["fecha"] = pd.to_datetime(df["fecha"])
    return df


def cargar_cuarentena(raiz: Path = RAIZ) -> dict[str, pd.DataFrame]:
    resultado: dict[str, pd.DataFrame] = {}
    carpeta = raiz / "data" / "cuarentena"
    for nombre in ["sniim_diario.csv", "integrado_reducido.csv"]:
        ruta = carpeta / nombre
        resultado[nombre] = pd.read_csv(ruta) if ruta.exists() else pd.DataFrame()
    return resultado


def obtener_ultimas_capturas(raiz: Path = RAIZ) -> pd.DataFrame:
    filas = []
    for fuente in ["sniim", "siap", "clima"]:
        ruta = raiz / "data" / "bronce" / fuente / "_bitacora.csv"
        if not ruta.exists():
            continue
        df = pd.read_csv(ruta)
        if df.empty or "fecha_captura_utc" not in df.columns:
            continue
        ultima = df.sort_values("fecha_captura_utc").iloc[-1]
        filas.append({
            "fuente": fuente.upper(),
            "ultima_captura_utc": str(ultima["fecha_captura_utc"]),
            "resultado": str(ultima.get("resultado", "desconocido")),
            "registros_bitacora": int(len(df)),
        })
    return pd.DataFrame(filas)


def calcular_completitud_oro(raiz: Path = RAIZ) -> pd.DataFrame:
    filas = []
    for nombre in [
        "oro_serie_mensual_observatorio.parquet",
        "oro_mercados_geoespacial.parquet",
        "oro_linaje_matriz.parquet",
    ]:
        ruta = raiz / "data" / "oro" / nombre
        if not ruta.exists():
            continue
        df = pd.read_parquet(ruta)
        celdas_tot = int(df.size)
        celdas_ok = int(df.notna().sum().sum())
        filas.append({
            "tabla_oro": nombre,
            "filas": int(len(df)),
            "columnas": int(df.shape[1]),
            "completitud_pct": round(100.0 * celdas_ok / celdas_tot, 2) if celdas_tot else 0.0,
        })
    return pd.DataFrame(filas)
