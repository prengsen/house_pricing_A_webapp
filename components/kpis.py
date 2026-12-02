"""Tarjetas de KPIs del Dashboard."""

import pandas as pd
import streamlit as st


def _usd(valor: float) -> str:
    return f"${valor:,.0f}"


def _delta_pct(valor: float, referencia: float) -> str | None:
    """Diferencia porcentual contra el total de datos (None si no hay filtro aplicado)."""
    if valor == referencia:
        return None
    return f"{(valor / referencia - 1):+.1%} vs. total"


def tarjetas_kpi(df: pd.DataFrame, df_total: pd.DataFrame) -> None:
    """Muestra los KPIs de los datos filtrados, comparados con el total."""
    mediana = df["SalePrice"].median()
    promedio = df["SalePrice"].mean()
    pie2 = df["PrecioPorPie2"].median()

    c1, c2, c3, c4, c5 = st.columns(5)
    c1.metric(
        "Casas vendidas",
        f"{len(df):,}",
        help="Número de ventas en los datos filtrados.",
        border=True,
    )
    c2.metric(
        "Precio mediano",
        _usd(mediana),
        _delta_pct(mediana, df_total["SalePrice"].median()),
        border=True,
    )
    c3.metric(
        "Precio promedio",
        _usd(promedio),
        _delta_pct(promedio, df_total["SalePrice"].mean()),
        border=True,
    )
    c4.metric(
        "Precio mediano por pie²",
        _usd(pie2),
        _delta_pct(pie2, df_total["PrecioPorPie2"].median()),
        help="Precio de venta entre el área habitable sobre el nivel del suelo (GrLivArea).",
        border=True,
    )
    anio_min, anio_max = int(df["YrSold"].min()), int(df["YrSold"].max())
    c5.metric(
        "Años de venta",
        f"{anio_min}–{anio_max}" if anio_min != anio_max else str(anio_min),
        border=True,
    )
