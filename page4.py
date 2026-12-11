
#! /usr/bin/env python3
# vim:fenc=utf-8
#
# Copyleft ©️ 2026 Anung <anung@trisakti.ac.id>
# 2026-11-21 09:22
# Distributed under terms of the MIT license.

"""
Page 4: Profile
"""

import streamlit as st

st.title("👥 Profil Pembuat Website")
st.caption("Dashboard Riset Ekonomi Aceh")


# ==========================================
# 1. ABOUT US
# ==========================================

st.header("🌐 About Us")

st.write("""
Kami merupakan kelompok mahasiswa Program Studi Ekonomi
Pembangunan Universitas Trisakti yang memiliki ketertarikan
dalam memahami berbagai fenomena dan perkembangan ekonomi
daerah.

Melalui penerapan analisis big data, kami berupaya mengolah
data ekonomi menjadi informasi yang informatif, interaktif,
dan mudah dipahami oleh pengguna.
""")


# ==========================================
# 2. WHY ACEH?
# ==========================================

st.header("📍 Why Aceh?")

st.write("""
Provinsi Aceh dipilih sebagai objek penelitian karena memiliki
karakteristik geografis dan potensi sumber daya alam yang
beragam. Selain memiliki sektor pertanian, perikanan, perdagangan,
dan industri, Aceh juga memiliki potensi pada sektor minyak
dan gas bumi (migas).

Keberagaman aktivitas ekonomi tersebut menjadi hal menarik
untuk dikaji, khususnya dalam melihat perbedaan pertumbuhan
ekonomi dengan dan tanpa kontribusi sektor migas.

Melalui penelitian ini, kami ingin memahami bagaimana
perkembangan ekonomi Aceh di luar sektor migas.
""")


# ==========================================
# 3. DASHBOARD OBJECTIVES
# ==========================================

st.header("🎯 Dashboard Objectives")

st.write("""
Dashboard ini dibuat untuk menyajikan informasi mengenai
perkembangan ekonomi Provinsi Aceh melalui perbandingan
pertumbuhan ekonomi dengan migas dan tanpa migas selama
periode 2015–2024.

Adapun tujuan pengembangan dashboard ini adalah:
""")

col1, col2, col3 = st.columns(3)

with col1:
    st.info("""
    **Penyajian Data**

    Menampilkan data pertumbuhan ekonomi Aceh secara
    sistematis dan informatif.
    """)

with col2:
    st.info("""
    **Perbandingan Ekonomi**

    Membandingkan pertumbuhan ekonomi dengan migas
    dan tanpa migas.
    """)

with col3:
    st.info("""
    **Visualisasi Data**

    Mempermudah pemahaman melalui grafik dan
    visualisasi interaktif.
    """)


# ==========================================
# 4. RESEARCH TEAM
# ==========================================

st.header("👥 Research Team")

st.write("Tim penyusun Dashboard Riset Ekonomi Aceh:")

members = [
    {
        "name": "Alaudy Utari Avril Hawahni",
        "nim": "NIM: [Isi NIM]",
        "task": "[Isi pembagian tugas]"
    },
    {
        "name": "Muhammad Fabiano",
        "nim": "NIM: [Isi NIM]",
        "task": "[Isi pembagian tugas]"
    },
    {
        "name": "Nada",
        "nim": "NIM: [Isi NIM]",
        "task": "[Isi pembagian tugas]"
    },
    {
        "name": "Puspa Nevi Melinda",
        "nim": "NIM: 021002405005",
        "task": "[Isi pembagian tugas]"
    }
]

col1, col2 = st.columns(2)

for i, member in enumerate(members):

    target_col = col1 if i % 2 == 0 else col2

    with target_col:
        with st.container(border=True):
            st.subheader(member["name"])
            st.caption(member["nim"])
            st.write("**Contribution:**")
            st.write(member["task"])


# ==========================================
# 5. PROJECT INFORMATION
# ==========================================

st.header("📚 Project Information")

col1, col2 = st.columns(2)

with col1:
    with st.container(border=True):
        st.markdown("**Project Title**")
        st.write("""
        Dashboard Riset Ekonomi Aceh:
        Pertumbuhan Ekonomi dengan dan Tanpa Migas
        Periode 2015–2024
        """)

    with st.container(border=True):
        st.markdown("**Course**")
        st.write("Praktikum Analisis Big Data")

with col2:
    with st.container(border=True):
        st.markdown("**Study Program**")
        st.write("Ekonomi Pembangunan")

    with st.container(border=True):
        st.markdown("**Institution**")
        st.write("""
        Fakultas Ekonomi dan Bisnis
        Universitas Trisakti
        """)


# ==========================================
# 6. CONTACT & REFERENCES
# ==========================================

st.header("📖 Contact & References")

with st.expander("📩 Contact Information"):
    st.write("Email kelompok: [Tambahkan email]")
    st.write("Contact person: [Tambahkan kontak]")

with st.expander("📚 Research References"):
    st.write("1. Badan Pusat Statistik Provinsi Aceh.")
    st.write("2. [Tambahkan judul publikasi BPS]")
    st.write("3. [Tambahkan referensi lainnya]")


# ==========================================
# FOOTER
# ==========================================

st.divider()

st.caption("""
Dashboard Riset Ekonomi Aceh | Praktikum Analisis Big Data
Program Studi Ekonomi Pembangunan
Fakultas Ekonomi dan Bisnis - Universitas Trisakti
""")
