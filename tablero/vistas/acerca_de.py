"""Vista 6: Acerca del observatorio, fuentes, licencias, equipo y privacidad."""

from __future__ import annotations

import pandas as pd
import streamlit as st


def render() -> None:
    st.title("Acerca del observatorio")
    st.caption("Fuentes públicas, licencias, privacidad y equipo responsable.")

    st.subheader("Fuentes de datos y licencias")
    fuentes = pd.DataFrame(
        [
            {
                "Fuente": "SNIIM (Secretaría de Economía)",
                "Qué aporta": "Precios diarios al mayoreo de limón con semilla #4 Primera",
                "Enlace": "http://www.economia-sniim.gob.mx/",
                "Licencia declarada": "Portal público gubernamental (sin licencia abierta específica declarada)",
            },
            {
                "Fuente": "SIAP (SADER)",
                "Qué aporta": "Cierre agrícola anual municipal (producción, superficie y precio rural)",
                "Enlace": "https://nube.agricultura.gob.mx/cierre_agricola/",
                "Licencia declarada": "Datos públicos gubernamentales (sin licencia reutilizable específica declarada)",
            },
            {
                "Fuente": "Open-Meteo (Archive API)",
                "Qué aporta": "Temperatura media, mínima, máxima y precipitación diaria por zona productora",
                "Enlace": "https://open-meteo.com/",
                "Licencia declarada": "CC BY 4.0 (uso no comercial / atribución abierta)",
            },
        ]
    )
    st.dataframe(fuentes, use_container_width=True, hide_index=True)

    st.warning(
        "**Advertencia legal importante:** ni **SNIIM** ni **SIAP** declaran una licencia reutilizable "
        "específica en sus portales. El dataset derivado limpio del observatorio se publica bajo "
        "**CC BY 4.0** únicamente sobre la integración, limpieza y documentación propias, respetando "
        "siempre los términos de origen, `robots.txt` y pausas mínimas de 1 segundo entre peticiones."
    )

    st.subheader("Privacidad y ética de datos")
    st.success(
        "**Cero datos personales:** este observatorio no captura, almacena ni procesa nombres de "
        "personas, teléfonos, correos, direcciones particulares ni datos financieros individuales. "
        "Toda la información corresponde a precios mayoristas públicos, estadísticas agrícolas "
        "municipales y registros meteorológicos abiertos."
    )

    st.subheader("Equipo y proyecto")
    st.markdown(
        """
        - **Proyecto integrador:** TRUSTED DATA LAB — Tecnológico Nacional de México, Campus Colima.
        - **Equipo:** Laura Naomi Alvarez Neri y Gonzalo Fletes Vazquez.
        - **Docentes:** Armando Román Gallardo Heredia (Ingeniería de Datos) y Mónico Joel Sánchez Velasco (Análisis Estadístico para la Ciencia de Datos).
        - **Uso de IA generativa:** se emplearon herramientas de IA generativa (Claude, ChatGPT y Gemini) como apoyo para estructurar el código del tablero, pruebas y documentación; todas las cifras, cargas PCA, pruebas estadísticas y pronósticos provienen directamente de los archivos verificados del repositorio.
        """
    )


render()
