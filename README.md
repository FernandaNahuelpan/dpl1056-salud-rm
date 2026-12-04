# <<TÍTULO DECLARATIVO DEL PROYECTO>>

> **Big Idea.** Para el Gobierno Regional Metropolitano, <<hallazgo>> implica <<acción>>, porque <<qué está en juego>>.

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/USUARIO/dpl1056-TEMA/blob/main/notebooks/E1.ipynb)

## 1. Preguntas

- **P1 (Banco Mundial):** <<pregunta>>
- **P2 (OpenStreetMap):** <<pregunta>>

## 2. Hallazgos

### <<Hallazgo 1 como título declarativo>>
![<<Texto alternativo que describe el hallazgo>>](figures/b1_distribucion.png)

### <<Hallazgo 2 como título declarativo>>
![<<Texto alternativo>>](figures/b2_relacion.png)

### <<Hallazgo 3 (opcional)>>
![<<Texto alternativo>>](figures/b5_geoespacial.png)

## 3. Cómo reproducir

1. Haga clic en la insignia **Open in Colab** de arriba.
2. En Colab: *Entorno de ejecución → Reiniciar y ejecutar todo*.
3. Dependencias y versiones: ver `requirements.txt` (la primera celda del notebook imprime las versiones usadas).
4. Si las APIs no responden, el notebook lee los respaldos de `data/` desde su URL «raw».

Para ejecutar localmente: `pip install -r requirements.txt` y abrir `notebooks/E1.ipynb` en Jupyter.

## 4. Estructura

| Carpeta / archivo | Contenido |
|---|---|
| `notebooks/` | Notebook del análisis (sin salidas). |
| `figures/` | Figuras de la E1 exportadas por código. |
| `data/` | Respaldos CSV y `data/README.md` (fuente, licencia, fecha, regeneración). |
| `src/` | <<Módulos reutilizables, si existen>>. |
| `requirements.txt` | Bibliotecas con versión. |
| `LICENSE` | MIT (código). |

## 5. Fuentes y licencias

- Banco Mundial, *World Development Indicators* — CC BY 4.0.
- OpenStreetMap, vía Overpass API — ODbL · © colaboradores de OpenStreetMap.
- Código: licencia MIT. Los datos conservan la licencia de su fuente.

## 6. Equipo, contribuciones y uso de IA

| Integrante | Rol | Pull requests principales |
|---|---|---|
| <<Fernanda Nahuelpán (@FernandaNahuelpan)>> | <<Creador del repositorio #1>> | #<<n>> <<título>> |
| <<Carla Sanhueza (@carlasanhueza )>> | <<B1>> | #<<n>> <<título>> |
| <<Constanza Medina (@constanzalaramedina)>> | <<B2>> | #<<n>> <<título>> |
| <<Maira Carvacho (@MairaCarvacho)>> | <<B3>> | #<<n>> <<título>> |

**Uso de IA generativa:** <<Gemini)>> — <<propósito: explicar y orientar el flujo de Git, revisar plantillas de documentación, correcciones de errores frecuentes o cambios en archivos originales>>. Las decisiones analíticas y de diseño son del equipo.

## Distribución de Responsabilidades y Mejoras Visuales (E2)

El desarrollo del proyecto se estructura mediante ramas por funcionalidad (*feature branches*), Pull Requests con revisión por pares obligatoria y vinculación formal a Issues:

| Integrante | Issue Asignado | Rama de Trabajo | Tarea Analítica / Entregable |
| :--- | :--- | :--- | :--- |
| **Fernanda Nahuelpan** | `#1` *(Cerrado)* | `refactor/carga-datos-y-respaldos` | Arquitectura de datos: carga modularizada (`src/carga_datos.py`), respaldos CSV, perfil de calidad WDI/OSM y documentación en `data/README.md`. |
| **Carla Sanhueza** | `#2` *(En progreso)* | `feat/ecdf-distribucion-b1` | **Mejora B1 (Distribución):** Reemplazo de histogramas por curvas ECDF y percentiles anotados para la brecha de esperanza de vida regional. |
| **Maira** | `#3` *(Pendiente)* | `feat/dispersion-gasto-salud-b2` | **Mejora B2 (Relación):** Scatter plot con curvas de tendencia no lineal y rendimientos decrecientes entre gasto en salud y resultados sanitarios. |
| **Constanza** | `#4` *(Pendiente)* | `feat/series-temporales-b3` | **Mejora B3 (Evolución temporal):** Series de tiempo con bandas de dispersión regional y anotación del quiebre estructural 2019-2021. |

### Flujo de Trabajo y Control de Calidad
1. **Protección de rama:** La rama `main` exige aprobación formal de al menos un revisor por PR.
2. **Convención de commits:** Se utiliza *Conventional Commits* (`feat:`, `fix:`, `docs:`, `refactor:`).
3. **Limpieza de notebooks:** Antes de cada commit, los archivos `.ipynb` deben reiniciarse y limpiarse de salidas pesadas (`Clear All Outputs`) para preservar la reproducibilidad y legibilidad del historial.
