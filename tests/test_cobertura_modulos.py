"""Pruebas unitarias offline para integracion, exportacion, captura diaria y clima."""

from __future__ import annotations

import gzip
import json
import subprocess
from pathlib import Path
from unittest import mock

import pandas as pd

from src import clima_captura, ejecutar_captura_diaria, exportar_pronostico, integracion
from src.limpieza import reducir


def _crear_html_sniim(ruta: Path) -> None:
    html = """
    <html><body>
    <table>
      <tr>
        <td>Fecha</td><td>Presentación</td><td>Origen</td><td>Destino</td>
        <td>Precio Min</td><td>Precio Max</td><td>Precio Frec</td><td>Obs</td>
      </tr>
      <tr>
        <td>Frutas</td><td>Frutas</td><td>Frutas</td><td>Frutas</td>
        <td>Frutas</td><td>Frutas</td><td>Frutas</td><td></td>
      </tr>
      <tr>
        <td>05/03/2025</td><td>Caja de 20 kg</td><td>Colima</td><td>Colima: Central</td>
        <td>18.0</td><td>24.0</td><td>21.0</td><td></td>
      </tr>
      <tr>
        <td>06/03/2025</td><td>Caja de 20 kg</td><td>Michoacán de Ocampo</td><td>Jalisco: Guadalajara</td>
        <td>16.0</td><td>22.0</td><td>19.0</td><td></td>
      </tr>
    </table>
    </body></html>
    """
    ruta.parent.mkdir(parents=True, exist_ok=True)
    ruta.write_text(html, encoding="utf-8")


def _crear_siap_gz(ruta: Path) -> None:
    csv_texto = (
        "Anio,Nomestado,Nommunicipio,Nomcultivo,Nommodalidad,Nomcicloproductivo,"
        "Sembrada,Cosechada,Siniestrada,Volumenproduccion,Rendimiento,Precio,Valorproduccion\n"
        "2025,Colima,Tecoman,Limón,Riego,Perennes,100,95,0,1500,15.79,8000,12000000\n"
        "2025,Michoacán de Ocampo,Apatzingan,Limón,Riego,Perennes,200,190,0,3000,15.79,7500,22500000\n"
        "2025,Colima,Colima,Limonium,Riego,Perennes,10,10,0,50,5.0,1000,50000\n"
    )
    ruta.parent.mkdir(parents=True, exist_ok=True)
    with gzip.open(ruta, "wt", encoding="latin-1") as f:
        f.write(csv_texto)


def _crear_clima_json(ruta: Path) -> None:
    payload = {
        "daily": {
            "time": ["2025-03-05", "2025-03-06"],
            "temperature_2m_mean": [26.5, 27.0],
            "temperature_2m_min": [20.0, 20.5],
            "temperature_2m_max": [33.0, 33.5],
            "precipitation_sum": [0.0, 2.5],
        }
    }
    ruta.parent.mkdir(parents=True, exist_ok=True)
    ruta.write_text(json.dumps(payload), encoding="utf-8")


def test_exportar_pronostico_y_pca_en_directorio_temporal(tmp_path: Path) -> None:
    df_pron, df_met = exportar_pronostico.exportar_pronostico(dir_salida=tmp_path)
    df_pca = exportar_pronostico.exportar_proyeccion_pca(dir_salida=tmp_path)

    assert len(df_pron) == 6
    assert (tmp_path / "pronostico_colima.csv").exists()
    assert (tmp_path / "metricas_modelos.csv").exists()
    assert (tmp_path / "pca_proyeccion_estados.csv").exists()
    assert df_met.loc[0, "modelo"] == "ARIMA(2, 0, 0)"
    assert len(df_pca) == 136


def test_integracion_completa_offline(tmp_path: Path) -> None:
    dir_sniim = tmp_path / "sniim"
    dir_siap = tmp_path / "siap"
    dir_clima = tmp_path / "clima"

    html_path = dir_sniim / "limon_c_semilla" / "2025-03-01_2025-03-10.html"
    _crear_html_sniim(html_path)
    html_path.with_name(html_path.name + ".metadata.json").write_text(
        json.dumps({"sha256": "abc123"}), encoding="utf-8"
    )
    (dir_sniim / "_bitacora.csv").write_text(
        "archivo,fecha_captura_utc,sha256\n"
        "2025-03-01_2025-03-10.html,2025-03-10T12:00:00+00:00,sha_sniim\n",
        encoding="utf-8",
    )

    siap_path = dir_siap / "municipal" / "cierre_2025.csv.gz"
    _crear_siap_gz(siap_path)
    (dir_siap / "_bitacora.csv").write_text(
        "archivo,fecha_captura_utc,sha256\n"
        "cierre_2025.csv.gz,2025-03-10T12:00:00+00:00,sha_siap\n",
        encoding="utf-8",
    )

    _crear_clima_json(dir_clima / "colima_2025-03-01_2025-03-10.json")
    _crear_clima_json(dir_clima / "michoacan_2025-03-01_2025-03-10.json")

    integrado, sniim_d, siap_h, clima_d, bitacoras = integracion.integrar(
        dir_sniim, dir_siap, dir_clima
    )
    assert len(sniim_d) == 2
    assert len(siap_h) == 2  # Limonium filtrado
    assert len(clima_d) == 4
    assert len(integrado) == 2
    assert "linaje_id" in integrado.columns
    assert "sniim" in bitacoras

    # Fallback de sidecar cuando el archivo no esta en bitacora
    fecha_fb, sha_fb = integracion._info_archivo_bronce(html_path, {})
    assert sha_fb == "abc123"
    assert len(fecha_fb) > 10


