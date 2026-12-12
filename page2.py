
import streamlit as st
import plotly.express as px
import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
from pathlib import Path

st.set_page_config(
    layout="wide",
    page_title="Dashboard Data Ekonomi Indonesia"
)

FILE_PATH = Path(__file__).parent / "sumber-pertumbuhan-ekonomi-y-on-y-menurut-pengeluaran.csv"


@st.cache_data
def load_data():
    return pd.read_csv(FILE_PATH)


def run():
    st.title("Dashboard Pertumbuhan Ekonomi Provinsi Aceh")
    st.caption(
    "Analisis PDRB Migas dan Non-Migas Periode 1975–2013"
)

    try:
        df = load_data()

        st.success("Data berhasil dimuat!")

        st.subheader("Data Pertumbuhan Ekonomi Provinsi Aceh")
        st.dataframe(df, use_container_width=True)

    except Exception as e:
        st.error(f"Terjadi kesalahan saat membaca data: {e}")
run ()