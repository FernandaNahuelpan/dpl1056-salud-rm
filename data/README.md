# Datos del proyecto

Respaldos CSV usados **solo si las APIs no responden** (se declara en el notebook).

| Archivo | Fuente | Licencia | Fecha de descarga | Cómo regenerarlo |
|---|---|---|---|---|
| `wdi_global_respaldo.csv` | Banco Mundial, World Development Indicators (API v2) | CC BY 4.0 | <<AAAA-MM-DD>> | Ejecutar la sección «Datos» del notebook `notebooks/E1.ipynb` con `USAR_RESPALDO = False`; la función de carga guarda el CSV. |
| `osm_rm_respaldo.csv` | OpenStreetMap vía Overpass API | ODbL · © colaboradores de OpenStreetMap | <<AAAA-MM-DD>> | Ejecutar la consulta Overpass QL final del notebook (categoría: <<clave=valor>>, Región Metropolitana). |

Notas:
- Los datos conservan la licencia de su fuente; la licencia MIT del repositorio cubre solo el código.
- Ningún archivo supera 10 MB.
