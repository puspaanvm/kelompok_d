
import streamlit as st
import pandas as pd
from pathlib import Path

# ==========================================
# LOKASI FILE CSV
# ==========================================

FILE_PATH = (
    Path(__file__).resolve().parent
    / "sumber-pertumbuhan-ekonomi-y-on-y-menurut-pengeluaran.csv"
)


# ==========================================
# DESAIN DAN WARNA
# ==========================================

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap');

.stApp {
    background: #F7F5F3;
}

html, body, [class*="css"], p, label, input, button {
    font-family: 'Plus Jakarta Sans', 'Segoe UI', sans-serif !important;
}

.block-container {
    max-width: 1250px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

/* HEADER */
.hero {
    background: linear-gradient(115deg, #29090D, #591319, #851C24);
    padding: 40px;
    border-radius: 20px;
    border: 1px solid #8C3338;
    border-bottom: 5px solid #DCA83D;
    margin-bottom: 30px;
    box-shadow: 0 12px 28px rgba(43,10,13,0.13);
}

.hero-label {
    color: #F3CA79 !important;
    font-size: 12px;
    font-weight: 800;
    letter-spacing: 2px;
    margin-bottom: 14px;
}

.hero h1 {
    color: #FFFFFF !important;
    font-size: 34px !important;
    line-height: 1.3;
    font-weight: 800 !important;
    margin: 0 0 12px 0;
}

.hero p {
    color: #F5E7E4 !important;
    font-size: 14px;
    line-height: 1.8;
    margin: 0;
}

/* JUDUL BAGIAN */
.section-title {
    color: #321014 !important;
    font-size: 22px;
    font-weight: 800;
    margin-top: 30px;
    margin-bottom: 14px;
}

/* KARTU RINGKASAN */
div[data-testid="stMetric"] {
    background: #FFFFFF !important;
    border: 1px solid #E9DFDC !important;
    border-top: 4px solid #DCA83D !important;
    border-radius: 15px !important;
    padding: 20px 18px !important;
    box-shadow: 0 5px 16px rgba(43,10,13,0.06);
}

div[data-testid="stMetricLabel"],
div[data-testid="stMetricLabel"] p {
    color: #70595A !important;
    font-size: 13px !important;
    font-weight: 700 !important;
}

div[data-testid="stMetricValue"],
div[data-testid="stMetricValue"] div {
    color: #54151B !important;
    font-size: 27px !important;
    font-weight: 800 !important;
}

/* INFORMASI */
.info-panel {
    background: #FFF9EC;
    border: 1px solid #F0DDAF;
    border-left: 5px solid #DCA83D;
    padding: 16px 19px;
    border-radius: 11px;
    color: #493A2D !important;
    font-size: 13px;
    line-height: 1.8;
    margin-top: 18px;
}

/* PENCARIAN */
.stTextInput label {
    color: #321014 !important;
    font-weight: 700 !important;
    font-size: 14px !important;
}

.stTextInput input {
    background: #FFFFFF !important;
    color: #321014 !important;
    border: 1px solid #D8C7C4 !important;
    border-radius: 11px !important;
    min-height: 45px;
}

.stTextInput input::placeholder {
    color: #8B7775 !important;
}

/* KETERANGAN JUMLAH DATA */
.result-panel {
    background: #FFFFFF;
    border: 1px solid #E9DFDC;
    border-left: 4px solid #DCA83D;
    border-radius: 11px;
    padding: 14px 17px;
    color: #54151B !important;
    font-size: 13px;
    font-weight: 700;
    margin: 12px 0 15px 0;
}

/* TABEL */
div[data-testid="stDataFrame"] {
    border: 1px solid #E2D5D2;
    border-radius: 13px;
    overflow: hidden;
    background: #FFFFFF;
}

/* DOWNLOAD */
.stDownloadButton button {
    background: #54151B !important;
    color: #FFFFFF !important;
    border: 1px solid #DCA83D !important;
    border-radius: 11px !important;
    padding: 11px 20px !important;
    font-weight: 700 !important;
}

.stDownloadButton button:hover {
    background: #7A2028 !important;
    color: #FFFFFF !important;
    border-color: #E9BD62 !important;
}

/* FOOTER */
.footer {
    border-top: 1px solid #E1D6D2;
    margin-top: 42px;
    padding-top: 18px;
    text-align: center;
    color: #70595A !important;
    font-size: 12px;
}
</style>
""", unsafe_allow_html=True)


# ==========================================
# MEMBACA DATA CSV
# ==========================================

@st.cache_data
def load_data():
    data = pd.read_csv(
        FILE_PATH,
        sep=";",
        encoding="utf-8-sig"
    )

    data.columns = data.columns.astype(str).str.strip()

    return data


# ==========================================
# FUNGSI UTAMA
# ==========================================

def run():

    # Memeriksa file CSV
    if not FILE_PATH.exists():
        st.error("File CSV tidak ditemukan.")
        st.write("Pastikan file CSV berada satu folder dengan page2.py.")
        st.code(FILE_PATH.name)
        return

    # Membaca dataset
    try:
        df = load_data()

    except Exception as e:
        st.error(f"Data gagal dibaca: {e}")
        return

    if df.empty:
        st.warning("Dataset belum memiliki data.")
        return

    # ======================================
    # HEADER
    # ======================================

    st.markdown("""
    <div class="hero">
        <div class="hero-label">DATA CENTER</div>
        <h1>Data Pertumbuhan Ekonomi Aceh</h1>
        <p>
            Pusat informasi data penelitian untuk melihat,
            mencari, dan mengunduh kumpulan data ekonomi Aceh.
        </p>
    </div>
    """, unsafe_allow_html=True)

    # ======================================
    # IDENTIFIKASI KOLOM
    # ======================================

    year_col = next(
        (c for c in df.columns if c.lower() == "tahun"),
        None
    )

    category_col = next(
        (
            c for c in df.columns
            if c.lower() == "kategori_pengeluaran"
        ),
        None
    )

    # Periode data
    if year_col:
        years = pd.to_numeric(
            df[year_col], errors="coerce"
        ).dropna()

        if not years.empty:
            period = (
                f"{int(years.min())} – {int(years.max())}"
            )
        else:
            period = "-"
    else:
        period = "-"

    # Jumlah kategori
    if category_col:
        categories = df[category_col].nunique()
    else:
        categories = "-"

    # ======================================
    # RINGKASAN DATA
    # ======================================

    st.markdown(
        '<div class="section-title">Ringkasan Dataset</div>',
        unsafe_allow_html=True
    )

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "Jumlah Observasi",
            f"{len(df):,}"
        )

    with col2:
        st.metric(
            "Periode Pengamatan",
            period
        )

    with col3:
        st.metric(
            "Kategori Data",
            categories
        )

    st.markdown("""
    <div class="info-panel">
        <b>Informasi Dataset</b><br>
        Dataset dapat ditelusuri melalui kolom pencarian.
        Kamu juga dapat mengunduh seluruh data dalam format CSV
        untuk kebutuhan analisis penelitian.
    </div>
    """, unsafe_allow_html=True)

    # ======================================
    # PENCARIAN DATA
    # ======================================

    st.markdown(
        '<div class="section-title">Telusuri Data</div>',
        unsafe_allow_html=True
    )

    search_query = st.text_input(
        "Masukkan kata kunci pencarian",
        placeholder="Contoh: 2011, Aceh, Triwulan IV, atau kategori...",
        key="search_data"
    )

    # Filter pencarian berdasarkan semua kolom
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
        '<div class="section-title">Database Pertumbuhan Ekonomi</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        f"""
        <div class="result-panel">
            Menampilkan {len(display_df):,} dari {len(df):,} baris data
        </div>
        """,
        unsafe_allow_html=True
    )

    if display_df.empty:

        if year_col and search_query.strip().isdigit():

            available_years = pd.to_numeric(
                df[year_col], errors="coerce"
            ).dropna()

            if not available_years.empty:
                year_info = (
                    f"{int(available_years.min())} sampai "
                    f"{int(available_years.max())}"
                )
            else:
                year_info = "periode yang tersedia"

            st.warning(
                f"Tahun {search_query} tidak tersedia. "
                f"Dataset ini mencakup tahun {year_info}."
            )

        else:
            st.warning(
                "Data tidak ditemukan. Coba kata kunci lainnya."
            )

    else:
        st.dataframe(
            display_df,
            use_container_width=True,
            hide_index=True,
            height=480
        )

    # ======================================
    # DOWNLOAD DATA
    # ======================================

    st.markdown(
        '<div class="section-title">Unduh Dataset</div>',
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
        "File yang diunduh berisi seluruh dataset."
    )

    # ======================================
    # FOOTER
    # ======================================

    st.markdown("""
    <div class="footer">
        Data Pertumbuhan Ekonomi Aceh
    </div>
    """, unsafe_allow_html=True)


run()
