#! /usr/bin/env python3
# vim:fenc=utf-8
#
# Copyleft © 2026 Anung <anung@trisakti.ac.id>
# 2026-11-19 13:35
# Distributed under terms of the MIT license.

"""

"""
import streamlit as st
import plotly.express as px
import numpy as np
import matplotlib.pyplot as plt
import pandas as pd

st.set_page_config(
    layout="wide",
    page_title="Dashboard Data Ekonomi Indonesia"
)

FILE_PATH = "bigdata_kelompok.csv"

@st.cache_data
def load_data():
    return pd.read_csv(FILE_PATH)

df = load_data()

st.write(df)

import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path


def run():

    st.title("Pertumbuhan Ekonomi Aceh")
    st.subheader("Analisis Data Pertumbuhan Ekonomi Berdasarkan Pengeluaran")

    st.write(
        "Halaman ini menampilkan perkembangan pertumbuhan ekonomi "
        "Provinsi Aceh berdasarkan kategori pengeluaran."
    )

    # Membaca file CSV
    FILE_PATH = (
        Path(__file__).resolve().parent
        / "Pertumbuhan Ekonomi Aceh Migas vs Non-Migas.csv"
    )

    try:
        df = pd.read_csv(FILE_PATH, sep=";")

        # Mengubah tipe data
        df["tahun"] = pd.to_numeric(df["tahun"], errors="coerce")
        df["jumlah_pengeluaran"] = pd.to_numeric(
            df["jumlah_pengeluaran"], errors="coerce"
        )

        df = df.dropna(subset=["tahun", "jumlah_pengeluaran"])

        st.success("Dataset berhasil dimuat!")

        # Ringkasan data
        st.subheader("Ringkasan Dataset")

        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric("Jumlah Data", len(df))

        with col2:
            st.metric("Tahun Awal", int(df["tahun"].min()))

        with col3:
            st.metric("Tahun Akhir", int(df["tahun"].max()))

        # Tabel data
        st.subheader("Data Pertumbuhan Ekonomi Aceh")

        st.dataframe(df, use_container_width=True)

        # Filter tahun
        st.subheader("Filter Tahun")

        tahun_list = sorted(df["tahun"].unique())

        tahun_pilihan = st.selectbox(
            "Pilih Tahun",
            tahun_list
        )

        data_filter = df[df["tahun"] == tahun_pilihan]

        st.dataframe(data_filter, use_container_width=True)

        # Grafik pertumbuhan berdasarkan kategori
        st.subheader("Grafik Pertumbuhan Berdasarkan Kategori Pengeluaran")

        df["periode"] = (
            df["tahun"].astype(int).astype(str)
            + " - "
            + df["triwulan"]
        )

        df["urutan"] = (
            df["tahun"] * 10
            + df["triwulan"].str.extract(r"(\d+)")[0].astype(int)
        )

        df = df.sort_values("urutan")

        fig = px.line(
            df,
            x="periode",
            y="jumlah_pengeluaran",
            color="kategori_pengeluaran",
            markers=True,
            title="Pertumbuhan Ekonomi Aceh Berdasarkan Kategori Pengeluaran",
            labels={
                "periode": "Periode",
                "jumlah_pengeluaran": "Pertumbuhan (%)",
                "kategori_pengeluaran": "Kategori Pengeluaran"
            }
        )

        st.plotly_chart(fig, use_container_width=True)

    except FileNotFoundError:
        st.error("File CSV tidak ditemukan. Periksa lokasi file!")

    except Exception as e:
        st.error(f"Terjadi kesalahan: {e}")
        



