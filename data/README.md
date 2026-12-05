# Respaldo de Datos (`data/`)

Este directorio almacena copias estaticas en formato CSV (< 10 MB) extraidas desde las APIs publicas utilizadas en el analisis, asegurando su reproducibilidad incluso ante interrupciones temporales de los servicios externos.

## Archivos incluidos

| Archivo | Fuente | Licencia | Fecha de descarga | Registros |
| :--- | :--- | :--- | :--- | :--- |
| `wdi_esperanza_vida_2022.csv` | Banco Mundial — World Development Indicators (`SP.DYN.LE00.IN`) | CC BY 4.0 | 2026-12-05 | 261 filas |
| `osm_centros_salud_rm.csv` | OpenStreetMap via Overpass API (`amenity=clinic`, `healthcare=centre`, RM) | ODbL 1.0 | 2026-12-05 | 476 filas |

## Como regenerar los archivos

Desde la raiz del repositorio, con las dependencias de `requirements.txt` instaladas, ejecutar:

```bash
python3 src/carga_datos.py
```

El script utiliza `consultar_api()` con cache local y reintentos automaticos para descargar nuevamente ambas fuentes y sobrescribir los respaldos CSV en esta carpeta.
