# StochasticChallenge · ECOBICI

Análisis de la redistribución de bicicletas en una subred de 12 estaciones alrededor de la 027 (Reforma–Havre), en días hábiles de octubre de 2026.

## Ejecutar los notebooks

Abre la raíz de este repositorio en VS Code. Ejecuta `uv sync --locked` en la terminal y selecciona el kernel de Python de `.venv`. Usa **Run All** en el notebook que quieras reproducir.

1. `stage1.ipynb` explora y limpia los viajes de octubre de 2026 y los compara con octubre de 2025.
2. `stage1_station_imbalance.ipynb` analiza la cobertura y los desequilibrios por estación y horario.
3. `stage2_3_station_027.ipynb` selecciona la subred, estima sus procesos de nacimiento y muerte y optimiza el inventario de apertura.

Los CSV comprimidos y el catálogo de estaciones están en `data/`. La limpieza compartida está en `src/stage1_data.py` y la descripción del reto en `Contexto/`.
