# StochasticChallenge · ECOBICI

Análisis de la redistribución de bicicletas en una subred de 12 estaciones alrededor de la 208 (Hesiodo–Lamartine), en días hábiles de octubre de 2026.

## Ejecutar los notebooks

Abre la raíz de este repositorio en VS Code. Ejecuta `uv sync --locked` en la terminal y selecciona el kernel de Python de `.venv`. Usa **Run All** en el notebook que quieras reproducir.

1. `stage1.ipynb` explora y limpia los viajes de octubre de 2026 y los compara con octubre de 2025; al final selecciona la subred de la 208.
2. `stage1_station_imbalance.ipynb` analiza la cobertura y los desequilibrios por estación y horario.
3. `stage2.ipynb` define el modelo de nacimiento y muerte por estación y estima sus tasas horarias.
4. `stage3.ipynb` deriva las fallas esperadas y optimiza el inventario de apertura de cada pico.
5. `stage4.ipynb` simula el modelo, lo valida y compara las asignaciones bajo varios escenarios de demanda con los criterios de decisión del curso.

Para ejecutar un notebook desde la terminal sin abrir VS Code: `uv run --with nbconvert jupyter nbconvert --to notebook --execute --inplace stage4.ipynb`.

Los CSV comprimidos y el catálogo de estaciones están en `data/`. La limpieza compartida está en `src/stage1_data.py` y la descripción del reto en `Contexto/`.