def test_reducir_elimina_columnas_redundantes() -> None:
    df = pd.DataFrame(
        {
            "anio_mes": pd.to_datetime(["2025-01-01", "2025-01-01", "2025-02-01", "2025-02-01"]),
            "anio": [2025, 2025, 2025, 2025],
            "estado": ["colima", "guerrero", "michoacan", "sinaloa"],
            "precio_frec_media": [20.0, 30.0, 18.0, 14.0],
            "sembrada_ha": [100.0, 50.0, 200.0, 80.0],
            "cosechada_ha": [100.0, 50.0, 200.0, 80.0],  # correlacion 1.0 con sembrada_ha
            "produccion_ton": [1500.0, 700.0, 3100.0, 1100.0],
            "valor_produccion": [12000.0, 5600.0, 24000.0, 9000.0],
            "siap_imputado": [False, False, False, False],
        }
    )
    sniim_d = pd.DataFrame({"es_duplicado": [False, False, False, False]})
    reducido, eliminadas = reducir(df, df, sniim_d)
    assert len(reducido) == 4
    assert isinstance(eliminadas, dict)
    assert "sembrada_ha" in eliminadas


def test_ejecutar_captura_diaria_offline(tmp_path: Path) -> None:
    bit = tmp_path / "bitacora.csv"
    ejecutar_captura_diaria.registrar_ejecucion("sniim", "ok", 1.25, "", ruta_bitacora=bit)
    assert bit.exists()

    with (
        mock.patch.object(ejecutar_captura_diaria, "BITACORA", bit),
        mock.patch.object(
            ejecutar_captura_diaria.subprocess,
            "run",
            return_value=subprocess.CompletedProcess(args=[], returncode=0, stdout="ok", stderr=""),
        ),
    ):
        assert ejecutar_captura_diaria.correr_comando("sniim", ["echo", "ok"]) is True
        assert ejecutar_captura_diaria.main() == 0

    with (
        mock.patch.object(ejecutar_captura_diaria, "BITACORA", bit),
        mock.patch.object(
            ejecutar_captura_diaria.subprocess,
            "run",
            return_value=subprocess.CompletedProcess(args=[], returncode=1, stdout="", stderr="err"),
        ),
    ):
        assert ejecutar_captura_diaria.correr_comando("siap", ["false"]) is False

    with (
        mock.patch.object(ejecutar_captura_diaria, "BITACORA", bit),
        mock.patch.object(
            ejecutar_captura_diaria.subprocess,
            "run",
            side_effect=RuntimeError("timeout"),
        ),
    ):
        assert ejecutar_captura_diaria.correr_comando("siap", ["cmd"]) is False


def test_clima_captura_offline_con_mocks(tmp_path: Path) -> None:
    url = clima_captura.construir_url(18.91, -103.88, "2025-01-01", "2025-01-05")
    assert "latitude=18.91" in url
    assert len(clima_captura.calcular_sha256_bytes(b"hola")) == 64

    destino = tmp_path / "data" / "bronce" / "clima"
    bit = destino / "_bitacora.csv"

    class FakeResp:
        status = 200

        def read(self) -> bytes:
            return b'{"daily": {"time": ["2025-01-01"]}}'

        def __enter__(self):
            return self

        def __exit__(self, *args):
            return False

    coords_test = {"colima": {"lat": 18.91, "lon": -103.88, "municipio": "Tecoman"}}
    with (
        mock.patch.object(clima_captura, "RAIZ", tmp_path),
        mock.patch.object(clima_captura, "DESTINO", destino),
        mock.patch.object(clima_captura, "BITACORA", bit),
        mock.patch.object(clima_captura, "COORDENADAS_ORIGEN", coords_test),
        mock.patch.object(clima_captura.time, "sleep", return_value=None),
        mock.patch.object(clima_captura.urllib.request, "urlopen", return_value=FakeResp()),
    ):
        generados = clima_captura.capturar_clima("2025-01-01", "2025-01-05", forzar=True)
        assert len(generados) == 1
        assert bit.exists()
        # Segunda llamada sin forzar omite descarga existente
        generados2 = clima_captura.capturar_clima("2025-01-01", "2025-01-05", forzar=False)
        assert len(generados2) == 1
