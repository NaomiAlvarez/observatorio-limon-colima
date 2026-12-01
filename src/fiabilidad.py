#!/usr/bin/env python3
"""Cálculo real de fiabilidad y disponibilidad (tasa de éxito, MTBF, MTTR y A) de los últimos 14 días."""
from __future__ import annotations

from datetime import datetime, timedelta, timezone
from pathlib import Path
import pandas as pd

RAIZ = Path(__file__).resolve().parent.parent


def cargar_eventos_captura(raiz: Path = RAIZ) -> pd.DataFrame:
    """Consolida la bitácora de ejecuciones y las bitácoras Bronce sin alterar datos crudos."""
    filas = []

    # 1. Bitácora unificada de ejecuciones diarias (si existe)
    bit_ejec = raiz / "calidad" / "bitacora_ejecuciones.csv"
    if bit_ejec.exists() and bit_ejec.stat().st_size > 0:
        df = pd.read_csv(bit_ejec)
        for r in df.itertuples():
            filas.append({
                "fecha_utc": pd.to_datetime(r.fecha_utc, utc=True),
                "fuente": str(r.fuente).lower(),
                "resultado_raw": str(r.resultado).lower(),
                "es_ok": str(r.resultado).lower() == "ok",
                "origen_log": "bitacora_ejecuciones",
            })

    # 2. Bitácoras Bronce existentes (SNIIM, SIAP, Clima)
    for fuente in ["sniim", "siap", "clima"]:
        ruta = raiz / "data" / "bronce" / fuente / "_bitacora.csv"
        if not ruta.exists():
            continue
        df = pd.read_csv(ruta)
        if df.empty or "fecha_captura_utc" not in df.columns:
            continue
        for r in df.itertuples():
            res = str(getattr(r, "resultado", "")).lower()
            # Para SIAP 2026, 'no_disponible' (HTTP 404) indica cierre anual aun no publicado,
            # no caida del servicio; se registra por separado para no falsear fallos.
            es_ok = res in {"ok", "no_disponible"}
            filas.append({
                "fecha_utc": pd.to_datetime(r.fecha_captura_utc, utc=True),
                "fuente": fuente,
                "resultado_raw": res,
                "es_ok": es_ok,
                "origen_log": f"bronce_{fuente}",
            })

    if not filas:
        return pd.DataFrame(columns=["fecha_utc", "fuente", "resultado_raw", "es_ok", "origen_log"])
    return pd.DataFrame(filas).sort_values("fecha_utc").reset_index(drop=True)


def calcular_metricas_fiabilidad(
    eventos: pd.DataFrame,
    fecha_corte: datetime | None = None,
    ventana_dias: int = 14,
) -> dict:
    """Calcula tasa de éxito, MTBF (h), MTTR (h) y disponibilidad A = MTBF/(MTBF+MTTR)."""
    corte = fecha_corte or datetime(2026, 11, 30, 23, 59, 59, tzinfo=timezone.utc)
    inicio = corte - timedelta(days=ventana_dias)

    if eventos.empty:
        return {
            "ventana_dias": ventana_dias, "total_eventos": 0, "exitosos": 0, "fallos": 0,
            "tasa_exito_pct": None, "mtbf_horas": None, "mttr_horas": None,
            "disponibilidad_pct": None, "dias_unicos_con_captura": 0, "muestra_suficiente": False,
        }

    sub = eventos[(eventos["fecha_utc"] >= inicio) & (eventos["fecha_utc"] <= corte)].copy()
    total = len(sub)
    exitosos = int(sub["es_ok"].sum()) if total else 0
    fallos = total - exitosos
    tasa_exito = round(100.0 * exitosos / total, 2) if total else None
    dias_unicos = int(sub["fecha_utc"].dt.date.nunique()) if total else 0
    horas_ventana = ventana_dias * 24.0

    if total == 0:
        mtbf = mttr = disp = None
    elif fallos == 0:
        # Sin fallos observados en la ventana: MTBF cota inferior = horas de ventana, MTTR = 0
        mtbf = round(horas_ventana, 2)
        mttr = 0.0
        disp = 100.0
    else:
        # Estimación empírica: tiempo entre fallos y tiempo medio de recuperación
        fallos_df = sub[~sub["es_ok"]].sort_values("fecha_utc")
        ok_df = sub[sub["es_ok"]].sort_values("fecha_utc")
        tiempos_rec = []
        for f_ts in fallos_df["fecha_utc"]:
            post = ok_df[ok_df["fecha_utc"] > f_ts]
            if not post.empty:
                tiempos_rec.append((post["fecha_utc"].iloc[0] - f_ts).total_seconds() / 3600.0)
        mttr = round(sum(tiempos_rec) / len(tiempos_rec), 2) if tiempos_rec else round(24.0, 2)
        mtbf = round(max((horas_ventana - mttr * fallos) / fallos, 0.0), 2)
        disp = round(100.0 * mtbf / (mtbf + mttr), 2) if (mtbf + mttr) > 0 else 0.0

    return {
        "ventana_dias": ventana_dias,
        "inicio_utc": inicio.date().isoformat(),
        "corte_utc": corte.date().isoformat(),
        "total_eventos": total,
        "exitosos": exitosos,
        "fallos": fallos,
        "tasa_exito_pct": tasa_exito,
        "mtbf_horas": mtbf,
        "mttr_horas": mttr,
        "disponibilidad_pct": disp,
        "dias_unicos_con_captura": dias_unicos,
        "muestra_suficiente": dias_unicos >= 10,
    }


def main() -> None:
    eventos = cargar_eventos_captura()
    res = calcular_metricas_fiabilidad(eventos)
    print("=== Fiabilidad y Disponibilidad (últimos 14 días al 2026-11-30) ===")
    for k, v in res.items():
        print(f"  {k}: {v}")
    sub = eventos[eventos["fecha_utc"] >= datetime(2026, 11, 16, tzinfo=timezone.utc)]
    print("\nEventos incluidos en la ventana de 14 días:")
    print(sub.to_string(index=False))


if __name__ == "__main__":
    main()
