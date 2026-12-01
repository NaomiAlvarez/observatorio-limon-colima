"""Exporta el pronostico ARIMA(2,0,0), metricas de modelos y proyeccion PCA para el tablero.

Reproduce exactamente los modelos de docs/U3-E1/analisis_series_tiempo.ipynb sobre
data/series_tiempo/serie_colima_univariada.csv y proyecta PC1/PC2/PC3 usando las
cargas verificadas de evidencias/U5E3/pca_cargas_loadings.csv.
"""

from __future__ import annotations

import warnings
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.preprocessing import StandardScaler
from statsmodels.tsa.arima.model import ARIMA
from statsmodels.tsa.holtwinters import ExponentialSmoothing, Holt, SimpleExpSmoothing

RAIZ = Path(__file__).resolve().parent.parent
RUTA_SERIE = RAIZ / "data" / "series_tiempo" / "serie_colima_univariada.csv"
RUTA_ORO_MENSUAL = RAIZ / "data" / "oro" / "oro_serie_mensual_observatorio.parquet"
RUTA_CARGAS_PCA = RAIZ / "evidencias" / "U5E3" / "pca_cargas_loadings.csv"
DIR_PRONOSTICO = RAIZ / "data" / "pronostico"

HORIZONTE = 6
NIVEL_CONFIANZA = 0.95
CANDIDATOS_ARIMA = [(1, 0, 0), (2, 0, 0), (1, 0, 1), (2, 0, 1), (0, 0, 1)]
ESTADOS_PCA = ["colima", "guerrero", "michoacan", "sinaloa"]


