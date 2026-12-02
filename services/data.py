"""Carga (con caché) de los datos de entrenamiento desde data/."""

import re

import pandas as pd
import streamlit as st

from core import config


@st.cache_data
def cargar_descripciones() -> dict[str, dict[str, str]]:
    """Lee data_description.txt y devuelve {columna: {código: descripción}}."""
    descripciones: dict[str, dict[str, str]] = {}
    columna = None
    for linea in config.RUTA_DESCRIPCION.read_text(encoding="utf-8").splitlines():
        encabezado = re.match(r"^(\w+):", linea)
        if encabezado:
            columna = encabezado.group(1)
            descripciones[columna] = {}
        elif columna and linea.strip():
            partes = linea.strip().split("\t")
            if len(partes) >= 2:
                descripciones[columna][partes[0].strip()] = partes[1].strip()
    return descripciones


def _nombre_legible(columna: str, codigo) -> str:
    """Traduce un código a su nombre legible (traducción al español o data_description.txt)."""
    codigo_desc = config.ALIAS_CODIGOS.get(columna, {}).get(codigo, codigo)
    if codigo_desc in config.TRADUCCIONES.get(columna, {}):
        return config.TRADUCCIONES[columna][codigo_desc]
    return cargar_descripciones().get(columna, {}).get(str(codigo_desc), str(codigo))


@st.cache_data
def cargar_datos() -> pd.DataFrame:
    """Carga train.csv y agrega columnas legibles y el precio por pie² habitable."""
    df = pd.read_csv(config.RUTA_DATOS)
    for original, nueva in config.COLUMNAS_LEGIBLES.items():
        df[nueva] = df[original].map(lambda c, col=original: _nombre_legible(col, c))
    df["PrecioPorPie2"] = df["SalePrice"] / df["GrLivArea"]
    return df
