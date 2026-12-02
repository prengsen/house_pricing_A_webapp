# House Pricing A — Webapp

Aplicación en Streamlit para que el equipo de negocio analice y visualice los datos de entrenamiento del modelo de precios de vivienda (Kaggle House Prices, Ames) del proyecto [house_pricing_A](https://github.com/prengsen/house_pricing_A), y pida predicciones al [API](https://github.com/prengsen/house_pricing_A_api).

> Estado: estructura inicial. Los módulos contienen solo su descripción; el código de la aplicación está pendiente.

## Pestañas

Se eligen desde el menú lateral:

| Pestaña | Contenido | Estado |
|---|---|---|
| Dashboard | Analítica y visualización de los datos de entrenamiento | En desarrollo |
| Predicciones | Predicciones de `SalePrice` usando el API | Pendiente |
| Usuario | Información general del usuario | Pendiente |

## Estructura

```
house_pricing_A_webapp/
├── app.py                # Configuración de la página y menú lateral
├── views/
│   ├── dashboard.py      # Pestaña Dashboard
│   ├── predicciones.py   # Pestaña Predicciones
│   └── usuario.py        # Pestaña Usuario
├── services/
│   ├── data.py           # Carga de los datos de entrenamiento
│   └── api.py            # Cliente del API de predicción
├── core/
│   └── config.py         # Rutas, URL del API y textos
├── components/           # Gráficas, KPIs y filtros reutilizables
├── data/
│   ├── train.csv             # Datos de entrenamiento (1,460 casas, 79 columnas + SalePrice)
│   └── data_description.txt  # Significado de columnas y códigos
├── requirements.txt
└── README.md
```

## Datos

`data/train.csv` es una copia de `data/raw/train.csv` del proyecto house_pricing_A (dataset de Kaggle House Prices). Incluye las 79 características originales de cada casa y su precio de venta (`SalePrice`) en dólares.

## Instalación

```bash
pip install -r requirements.txt
```

Pendiente: definir el entorno y fijar versiones.

## Ejecución

Una vez implementado `app.py`, desde la raíz del repositorio:

```bash
streamlit run app.py
```

La aplicación abre en http://localhost:8501.

Para la pestaña Predicciones, el API debe estar corriendo (por defecto en http://127.0.0.1:8000).
