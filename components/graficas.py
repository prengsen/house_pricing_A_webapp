"""Gráficas (plotly) del Dashboard."""

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

from core.config import ETIQUETAS

LINEA_BARRAS = "#5E4A26"  # dorado oscuro: separa las barras en modo claro y oscuro
FORMATO_USD = "$,.0f"


def _estilo(fig: go.Figure, titulo: str) -> go.Figure:
    fig.update_layout(
        title=titulo,
        margin=dict(l=10, r=10, t=50, b=10),
        hoverlabel=dict(namelength=-1),
    )
    return fig


def histograma_precio(df: pd.DataFrame) -> go.Figure:
    """Distribución de SalePrice con boxplot marginal."""
    fig = px.histogram(
        df,
        x="SalePrice",
        nbins=50,
        marginal="box",
        labels=ETIQUETAS,
    )
    fig.update_traces(marker_line_color=LINEA_BARRAS, marker_line_width=1, selector=dict(type="histogram"))
    fig.update_layout(bargap=0)
    fig.update_xaxes(tickformat=FORMATO_USD)
    fig.update_yaxes(title_text="Número de casas", row=1, col=1)
    mediana = df["SalePrice"].median()
    fig.add_vline(
        x=mediana,
        line_dash="dash",
        line_color="gray",
        annotation_text=f"Mediana ${mediana:,.0f}",
        row=1,
        col=1,
    )
    return _estilo(fig, "Distribución del precio de venta")


def precio_por_vecindario(df: pd.DataFrame) -> go.Figure:
    """Ranking de vecindarios por precio mediano, con número de ventas."""
    resumen = (
        df.groupby("Vecindario")
        .agg(mediana=("SalePrice", "median"), ventas=("SalePrice", "size"))
        .sort_values("mediana")
        .reset_index()
    )
    fig = px.bar(
        resumen,
        x="mediana",
        y="Vecindario",
        orientation="h",
        text="ventas",
        custom_data=["ventas"],
        labels={"mediana": "Precio mediano (USD)", "Vecindario": "Vecindario"},
    )
    fig.update_traces(
        texttemplate="%{text} ventas",
        textposition="outside",
        hovertemplate="<b>%{y}</b><br>Precio mediano: %{x:$,.0f}<br>Ventas: %{customdata[0]}<extra></extra>",
    )
    fig.update_xaxes(tickformat=FORMATO_USD)
    fig.update_layout(height=max(350, 28 * len(resumen)))
    return _estilo(fig, "Precio mediano por vecindario")


def precio_por_calidad(df: pd.DataFrame) -> go.Figure:
    """Boxplot del precio por calidad general (OverallQual)."""
    datos = df.sort_values("OverallQual")
    fig = px.box(
        datos,
        x="OverallQual",
        y="SalePrice",
        hover_data=["Calidad general"],
        labels=ETIQUETAS,
    )
    fig.update_xaxes(type="category")
    fig.update_yaxes(tickformat=FORMATO_USD)
    return _estilo(fig, "Precio según calidad general")


def precio_vs_area(df: pd.DataFrame) -> go.Figure:
    """Dispersión del precio contra el área habitable, coloreada por calidad."""
    fig = px.scatter(
        df,
        x="GrLivArea",
        y="SalePrice",
        color="OverallQual",
        hover_data=["Vecindario", "Calidad general"],
        labels=ETIQUETAS,
        opacity=0.7,
    )
    fig.update_yaxes(tickformat=FORMATO_USD)
    fig.update_coloraxes(colorbar_title="Calidad")
    return _estilo(fig, "Precio vs. área habitable")


def precio_por_anio_construccion(df: pd.DataFrame) -> go.Figure:
    """Precio mediano por década de construcción."""
    resumen = (
        df.assign(Decada=(df["YearBuilt"] // 10) * 10)
        .groupby("Decada")
        .agg(mediana=("SalePrice", "median"), ventas=("SalePrice", "size"))
        .reset_index()
    )
    fig = px.line(
        resumen,
        x="Decada",
        y="mediana",
        markers=True,
        custom_data=["ventas"],
        labels={"Decada": "Década de construcción", "mediana": "Precio mediano (USD)"},
    )
    fig.update_traces(
        hovertemplate="Década %{x}s<br>Precio mediano: %{y:$,.0f}<br>Ventas: %{customdata[0]}<extra></extra>"
    )
    fig.update_yaxes(tickformat=FORMATO_USD)
    return _estilo(fig, "Precio mediano por década de construcción")


def precio_por_garaje(df: pd.DataFrame) -> go.Figure:
    """Boxplot del precio por capacidad del garaje."""
    fig = px.box(
        df.sort_values("GarageCars"),
        x="GarageCars",
        y="SalePrice",
        labels=ETIQUETAS,
    )
    fig.update_xaxes(type="category")
    fig.update_yaxes(tickformat=FORMATO_USD)
    return _estilo(fig, "Precio según capacidad del garaje")
