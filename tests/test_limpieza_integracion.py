"""Pruebas unitarias sustantivas para limpieza, integracion y lectura del tablero."""
import sys
import unittest
from pathlib import Path
import numpy as np
import pandas as pd

from src.integracion import (
    _a_numero,
    _nombre_col,
    agregar_clima_mensual,
    agregar_siap_anual,
    agregar_sniim_mensual,
    limpiar_texto,
)
from src.limpieza import (
    diagnostico_faltantes,
    discretizar,
    imputar_faltantes,
    marcar_atipicos_iqr,
    normalizar,
    tratar_atipicos,
)

RAIZ = Path(__file__).resolve().parent.parent
if str(RAIZ / "tablero") not in sys.path:
    sys.path.insert(0, str(RAIZ / "tablero"))
import datos as tablero_datos  # noqa: E402


class IntegracionLimpiezaTests(unittest.TestCase):
    def test_limpiar_texto_y_normalizacion_columnas(self):
        self.assertEqual(limpiar_texto("  Michoacán de Ocampo "), "michoacan de ocampo")
        self.assertTrue(pd.isna(limpiar_texto(None)))
        self.assertEqual(_nombre_col("Precio Frec."), "precio_frec")

    def test_a_numero_convierte_y_descarta_invalidos(self):
        s = _a_numero(pd.Series(["1234.50", " 25.0 ", "N/A", None]))
        self.assertAlmostEqual(s.iloc[0], 1234.5)
        self.assertAlmostEqual(s.iloc[1], 25.0)
        self.assertTrue(pd.isna(s.iloc[2]))
        self.assertTrue(pd.isna(s.iloc[3]))

    def test_agregar_clima_y_sniim_mensual(self):
        clima = pd.DataFrame([
            {"fecha": "2025-05-01", "anio_mes": "2025-05-01", "anio": 2025, "estado": "colima", "temp_media_c": 26.0, "temp_min_c": 20.0, "temp_max_c": 32.0, "precipitacion_mm": 10.0, "archivo_origen": "c.json", "fecha_ingesta_bronce": "2026-11-20", "sha256_bronce": "abc"},
            {"fecha": "2025-05-02", "anio_mes": "2025-05-01", "anio": 2025, "estado": "colima", "temp_media_c": 28.0, "temp_min_c": 22.0, "temp_max_c": 34.0, "precipitacion_mm": 5.0, "archivo_origen": "c.json", "fecha_ingesta_bronce": "2026-11-20", "sha256_bronce": "abc"},
        ])
        cm = agregar_clima_mensual(clima)
        self.assertEqual(len(cm), 1)
        self.assertAlmostEqual(cm.loc[0, "temp_media_c"], 27.0)
        self.assertAlmostEqual(cm.loc[0, "precipitacion_mm"], 15.0)

        sniim = pd.DataFrame([
            {"anio_mes": pd.Timestamp("2025-05-01"), "anio": 2025, "origen_estado": "colima", "precio_frec_corr": 20.0, "precio_min_corr": 18.0, "precio_max_corr": 22.0, "es_duplicado": False, "es_atipico": False, "precio_incoherente": False, "archivo_origen": "a.html", "fecha_ingesta_bronce": "2026-11-07", "sha256_bronce": "h1"},
            {"anio_mes": pd.Timestamp("2025-05-01"), "anio": 2025, "origen_estado": "colima", "precio_frec_corr": 24.0, "precio_min_corr": 21.0, "precio_max_corr": 26.0, "es_duplicado": False, "es_atipico": True, "precio_incoherente": False, "archivo_origen": "a.html", "fecha_ingesta_bronce": "2026-11-07", "sha256_bronce": "h1"},
            {"anio_mes": pd.Timestamp("2025-05-01"), "anio": 2025, "origen_estado": "colima", "precio_frec_corr": 99.0, "precio_min_corr": 90.0, "precio_max_corr": 100.0, "es_duplicado": True, "es_atipico": False, "precio_incoherente": False, "archivo_origen": "a.html", "fecha_ingesta_bronce": "2026-11-07", "sha256_bronce": "h1"},
        ])
        sm = agregar_sniim_mensual(sniim)
        self.assertEqual(len(sm), 1)
        self.assertEqual(int(sm.loc[0, "n_cotizaciones"]), 2)
        self.assertAlmostEqual(sm.loc[0, "precio_frec_media"], 22.0)

    def test_agregar_siap_anual_e_imputacion_mar(self):
        siap_h = pd.DataFrame([
            {"anio": 2025, "estado": "colima", "sembrada_ha": 100.0, "cosechada_ha": 95.0, "produccion_ton": 1000.0, "valor_produccion": 8000000.0, "archivo_origen": "cierre_2025.csv.gz", "fecha_ingesta_bronce": "2026-11-07", "sha256_bronce": "s25"},
        ])
        sa = agregar_siap_anual(siap_h)
        self.assertAlmostEqual(sa.loc[0, "produccion_ton"], 1000.0)
        self.assertAlmostEqual(sa.loc[0, "precio_rural_kg"], 8.0)

        integrado = pd.DataFrame([
            {"anio": 2025, "anio_mes": pd.Timestamp("2025-06-01"), "estado": "colima", "produccion_ton": 1000.0, "valor_produccion": 8000000.0, "sembrada_ha": 100.0, "cosechada_ha": 95.0, "precio_rural_kg": 8.0, "en_siap": True},
            {"anio": 2026, "anio_mes": pd.Timestamp("2026-06-01"), "estado": "colima", "produccion_ton": np.nan, "valor_produccion": np.nan, "sembrada_ha": np.nan, "cosechada_ha": np.nan, "precio_rural_kg": np.nan, "en_siap": False},
        ])
        diagnostico_faltantes(integrado)
        imp = imputar_faltantes(integrado, sa)
        self.assertTrue(bool(imp.loc[1, "siap_imputado"]))
        self.assertEqual(int(imp.loc[1, "anio_dato_siap"]), 2025)
        self.assertAlmostEqual(imp.loc[1, "produccion_ton"], 1000.0)

    def test_hampel_iqr_normalizar_y_discretizar(self):
        fechas = pd.date_range("2025-01-01", periods=15, freq="D")
        precios = [20.0] * 7 + [65.0] + [20.0] * 7
        sniim = pd.DataFrame({
            "fecha": fechas,
            "origen_estado": "colima",
            "destino_mercado": "cdmx",
            "presentacion": "caja de 19 kg.",
            "precio_min": [p - 1 for p in precios],
            "precio_max": [p + 1 for p in precios],
            "precio_frec": precios,
            "es_duplicado": False,
        })
        trat = tratar_atipicos(sniim, ventana=7, umbral=3.0)
        self.assertTrue(bool(trat.loc[7, "es_atipico"]))
        self.assertEqual(int(trat["es_atipico"].sum()), 1)

        iqr_df = marcar_atipicos_iqr(pd.DataFrame({"estado": ["colima"] * 10, "cosechada_ha": [50.0] * 10, "val": [10] * 9 + [100]}), "val")
        self.assertTrue(bool(iqr_df["val_atipico"].iloc[-1]))

        df_norm = pd.DataFrame({
            "anio_mes": pd.date_range("2024-01-01", periods=6, freq="MS"),
            "anio": [2024] * 6,
            "estado": ["colima", "colima", "colima", "guerrero", "guerrero", "guerrero"],
            "precio_frec_media": [15.0, 20.0, 25.0, 28.0, 30.0, 35.0],
            "precio_min": [13.0, 18.0, 23.0, 25.0, 27.0, 32.0],
            "precio_max": [17.0, 22.0, 27.0, 31.0, 33.0, 38.0],
            "produccion_ton": [300.0, 300.0, 300.0, 80.0, 80.0, 80.0],
            "valor_produccion": [2400.0, 2400.0, 2400.0, 640.0, 640.0, 640.0],
            "sembrada_ha": [100.0, 100.0, 100.0, 40.0, 40.0, 40.0],
            "cosechada_ha": [95.0, 95.0, 95.0, 38.0, 38.0, 38.0],
            "precio_rural_kg": [8.0, 8.0, 8.0, 6.5, 6.5, 6.5],
            "siap_imputado": [False] * 6,
        })
        n_df = normalizar(df_norm)
        self.assertAlmostEqual(n_df["precio_frec_media_minmax"].min(), 0.0)
        self.assertAlmostEqual(n_df["precio_frec_media_minmax"].max(), 1.0)
        d_df = discretizar(n_df)
        for col in ["mes", "trimestre", "semestre", "region", "precio_nivel", "precio_rango"]:
            self.assertIn(col, d_df.columns)

    def test_tablero_datos_lectura_real(self):
        serie = tablero_datos.cargar_serie_colima()
        pron = tablero_datos.cargar_pronostico_colima()
        global_pct, _ = tablero_datos.cargar_completitud_oro()
        bit = tablero_datos.cargar_bitacoras_captura()
        self.assertEqual(len(serie), 33)
        self.assertEqual(len(pron), 6)
        self.assertGreaterEqual(global_pct, 95.0)
        self.assertGreaterEqual(len(bit["fuente"].unique()), 3)


if __name__ == "__main__":
    unittest.main()
