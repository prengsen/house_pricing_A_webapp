"""Punto de entrada de la webapp: configuración de la página y menú lateral (dashboard, predicciones, usuario)."""

import streamlit as st

from core import config
from views import dashboard, predicciones, usuario

st.set_page_config(page_title=config.TITULO_APP, page_icon=config.ICONO_APP, layout="wide")

VISTAS = {
    "Dashboard": dashboard.render,
    "Predicciones": predicciones.render,
    "Usuario": usuario.render,
}

st.sidebar.title(f"{config.ICONO_APP} {config.TITULO_APP}")
pestana = st.sidebar.radio("Menú", config.PESTANAS, label_visibility="collapsed")
VISTAS[pestana]()
