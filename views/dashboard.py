"""Pestaña Dashboard: analítica y visualización de los datos de entrenamiento para el equipo de negocio."""

import streamlit as st

from components import graficas
from components.filtros import filtros_dashboard
from components.kpis import tarjetas_kpi
from services.data import cargar_datos


def _grafica(fig) -> None:
    st.plotly_chart(fig, width="stretch")


def render() -> None:
    st.title("Dashboard")
    st.caption("Ventas de casas en Ames, Iowa (2006–2010) usadas para entrenar el modelo de precio.")

    df_total = cargar_datos()
    df = filtros_dashboard(df_total)

    if df.empty:
        st.warning("No hay casas que cumplan con los filtros seleccionados.")
        return

    st.subheader("Indicadores generales")
    tarjetas_kpi(df, df_total)

    st.subheader("Distribución de precios")
    _grafica(graficas.histograma_precio(df))

    st.subheader("Precio por vecindario")
    _grafica(graficas.precio_por_vecindario(df))

    st.subheader("Drivers del precio")
    col1, col2 = st.columns(2)
    with col1:
        _grafica(graficas.precio_por_calidad(df))
        _grafica(graficas.precio_por_anio_construccion(df))
    with col2:
        _grafica(graficas.precio_vs_area(df))
        _grafica(graficas.precio_por_garaje(df))