def exportar_pronostico(
    ruta_serie: Path = RUTA_SERIE,
    dir_salida: Path = DIR_PRONOSTICO,
) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Reproduce el entrenamiento, evaluacion y pronostico del notebook U3-E1."""
    if not ruta_serie.exists():
        raise FileNotFoundError(f"No se encontro la serie univariada en {ruta_serie}")

    datos = pd.read_csv(ruta_serie, parse_dates=["fecha"])
    y = datos.set_index("fecha")["precio_frec_media"].sort_index().asfreq("MS")
    if y.isna().any() or y.index.has_duplicates or not y.index.is_monotonic_increasing:
        raise ValueError("La serie debe estar ordenada, sin duplicados ni faltantes.")
    if len(y) <= HORIZONTE:
        raise ValueError("La serie es demasiado corta para reservar el horizonte de prueba.")

    y_train = y.iloc[:-HORIZONTE]
    y_test = y.iloc[-HORIZONTE:]

    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        ajuste_ses = SimpleExpSmoothing(y_train, initialization_method="estimated").fit(
            optimized=True
        )
        ajuste_holt = Holt(y_train, initialization_method="estimated").fit(optimized=True)
        ajuste_hw = ExponentialSmoothing(
            y_train,
            trend="add",
            seasonal="mul",
            seasonal_periods=12,
            initialization_method="estimated",
        ).fit(optimized=True)

        ajustes_arima = {
            orden: ARIMA(y_train, order=orden, trend="c").fit() for orden in CANDIDATOS_ARIMA
        }

    orden_arima = min(CANDIDATOS_ARIMA, key=lambda o: ajustes_arima[o].aic)
    ajuste_arima = ajustes_arima[orden_arima]

    pronosticos_prueba = {
        "SES": ajuste_ses.forecast(HORIZONTE),
        "Holt": ajuste_holt.forecast(HORIZONTE),
        "Holt-Winters multiplicativo": ajuste_hw.forecast(HORIZONTE),
        f"ARIMA{orden_arima}": ajuste_arima.forecast(HORIZONTE),
    }

    real = y_test.to_numpy(dtype=float)
    filas_metricas = []
    for nombre, serie_pred in pronosticos_prueba.items():
        pred = np.asarray(serie_pred, dtype=float)
        error = real - pred
        filas_metricas.append(
            {
                "modelo": nombre,
                "MAE": round(float(np.mean(np.abs(error))), 3),
                "RMSE": round(float(np.sqrt(np.mean(error**2))), 3),
                "MAPE": round(float(np.mean(np.abs(error / real)) * 100.0), 3),
            }
        )

    df_metricas = (
        pd.DataFrame(filas_metricas)
        .sort_values(["RMSE", "MAE", "MAPE"])
        .reset_index(drop=True)
    )
    df_metricas["ganador"] = False
    df_metricas.loc[0, "ganador"] = True

    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        modelo_final = ARIMA(y, order=orden_arima, trend="c").fit()
        resumen = modelo_final.get_forecast(steps=HORIZONTE).summary_frame(
            alpha=1.0 - NIVEL_CONFIANZA
        )

    fechas_futuras = pd.date_range(
        start=y.index[-1] + pd.offsets.MonthBegin(1), periods=HORIZONTE, freq="MS"
    )
    df_pronostico = pd.DataFrame(
        {
            "fecha": fechas_futuras.strftime("%Y-%m-%d"),
            "pronostico": np.round(resumen["mean"].to_numpy(dtype=float), 2),
            "limite_inferior": np.round(resumen["mean_ci_lower"].to_numpy(dtype=float), 2),
            "limite_superior": np.round(resumen["mean_ci_upper"].to_numpy(dtype=float), 2),
            "nivel_confianza": NIVEL_CONFIANZA,
        }
    )

    if not (
        (df_pronostico["limite_inferior"] <= df_pronostico["pronostico"]).all()
        and (df_pronostico["pronostico"] <= df_pronostico["limite_superior"]).all()
    ):
        raise ValueError("Intervalos de prediccion incoherentes.")

    dir_salida.mkdir(parents=True, exist_ok=True)
    df_pronostico.to_csv(dir_salida / "pronostico_colima.csv", index=False)
    df_metricas.to_csv(dir_salida / "metricas_modelos.csv", index=False)
    return df_pronostico, df_metricas


def exportar_proyeccion_pca(
    ruta_oro: Path = RUTA_ORO_MENSUAL,
    ruta_cargas: Path = RUTA_CARGAS_PCA,
    dir_salida: Path = DIR_PRONOSTICO,
) -> pd.DataFrame:
    """Proyecta los 4 estados principales en PC1, PC2 y PC3 usando las cargas de U5E3."""
    if not ruta_oro.exists() or not ruta_cargas.exists():
        raise FileNotFoundError("Faltan archivos de Capa Oro o cargas PCA para proyectar.")

    df = pd.read_parquet(ruta_oro)
    df = df[df["estado"].isin(ESTADOS_PCA)].copy()
    cargas = pd.read_csv(ruta_cargas, index_col=0)
    vars_num = cargas.index.tolist()

    df = df.dropna(subset=vars_num).reset_index(drop=True)
    scaler = StandardScaler()
    z = scaler.fit_transform(df[vars_num])
    scores = z @ cargas[["PC1", "PC2", "PC3"]].to_numpy(dtype=float)

    df_out = pd.DataFrame(
        {
            "anio_mes": df["anio_mes"].astype(str),
            "estado": df["estado"].astype(str),
            "mes": df["mes"].astype(int),
            "precio_frec_media": np.round(df["precio_frec_media"].to_numpy(dtype=float), 2),
            "produccion_ton": np.round(df["produccion_ton"].to_numpy(dtype=float), 2),
            "temp_media_c": np.round(df["temp_media_c"].to_numpy(dtype=float), 2),
            "precipitacion_mm": np.round(df["precipitacion_mm"].to_numpy(dtype=float), 2),
            "PC1": np.round(scores[:, 0], 4),
            "PC2": np.round(scores[:, 1], 4),
            "PC3": np.round(scores[:, 2], 4),
        }
    )

    dir_salida.mkdir(parents=True, exist_ok=True)
    df_out.to_csv(dir_salida / "pca_proyeccion_estados.csv", index=False)
    return df_out


def main() -> None:
    df_pron, df_met = exportar_pronostico()
    df_pca = exportar_proyeccion_pca()
    print("=== Metricas de modelos (prueba: 6 meses) ===")
    print(df_met.to_string(index=False))
    print("\n=== Pronostico Colima (6 meses, IC 95%) ===")
    print(df_pron.to_string(index=False))
    print(f"\n=== Proyeccion PCA exportada: {len(df_pca)} filas, estados={sorted(df_pca['estado'].unique())} ===")


if __name__ == "__main__":
    main()
