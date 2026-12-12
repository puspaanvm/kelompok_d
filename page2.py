
import streamlit as st
import pandas as pd
from pathlib import Path

# ==========================================
# LOKASI DATASET
# ==========================================

BASE_DIR = Path(__file__).resolve().parent

FILE_PATH = (
    BASE_DIR /
    "sumber-pertumbuhan-ekonomi-y-on-y-menurut-pengeluaran.csv"
)

# Foto asli Masjid Raya Baiturrahman
IMAGE_URL = (
    "https://upload.wikimedia.org/wikipedia/commons/e/ed/"
    "Masjid_Baiturrahman_Banda_Aceh.jpg"
)


# ==========================================
# DESAIN DAN WARNA
# ==========================================

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap');

.stApp {
    background-color: #F7F5F3;
}

html, body, [class*="css"] {
    font-family: 'Plus Jakarta Sans', sans-serif !important;
}

.block-container {
    max-width: 1250px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

/* HEADER DENGAN FOTO MASJID */

.data-hero {
    background-color: #541319;
    background-image:
        linear-gradient(
            90deg,
            rgba(48, 8, 13, 0.96) 0%,
            rgba(84, 19, 25, 0.86) 48%,
            rgba(50, 10, 15, 0.18) 100%
        ),
        url("https://upload.wikimedia.org/wikipedia/commons/e/ed/Masjid_Baiturrahman_Banda_Aceh.jpg");

    background-size: cover;
    background-position: center 48%;
    background-repeat: no-repeat;

    border-radius: 22px;
    border-bottom: 6px solid #DCA83D;
    padding: 65px 45px;
    min-height: 310px;
    display: flex;
    flex-direction: column;
    justify-content: center;
    box-shadow: 0 12px 28px rgba(50,10,15,0.13);
    margin-bottom: 35px;
}

.hero-badge {
    display: inline-block;
    width: fit-content;
    color: #F7D58F !important;
    background: rgba(220,168,61,0.15);
    border: 1px solid #DCA83D;
    border-radius: 30px;
    padding: 9px 17px;
    font-size: 12px;
    font-weight: 800;
    letter-spacing: 1px;
    margin-bottom: 20px;
}

.data-hero h1 {
    color: #F7D58F !important;
    font-size: 36px !important;
    line-height: 1.3 !important;
    font-weight: 800 !important;
    max-width: 650px;
    margin: 0 0 15px 0 !important;
}

.data-hero p {
    color: #FFFFFF !important;
    font-size: 14px !important;
    line-height: 1.9 !important;
    max-width: 620px;
    margin: 0 !important;
}

/* JUDUL BAGIAN */

.section-heading {
    color: #4A1118 !important;
    font-size: 22px;
    font-weight: 800;
    margin-top: 32px;
    margin-bottom: 17px;
}

/* KARTU RINGKASAN */

.summary-card {
    background: #F5E8D2 !important;
    border: 1px solid #E6C98E;
    border-left: 6px solid #DCA83D;
    border-radius: 16px;
    padding: 23px 20px;
    min-height: 120px;
    box-shadow: 0 6px 18px rgba(55,15,20,0.08);
}

.summary-label {
    color: #684A36 !important;
    font-size: 13px;
    font-weight: 700;
    margin-bottom: 13px;
}

.summary-value {
    color: #541319 !important;
    font-size: 27px;
    font-weight: 800;
    line-height: 1.3;
}

/* PANEL INFORMASI */

.info-panel {
    background: #FFF9EC;
    border: 1px solid #F0DDAF;
    border-left: 5px solid #DCA83D;
    border-radius: 12px;
    padding: 17px 20px;
    color: #493A2D !important;
    font-size: 13px;
    line-height: 1.8;
    margin-top: 20px;
}

.info-panel strong {
    color: #541319 !important;
}

/* KOLOM PENCARIAN */

.stTextInput label {
    color: #541319 !important;
    font-weight: 700 !important;
    font-size: 14px !important;
}

.stTextInput input {
    background: #FFFFFF !important;
    color: #321014 !important;
    -webkit-text-fill-color: #321014 !important;
    border: 1px solid #D8C7C4 !important;
    border-radius: 12px !important;
    min-height: 48px;
}

.stTextInput input::placeholder {
    color: #8B7775 !important;
    -webkit-text-fill-color: #8B7775 !important;
}

/* INFORMASI HASIL PENCARIAN */

.result-panel {
    background: #FFFFFF;
    border: 1px solid #E8DEDA;
    border-left: 5px solid #DCA83D;
    border-radius: 11px;
    padding: 15px 18px;
    color: #541319 !important;
    font-size: 13px;
    font-weight: 700;
    margin: 12px 0 16px 0;
}

/* TABEL */

div[data-testid="stDataFrame"] {
    border: 1px solid #E2D5D2;
    border-radius: 13px;
    overflow: hidden;
    background: #FFFFFF;
}

/* TOMBOL DOWNLOAD */

.stDownloadButton button {
    background: #541319 !important;
    color: #FFFFFF !important;
    border: 1px solid #DCA83D !important;
    border-radius: 12px !important;
    padding: 12px 21px !important;
    font-weight: 700 !important;
}

.stDownloadButton button:hover {
    background: #7A2028 !important;
    color: #FFFFFF !important;
    border-color: #E9BD62 !important;
}

/* CAPTION */

[data-testid="stCaptionContainer"],
[data-testid="stCaptionContainer"] p {
    color: #70595A !important;
    opacity: 1 !important;
    font-size: 12px !important;
}

/* FOOTER */

.footer {
    border-top: 1px solid #E1D6D2;
    margin-top: 45px;
    padding-top: 20px;
    text-align: center;
    color: #755D5D !important;
    font-size: 12px;
}

/* TAMPILAN HP */

@media (max-width: 700px) {
    .data-hero {
        padding: 35px 22px;
        min-height: 280px;
        background-position: center;
    }

    .data-hero h1 {
        font-size: 27px !important;
    }

    .summary-value {
        font-size: 22px;
    }
}
</style>
""", unsafe_allow_html=True)


# ==========================================
# MEMBACA DATA CSV
# ==========================================

@st.cache_data
def load_data():

    # Mencoba mendeteksi pemisah CSV secara otomatis
    try:
        data = pd.read_csv(
            FILE_PATH,
            sep=None,
            engine="python",
            encoding="utf-8-sig"
        )

        # Jika hanya terbaca satu kolom, coba pemisah titik koma
        if len(data.columns) == 1:
            data = pd.read_csv(
                FILE_PATH,
                sep=";",
                encoding="utf-8-sig"
            )

    except Exception:
        data = pd.read_csv(
            FILE_PATH,
            sep=";",
            encoding="utf-8-sig"
        )

    data.columns = data.columns.astype(str).str.strip()

    return data


# ==========================================
# FUNGSI UTAMA PAGE 2
# ==========================================

def run():

    # Periksa keberadaan file
    if not FILE_PATH.exists():
        st.error("File CSV tidak ditemukan.")

        st.write(
            "Pastikan file CSV berada satu folder "
            "dengan page2.py."
        )

        st.code(FILE_PATH.name)
        return

    # Membaca data
    try:
        df = load_data()

    except Exception as e:
        st.error(f"Gagal membaca dataset: {e}")
        return

    if df.empty:
        st.warning("Dataset belum memiliki data.")
        return

    # ======================================
    # IDENTIFIKASI KOLOM
    # ======================================

    year_col = next(
        (
            col for col in df.columns
            if col.lower() == "tahun"
        ),
        None
    )

    category_col = next(
        (
            col for col in df.columns
            if col.lower() == "kategori_pengeluaran"
        ),
        None
    )

    # Menghitung periode
    if year_col:

        years = pd.to_numeric(
            df[year_col],
            errors="coerce"
        ).dropna()

        if not years.empty:
            period = (
                f"{int(years.min())}–{int(years.max())}"
            )
        else:
            period = "-"

    else:
        period = "-"

    # Menghitung kategori
    if category_col:
        category_count = df[category_col].nunique()
    else:
        category_count = "-"

    # ======================================
    # HEADER FOTO MASJID
    # ======================================

    st.markdown("""
    <div class="data-hero">

        <div class="hero-badge">
            📊 DATABASE RISET EKONOMI ACEH
        </div>

        <h1>
            Data Pertumbuhan Ekonomi Aceh
        </h1>

        <p>
            Pusat informasi data dan penelitian pertumbuhan
            ekonomi Aceh. Telusuri data berdasarkan kategori
            pengeluaran untuk mendukung kebutuhan analisis
            dan penelitian.
        </p>

    </div>
    """, unsafe_allow_html=True)

    # ======================================
    # RINGKASAN DATASET
    # ======================================

    st.markdown(
        '<div class="section-heading">'
        '📌 Ringkasan Dataset'
        '</div>',
        unsafe_allow_html=True
    )

    col1, col2, col3 = st.columns(3)

    with col1:

        st.markdown(f"""
        <div class="summary-card">
            <div class="summary-label">
                Jumlah Observasi
            </div>

            <div class="summary-value">
                {len(df):,}
            </div>
        </div>
        """, unsafe_allow_html=True)

    with col2:

        st.markdown(f"""
        <div class="summary-card">
            <div class="summary-label">
                Periode Pengamatan
            </div>

            <div class="summary-value">
                {period}
            </div>
        </div>
        """, unsafe_allow_html=True)

    with col3:

        st.markdown(f"""
        <div class="summary-card">
            <div class="summary-label">
                Jumlah Kategori
            </div>

            <div class="summary-value">
                {category_count}
            </div>
        </div>
        """, unsafe_allow_html=True)

    # ======================================
    # INFORMASI DATASET
    # ======================================

    st.markdown("""
    <div class="info-panel">

        <strong>💡 Informasi Dataset</strong><br>

        Dataset ini berisi data pertumbuhan ekonomi
        Provinsi Aceh berdasarkan kategori pengeluaran.
        Kamu dapat mencari data tertentu dan mengunduh
        seluruh dataset dalam format CSV.

    </div>
    """, unsafe_allow_html=True)

    # ======================================
    # PENCARIAN DATA
    # ======================================

    st.markdown(
        '<div class="section-heading">'
        '🔎 Telusuri Data'
        '</div>',
        unsafe_allow_html=True
    )

    search_query = st.text_input(
        "Masukkan kata kunci pencarian",
        placeholder=(
            "Contoh: 2011, Triwulan IV, "
            "Pengeluaran Konsumsi..."
        ),
        key="search_data"
    )

    # Filter data berdasarkan kata kunci
    if search_query.strip():

        keyword = search_query.strip()

        mask = df.astype(str).apply(
            lambda col: col.str.contains(
                keyword,
                case=False,
                regex=False,
                na=False
            )
        ).any(axis=1)

        display_df = df.loc[mask].copy()

    else:

        display_df = df.copy()

    # ======================================
    # TABEL DATA MENTAH
    # ======================================

    st.markdown(
        '<div class="section-heading">'
        '📋 Database Pertumbuhan Ekonomi'
        '</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        f"""
        <div class="result-panel">
            Menampilkan {len(display_df):,}
            dari {len(df):,} baris data.
        </div>
        """,
        unsafe_allow_html=True
    )

    if display_df.empty:

        st.warning(
            "Data tidak ditemukan. "
            "Coba gunakan kata kunci yang berbeda."
        )

    else:

        st.dataframe(
            display_df,
            use_container_width=True,
            hide_index=True,
            height=480
        )

    # ======================================
    # DOWNLOAD DATA CSV
    # ======================================

    st.markdown(
        '<div class="section-heading">'
        '📥 Unduh Dataset'
        '</div>',
        unsafe_allow_html=True
    )

    csv_data = df.to_csv(
        index=False,
        sep=";",
        encoding="utf-8-sig"
    )

    st.download_button(
        label="⬇ Unduh Seluruh Data CSV",
        data=csv_data,
        file_name="data_pertumbuhan_ekonomi_aceh.csv",
        mime="text/csv"
    )

    st.caption(
        "File unduhan berisi seluruh dataset, "
        "bukan hanya hasil pencarian."
    )

    # ======================================
    # SUMBER FOTO DAN FOOTER
    # ======================================

    st.markdown("""
    <div class="footer">
        DATABASE PERTUMBUHAN EKONOMI ACEH<br><br>
        Foto: ROFIQOHHASAN |
        Wikimedia Commons |
        CC BY-SA 4.0
    </div>
    """, unsafe_allow_html=True)


# ==========================================
# JALANKAN PAGE 2
# ==========================================

run()
