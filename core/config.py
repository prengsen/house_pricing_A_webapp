"""Parámetros de la webapp: rutas de datos, URL del API y textos generales."""

from pathlib import Path

# Rutas
RAIZ = Path(__file__).resolve().parent.parent
RUTA_DATOS = RAIZ / "data" / "train.csv"
RUTA_DESCRIPCION = RAIZ / "data" / "data_description.txt"

# Textos generales
TITULO_APP = "House Pricing A"
ICONO_APP = "🏠"
PESTANAS = ["Dashboard", "Predicciones", "Usuario"]

# Códigos del CSV que no coinciden con los de data_description.txt (código CSV -> código descripción)
ALIAS_CODIGOS = {
    "Neighborhood": {"NAmes": "Names"},
    "BldgType": {"2fmCon": "2FmCon", "Duplex": "Duplx", "Twnhs": "TwnhsI"},
}

# Traducciones al español (tienen prioridad sobre data_description.txt, que está en inglés).
# Los vecindarios se dejan con su nombre propio de data_description.txt.
TRADUCCIONES = {
    "BldgType": {
        "1Fam": "Unifamiliar aislada",
        "2FmCon": "Bifamiliar (convertida de unifamiliar)",
        "Duplx": "Dúplex",
        "TwnhsE": "Townhouse de esquina",
        "TwnhsI": "Townhouse interior",
    },
    "HouseStyle": {
        "1Story": "Un nivel",
        "1.5Fin": "Nivel y medio (2.º nivel terminado)",
        "1.5Unf": "Nivel y medio (2.º nivel sin terminar)",
        "2Story": "Dos niveles",
        "2.5Fin": "Dos niveles y medio (terminado)",
        "2.5Unf": "Dos niveles y medio (sin terminar)",
        "SFoyer": "Split foyer",
        "SLvl": "Split level",
    },
    "OverallQual": {
        10: "Excelente+",
        9: "Excelente",
        8: "Muy buena",
        7: "Buena",
        6: "Sobre el promedio",
        5: "Promedio",
        4: "Bajo el promedio",
        3: "Regular",
        2: "Mala",
        1: "Muy mala",
    },
}

# Columnas legibles que se agregan al DataFrame (columna original -> columna nueva)
COLUMNAS_LEGIBLES = {
    "Neighborhood": "Vecindario",
    "BldgType": "Tipo de vivienda",
    "HouseStyle": "Estilo de vivienda",
    "OverallQual": "Calidad general",
}

# Etiquetas en español para ejes y tooltips de las gráficas
ETIQUETAS = {
    "SalePrice": "Precio de venta (USD)",
    "PrecioPorPie2": "Precio por pie² (USD)",
    "GrLivArea": "Área habitable (pies²)",
    "OverallQual": "Calidad general (1–10)",
    "YearBuilt": "Año de construcción",
    "YrSold": "Año de venta",
    "GarageCars": "Capacidad del garaje (autos)",
    "Vecindario": "Vecindario",
    "Tipo de vivienda": "Tipo de vivienda",
    "Estilo de vivienda": "Estilo de vivienda",
    "Calidad general": "Calidad general",
}
