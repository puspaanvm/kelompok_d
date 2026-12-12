
import streamlit as st
import pandas as pd
from pathlib import Path

# ==========================================
# PENGATURAN FILE
# ==========================================

FILE_PATH = (
    Path(__file__).resolve().parent
    / "sumber-pertumbuhan-ekonomi-y-on-y-menurut-pengeluaran.csv"
)


# ==========================================
# TEMA WARNA PAGE 1
# ==========================================

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"], .stApp {
    font-family: 'Plus Jakarta Sans', sans-serif;
}

.stApp {
    background-color: #F5F4F2;
}

.block-container {
    max-width: 1250px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

/* HEADER */
.data-header {
    background: linear-gradient(110deg, #2B0A0D, #5C1216, #8C1A1C);
    padding: 38px 42px;
    border-radius: 20px;
    border-bottom: 5px solid #E0A526;
    margin-bottom: 28px;
}

.data-tag {
    color: #F6D083;
    font-size: 13px;
    font-weight: 800;
    letter-spacing: 1.2px;
}

.data-header h1 {
    color: #FFFFFF !important;
    font-size: 34px;
    font-weight: 800;
    margin: 13px 0;
}

.data-header p {
    color: #F6E6E6 !important;
    font-size: 15px;
    margin: 0;
    line-height: 1.7;
}

/* JUDUL BAGIAN */
.section-title {
    color: #2B0A0D !important;
    font-size: 23px;
    font-weight: 800;
    margin-top: 30px;
    margin-bottom: 14px;
}

/* KARTU STATISTIK */
div[data-testid="stMetric"] {
    background: #FFFFFF !important;
    border: 1px solid #E6DEDE;
    border-left: 5px solid #E0A526;
    border-radius: 15px;
    padding: 20px;
    box-shadow: 0 5px 16px rgba(43,10,13,0.07);
}

div[data-testid="stMetricLabel"],
div[data-testid="stMetricLabel"] p {
    color: #6A5757 !important;
    font-size: 14px !important;
    font-weight: 700 !important;
}

div[data-testid="stMetricValue"],
div[data-testid="stMetricValue"] div {
    color: #2B0A0D !important;
    font-weight: 800 !important;
}

/* KOTAK INFORMASI */
.info-panel {
    background: #FFFFFF;
    border: 1px solid #E6DEDE;
    border-left: 5px solid #E0A526;
    padding: 17px 20px;
    border-radius: 12px;
    margin-top: 18px;
    color: #4A3B3B !important;
    font-size: 14px;
}

/* PENCARIAN */
.stTextInput label {
    color: #2B0A0D !important;
    font-weight: 700 !important;
}

.stTextInput input {
    background: #FFFFFF !important;
    color: #2B0A0D !important;
    border: 1px solid #C9B7B7 !important;
    border-radius: 10px !important;
}

.stTextInput input::placeholder {
    color: #8A7777 !important;
}

/* TABEL */
div[data-testid="stDataFrame"] {
    border: 1px solid #E6DEDE;
    border-radius: 12px;
    overflow: hidden;
}

/* DOWNLOAD BUTTON */
.stDownloadButton button {
    background: #2B0A0D !important;
    color: #FFFFFF !important;
    border: 1px solid #E0A526 !important;
    border-radius: 10px !important;
    font-weight: 700 !important;
    padding: 10px 20px !important;
}

.stDownloadButton button:hover {
    background: #5C1216 !important;
    color: #FFFFFF !important;
    border-color: #E0A526 !important;
}

/* FOOTER */
.footer {
    border-top: 1px solid #DDD0D0;
    padding-top: 18px;
    margin-top: 40px;
    color: #6A5757 !important;
    text-align: center;
    font-size: 13px;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# MEMUAT DATA CSV
# ==========================================

@st.cache_data
def load_data():
    df = pd.read_csv(
        FILE_PATH,
        sep=";",
        encoding="utf-8-sig"
    )

    df.columns = df.columns.astype(str).str.strip()

    return df


# ==========================================
# MENJALANKAN HALAMAN
# ==========================================

def run():

    # Memeriksa file CSV
    if not FILE_PATH.exists():
        st.error("File CSV tidak ditemukan.")

        st.write("Pastikan file CSV berada satu folder dengan page2.py.")
        st.code(FILE_PATH.name)

        return

    # Membaca data
    try:
        df = load_data()

    except Exception as e:
        st.error(f"Terjadi kesalahan saat membaca data: {e}")
        return

    if df.empty:
        st.warning("Dataset masih kosong.")
        return

    # ======================================
    # HEADER HALAMAN
    # ======================================

    st.markdown("""
    <div class="data-header">
        <div class="data-tag">📊 DATA CENTER · KELOMPOK 007</div>

        <h1>Data Pertumbuhan Ekonomi Aceh</h1>

        <p>
            Halaman ini menyajikan kumpulan data pertumbuhan ekonomi
            Aceh berdasarkan kategori pengeluaran yang digunakan
            dalam penelitian.
        </p>
    </div>
    """, unsafe_allow_html=True)

    # ======================================
    # MENGENALI KOLOM DATA
    # ======================================

    year_col = next(
        (col for col in df.columns if col.lower() == "tahun"),
        None
    )

    category_col = next(
        (
            col for col in df.columns
            if col.lower() == "kategori_pengeluaran"
        ),
        None
    )

    # Ringkasan periode
    if year_col:
        years = pd.to_numeric(
            df[year_col], errors="coerce"
        ).dropna()

        if not years.empty:
            period = f"{int(years.min())} – {int(years.max())}"
        else:
            period = "-"
    else:
        period = "-"

    # Jumlah kategori
    if category_col:
        total_categories = df[category_col].nunique()
    else:
        total_categories = "-"

    # ======================================
    # RINGKASAN DATA
    # ======================================

    st.markdown(
        '<div class="section-title">📌 Ringkasan Data</div>',
        unsafe_allow_html=True
    )

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            label="Jumlah Observasi",
            value=f"{len(df):,}"
        )

    with col2:
        st.metric(
            label="Periode Pengamatan",
            value=period
        )

    with col3:
        st.metric(
            label="Jumlah Kategori",
            value=total_categories
        )

    st.markdown("""
    <div class="info-panel">
        💡 Dataset ini menampilkan data mentah yang dapat dicari
        dan diunduh untuk kebutuhan analisis penelitian.
    </div>
    """, unsafe_allow_html=True)

    # ======================================
    # PENCARIAN DATA
    # ======================================

    st.markdown(
        '<div class="section-title">🔎 Pencarian Data</div>',
        unsafe_allow_html=True
    )

    search_query = st.text_input(
        "Cari data berdasarkan tahun, triwulan, kategori, atau nilai",
        placeholder="Contoh: Aceh, 2011, Triwulan IV...",
        key="search_data"
    )

    # Memfilter berdasarkan pencarian
    if search_query:
        search_mask = df.astype(str).apply(
            lambda column: column.str.contains(
                search_query,
                case=False,
                regex=False,
                na=False
            )
        ).any(axis=1)

        display_df = df[search_mask].copy()

    else:
        display_df = df.copy()

    # ======================================
    # TABEL DATA
    # ======================================

    st.markdown(
        '<div class="section-title">📋 Tabel Data Mentah</div>',
        unsafe_allow_html=True
    )

    st.caption(
        f"Menampilkan {len(display_df):,} dari {len(df):,} baris data."
    )

    if display_df.empty:
        st.warning(
            "Data yang kamu cari tidak ditemukan. "
            "Coba gunakan kata kunci lainnya."
        )

    else:
        st.dataframe(
            display_df,
            use_container_width=True,
            hide_index=True,
            height=480
        )

    # ======================================
    # DOWNLOAD CSV
    # ======================================

    st.markdown("<br>", unsafe_allow_html=True)

    csv_data = display_df.to_csv(
        index=False,
        sep=";",
        encoding="utf-8-sig"
    )

    st.download_button(
        label="⬇️ Download Data CSV",
        data=csv_data,
        file_name="data_pertumbuhan_ekonomi_aceh.csv",
        mime="text/csv",
        use_container_width=False
    )

    st.caption(
        "File yang diunduh mengikuti hasil pencarian yang sedang ditampilkan."
    )

    # ======================================
    # FOOTER
    # ======================================

    st.markdown("""
    <div class="footer">
        Dashboard Pertumbuhan Ekonomi Aceh
        &nbsp; | &nbsp; Kelompok 007
    </div>
    """, unsafe_allow_html=True)


run()
