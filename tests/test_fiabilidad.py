"""Pruebas unitarias para src/fiabilidad.py y src/ejecutar_captura_diaria.py."""
import tempfile
import unittest
from datetime import datetime, timezone
from pathlib import Path
import pandas as pd

from src.ejecutar_captura_diaria import registrar_ejecucion
from src.fiabilidad import calcular_metricas_fiabilidad, cargar_eventos_captura


class FiabilidadTests(unittest.TestCase):
    def test_metricas_sin_fallos_y_muestra_insuficiente(self):
        eventos = pd.DataFrame([
            {"fecha_utc": pd.Timestamp("2026-11-18T12:00:00Z"), "fuente": "sniim", "resultado_raw": "ok", "es_ok": True, "origen_log": "test"},
            {"fecha_utc": pd.Timestamp("2026-11-25T12:00:00Z"), "fuente": "sniim", "resultado_raw": "ok", "es_ok": True, "origen_log": "test"},
        ])
        m = calcular_metricas_fiabilidad(eventos, fecha_corte=datetime(2026, 11, 30, 23, 59, tzinfo=timezone.utc))
        self.assertEqual(m["total_eventos"], 2)
        self.assertEqual(m["fallos"], 0)
        self.assertEqual(m["disponibilidad_pct"], 100.0)
        self.assertFalse(m["muestra_suficiente"])

    def test_metricas_con_fallo_y_recuperacion(self):
        eventos = pd.DataFrame([
            {"fecha_utc": pd.Timestamp("2026-11-20T12:00:00Z"), "fuente": "sniim", "resultado_raw": "fallo", "es_ok": False, "origen_log": "test"},
            {"fecha_utc": pd.Timestamp("2026-11-20T18:00:00Z"), "fuente": "sniim", "resultado_raw": "ok", "es_ok": True, "origen_log": "test"},
        ])
        m = calcular_metricas_fiabilidad(eventos, fecha_corte=datetime(2026, 11, 30, 23, 59, tzinfo=timezone.utc))
        self.assertEqual(m["fallos"], 1)
        self.assertAlmostEqual(m["mttr_horas"], 6.0)
        self.assertAlmostEqual(m["mtbf_horas"], 330.0)
        self.assertAlmostEqual(m["disponibilidad_pct"], round(100.0 * 330.0 / 336.0, 2))

    def test_registrar_ejecucion_escribe_csv_valido(self):
        with tempfile.TemporaryDirectory() as tmp:
            ruta = Path(tmp) / "bitacora.csv"
            registrar_ejecucion("sniim", "ok", 1.234, "", ruta_bitacora=ruta, fecha_utc="2026-11-30T12:00:00+00:00")
            df = pd.read_csv(ruta)
            self.assertEqual(len(df), 1)
            self.assertEqual(df.loc[0, "fuente"], "sniim")
            self.assertEqual(df.loc[0, "resultado"], "ok")

    def test_cargar_eventos_reales_repositorio(self):
        ev = cargar_eventos_captura()
        self.assertGreater(len(ev), 0)


if __name__ == "__main__":
    unittest.main()
