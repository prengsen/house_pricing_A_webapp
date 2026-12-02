# CLAUDE.md — house_pricing_A_webapp

Webapp en Streamlit para que el equipo de negocio analice y visualice los datos de entrenamiento del modelo de `SalePrice` (Kaggle House Prices, Ames) y, más adelante, pida predicciones al API.

## Reglas de trabajo con el usuario

- Trabajar en español.
- Si algo no está claro, preguntar; no asumir. Hacer solo lo que se pide ("no hagas nada más").
- Git: autor del repo `Preng Biba <prengsen@galileo.edu>` (ya configurado con `git config --local`). Mensajes de commit en español.
- Trabajar los cambios en una rama (`feature/...`), con commit, push y PR hacia `main` para revisión, solo cuando el usuario lo pida. No hacer merge del PR.
- Antes de cualquier `git push` o `gh repo create`, confirmar la cuenta de GitHub. `gh` tiene dos cuentas: `prengsen` (la usada para estos proyectos) y `prengsenScilambda`; verificar con `gh auth status` cuál está activa. El repo ya tiene configurado `credential.https://github.com.helper` vacío seguido de `!gh auth git-credential`, para que git use la cuenta activa de `gh` y no la del llavero de macOS.
- Git local es 2.23: no soporta `git init -b` (usar `git init` y luego `git symbolic-ref HEAD refs/heads/main`).

## Proyectos relacionados (carpetas hermanas)

- `../house_pricing_A`: entrenamiento del modelo (Cookiecutter Data Science v2, paquete `house_pricing_a`, conda env `env_house_pricing_a`, Python 3.11). Repo: https://github.com/prengsen/house_pricing_A
  - Datos crudos en `data/raw/` (no versionados allá). `data/processed/train.csv` ya está transformado (solo 30 features preprocesadas): no sirve para analítica de negocio.
  - Modelo champion: Gradient Boosting sobre `log1p(SalePrice)`, 30 features de `pipeline_config.yaml` (`MODEL_FEATURES`: 10 continuas, 10 discretas, 10 categóricas). RMSE real en validación 27,015, NRMSE 0.0380.
- `../house_pricing_A_api`: API FastAPI que sirve el modelo. Repo: https://github.com/prengsen/house_pricing_A_api
  - Se levanta desde su raíz con `conda activate env_house_pricing_a` y `uvicorn app.main:app --reload` (http://127.0.0.1:8000, Swagger en `/docs`).
  - `POST /predict_one_row`: objeto JSON con las 79 columnas crudas (todas opcionales, nombres originales del CSV, incluidos `1stFlrSF`, `2ndFlrSF`, `3SsnPorch`) → `{"prediccion": float, "timestamp": datetime UTC}`.
  - `POST /predict_multiple_rows`: arreglo de esos objetos → arreglo de `{"uuid", "prediccion", "timestamp"}` en el mismo orden. Está en la rama `feature/predict-multiple-rows`, PR #1 abierto (puede no estar aún en `main`).
  - Entradas inválidas responden 422.

## Decisiones tomadas (2026-12-01)

- Framework: Streamlit.
- Menú lateral con `st.sidebar.radio` en `app.py`, que elige la vista a mostrar; cada pestaña es un módulo en `views/` (no se usa `st.navigation` ni `streamlit-option-menu`).
- Pestañas: **Dashboard** (analítica de los datos de entrenamiento), **Predicciones** (pide predicciones al API) y **Usuario** (información general del usuario). Por ahora solo se desarrolla Dashboard; las otras dos deben aparecer en el menú, sin contenido.
- Datos: copia dentro del repo en `data/` de `../house_pricing_A/data/raw/train.csv` (1,460 casas, `Id` + 79 columnas + `SalePrice` en dólares) y `data_description.txt` (significado de columnas y códigos). Se versionan en git.
- Extras elegidos: README, `requirements.txt` y `.gitignore`. No se pidieron Dockerfile, tests, `.streamlit/config.toml` ni entorno propio; no agregarlos sin preguntar.

## Estructura

```
app.py                  # Configuración de la página y menú lateral
views/dashboard.py      # Pestaña Dashboard (analítica)
views/predicciones.py   # Pestaña Predicciones (usa el API)
views/usuario.py        # Pestaña Usuario
services/data.py        # Carga de datos con caché (st.cache_data)
services/api.py         # Cliente HTTP del API
core/config.py          # Rutas de datos, URL del API, textos
components/             # Gráficas, tarjetas de KPIs y filtros reutilizables
data/                   # train.csv y data_description.txt
```

Vistas: arman la pantalla y delegan. Servicios: datos y llamadas al API. Componentes: piezas visuales reutilizables. Configuración: centralizada en `core`.

## Estado actual

- Estructura creada; cada módulo `.py` solo tiene su docstring, sin código.
- `requirements.txt` lista `streamlit`, `pandas` y `requests`, sin versiones.
- Streamlit NO está instalado en `env_house_pricing_a` (ni plotly).
- Git: `git init` en rama `main`, sin commits y sin remoto. Repo de GitHub aún no creado.

## Pendiente (preguntar al usuario antes de decidir)

- Entorno: instalar Streamlit en `env_house_pricing_a` o crear uno propio. Fijar versiones en `requirements.txt`.
- Librería de gráficas (plotly, altair, las nativas de Streamlit...).
- Contenido del Dashboard: KPIs, gráficas, filtros y qué preguntas de negocio responde.
- Implementar el menú en `app.py` con las tres pestañas.
- Primer commit y creación del repo en GitHub (cuenta y visibilidad; `house_pricing_A` y el API son públicos en `prengsen`).
- Más adelante: pestañas Predicciones (URL del API, formulario de entrada) y Usuario (qué información y de dónde sale).
