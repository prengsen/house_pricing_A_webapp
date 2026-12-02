"""Filtros del Dashboard (vecindario, precio, año de venta y tipo/estilo de vivienda)."""

import pandas as pd
import streamlit as st


def _multiselect(contenedor, etiqueta: str, opciones: list, clave: str) -> list:
    """Multiselect donde vacío significa 'todos'."""
    return contenedor.multiselect(etiqueta, opciones, placeholder="Todos", key=clave)


def filtros_dashboard(df: pd.DataFrame) -> pd.DataFrame:
    """Muestra los filtros arriba de la página y devuelve el DataFrame filtrado."""
    with st.expander("Filtros", expanded=True):
        col1, col2, col3 = st.columns(3)
        vecindarios = _multiselect(col1, "Vecindario", sorted(df["Vecindario"].unique()), "f_vecindario")
        tipos = _multiselect(col2, "Tipo de vivienda", sorted(df["Tipo de vivienda"].unique()), "f_tipo")
        estilos = _multiselect(col3, "Estilo de vivienda", sorted(df["Estilo de vivienda"].unique()), "f_estilo")

        col4, col5 = st.columns(2)
        precio_min, precio_max = int(df["SalePrice"].min()), int(df["SalePrice"].max())
        rango_precio = col4.slider(
            "Rango de precio (USD)",
            min_value=precio_min,
            max_value=precio_max,
            value=(precio_min, precio_max),
            step=5_000,
            format="$%d",
            key="f_precio",
        )
        anios = sorted(df["YrSold"].unique())
        anios_sel = col5.pills(
            "Año de venta", anios, selection_mode="multi", default=anios, key="f_anio"
        )

    mascara = df["SalePrice"].between(*rango_precio) & df["YrSold"].isin(anios_sel)
    if vecindarios:
        mascara &= df["Vecindario"].isin(vecindarios)
    if tipos:
        mascara &= df["Tipo de vivienda"].isin(tipos)
    if estilos:
        mascara &= df["Estilo de vivienda"].isin(estilos)
    return df[mascara]
