
import streamlit as st

# ==========================================
# PENGATURAN APLIKASI
# ==========================================

st.set_page_config(
    page_title="Dashboard Ekonomi Aceh",
    page_icon="📊",
    layout="wide"
)

# ==========================================
# NAVIGASI HALAMAN
# ==========================================

pages = [
    st.Page(
        "page1.py",
        title="Home",
        icon="📋"
    ),

    st.Page(
        "page2.py",
        title="Data",
        icon="🛢️"
    ),

    st.Page(
        "page3.py",
        title="Visualisasi",
        icon="📊"
    ),

    st.Page(
        "page4.py",
        title="Profil",
        icon="👤"
    )
]

# ==========================================
# MENAMPILKAN NAVIGASI
# ==========================================

<<<<<<< HEAD

=======
pg = st.navigation(
    pages,
    position="sidebar",
    expanded=True
)

pg.run()
>>>>>>> 29484c1d105d52cc0c2535ec2b06f991497f5ab0
