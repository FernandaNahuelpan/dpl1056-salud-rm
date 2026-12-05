"""Módulo de adquisición y caché para datos de WDI y OpenStreetMap."""
import json
import hashlib
import time
from pathlib import Path
import requests
import pandas as pd

CARPETA_CACHE = Path("./cache_e1")
CARPETA_CACHE.mkdir(exist_ok=True)

def consultar_api(url, params=None, method="GET", data=None, reintentos=3):
    llave = f"{method}:{url}:{json.dumps(params, sort_keys=True)}:{json.dumps(data, sort_keys=True)}"
    archivo_cache = CARPETA_CACHE / f"{hashlib.md5(llave.encode()).hexdigest()}.json"
    if archivo_cache.exists():
        with open(archivo_cache, "r", encoding="utf-8") as f:
            return json.load(f)
    headers = {'User-Agent': 'DPL1056-Grupo02/1.0 (uso academico)'}
    for intento in range(reintentos):
        try:
            if method == "GET":
                r = requests.get(url, params=params, headers=headers, timeout=45)
            else:
                r = requests.post(url, data=data, headers=headers, timeout=60)
            r.raise_for_status()
            resultado = r.json()
            with open(archivo_cache, "w", encoding="utf-8") as f:
                json.dump(resultado, f)
            return resultado
        except Exception as e:
            if intento == reintentos - 1:
                raise RuntimeError(f"Error al conectar con {url}: {e}")
            time.sleep(2 ** (intento + 1))

CARPETA_DATA = Path("./data")
CARPETA_DATA.mkdir(exist_ok=True)


def descargar_wdi(indicador="SP.DYN.LE00.IN", anio="2022", nombre_csv="wdi_esperanza_vida_2022.csv"):
    """Descarga un indicador del Banco Mundial (WDI) y lo respalda en CSV."""
    url = f"https://api.worldbank.org/v2/country/all/indicator/{indicador}"
    params = {"format": "json", "date": anio, "per_page": 500}
    respuesta = consultar_api(url, params=params, method="GET")
    registros = respuesta[1] if isinstance(respuesta, list) and len(respuesta) > 1 else []
    filas = [
        {
            "iso3": r.get("countryiso3code"),
            "pais": r.get("country", {}).get("value"),
            "anio": r.get("date"),
            "indicador": indicador,
            "valor": r.get("value"),
        }
        for r in registros
        if r.get("countryiso3code")
    ]
    df = pd.DataFrame(filas)
    ruta_salida = CARPETA_DATA / nombre_csv
    df.to_csv(ruta_salida, index=False, encoding="utf-8")
    print(f"Respaldo guardado: {ruta_salida} ({len(df)} filas)")
    return df


def descargar_osm_salud_rm(nombre_csv="osm_centros_salud_rm.csv"):
    """Descarga clínicas y centros de salud de la RM desde Overpass API y los respalda en CSV."""
    url = "https://overpass-api.de/api/interpreter"
    query = """
    [out:json][timeout:60];
    area["name"="Región Metropolitana de Santiago"]["admin_level"="4"]->.rm;
    (
      node["amenity"="clinic"](area.rm);
      way["amenity"="clinic"](area.rm);
      node["healthcare"="centre"](area.rm);
      way["healthcare"="centre"](area.rm);
    );
    out center tags;
    """
    respuesta = consultar_api(url, method="POST", data={"data": query})
    elementos = respuesta.get("elements", [])
    filas = []
    for el in elementos:
        tags = el.get("tags", {})
        centro = el.get("center", {})
        filas.append({
            "osm_id": el.get("id"),
            "tipo_osm": el.get("type"),
            "nombre": tags.get("name"),
            "amenity": tags.get("amenity"),
            "healthcare": tags.get("healthcare"),
            "comuna": tags.get("addr:city") or tags.get("addr:suburb"),
            "lat": el.get("lat") or centro.get("lat"),
            "lon": el.get("lon") or centro.get("lon"),
        })
    df = pd.DataFrame(filas)
    ruta_salida = CARPETA_DATA / nombre_csv
    df.to_csv(ruta_salida, index=False, encoding="utf-8")
    print(f"Respaldo guardado: {ruta_salida} ({len(df)} filas)")
    return df


if __name__ == "__main__":
    descargar_wdi()
    descargar_osm_salud_rm()
