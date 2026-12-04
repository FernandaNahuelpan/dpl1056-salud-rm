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
