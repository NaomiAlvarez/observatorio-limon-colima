#!/usr/bin/env python3
"""Ejecuta las capturas diarias (SNIIM, SIAP) y registra cada corrida en calidad/bitacora_ejecuciones.csv."""
from __future__ import annotations

import csv
import subprocess
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
BITACORA = RAIZ / "calidad" / "bitacora_ejecuciones.csv"
ENCABEZADO = ["fecha_utc", "fuente", "resultado", "duracion_seg", "mensaje_error"]


def registrar_ejecucion(
    fuente: str,
    resultado: str,
    duracion_seg: float,
    mensaje_error: str = "",
    ruta_bitacora: Path | None = None,
    fecha_utc: str | None = None,
) -> None:
    ruta = ruta_bitacora or BITACORA
    ruta.parent.mkdir(parents=True, exist_ok=True)
    nueva = not ruta.exists() or ruta.stat().st_size == 0
    fila = {
        "fecha_utc": fecha_utc or datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "fuente": fuente,
        "resultado": resultado,
        "duracion_seg": round(float(duracion_seg), 2),
        "mensaje_error": mensaje_error.replace("\n", " ").strip()[:300],
    }
    with ruta.open("a", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=ENCABEZADO)
        if nueva:
            writer.writeheader()
        writer.writerow(fila)


def correr_comando(fuente: str, cmd: list[str]) -> bool:
    t0 = time.perf_counter()
    try:
        res = subprocess.run(cmd, cwd=RAIZ, capture_output=True, text=True, timeout=300)
        dur = time.perf_counter() - t0
        if res.returncode == 0:
            registrar_ejecucion(fuente, "ok", dur, "")
            return True
        err = res.stderr.strip() or res.stdout.strip() or f"returncode={res.returncode}"
        registrar_ejecucion(fuente, "fallo", dur, err)
        return False
    except Exception as exc:
        registrar_ejecucion(fuente, "fallo", time.perf_counter() - t0, str(exc))
        return False


def main() -> int:
    ok_sniim = correr_comando("sniim", [sys.executable, "src/sniim_captura.py", "--ultimos-dias", "14"])
    ok_siap = correr_comando("siap", [sys.executable, "src/siap_captura.py"])
    return 0 if (ok_sniim and ok_siap) else 1


if __name__ == "__main__":
    raise SystemExit(main())
