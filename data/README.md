# Respaldo y Reproducibilidad de Datos (E1/E2)

Este directorio documenta el origen, estructura y licencias de los datos utilizados en el análisis de salud metropolitana.

## Fuentes de Datos

1. **World Development Indicators (WDI) - Banco Mundial**
   - **Indicadores:** SP.DYN.LE00.IN (Esperanza de vida), SH.XPD.CHEX.GD.ZS (Gasto en salud % PIB), NY.GDP.PCAP.PP.CD (PIB per cápita PPA).
   - **Licencia:** Creative Commons Attribution 4.0 International (CC BY 4.0).
   - **Fecha de extracción:** 2026-12-04.

2. **OpenStreetMap (OSM) - Infraestructura Asistencial RM**
   - **Extracción:** API Overpass.
   - **Etiquetas utilizadas:** `amenity=hospital`, `amenity=clinic`, `amenity=doctors`, `amenity=pharmacy`.
   - **Licencia:** Open Database License (ODbL).
   - **Fecha de extracción:** 2026-12-04.

## Procedimiento de Regeneración
Para reproducir la descarga y actualización de las consultas en caché, ejecutar las funciones modularizadas en `src/carga_datos.py` o regenerar las celdas correspondientes en `notebooks/E1.ipynb`.
