
import streamlit as st
import pandas as pd
from pathlib import Path

# ==========================================
# PENGATURAN DATA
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
.dashboard-header {
    background: linear-gradient(110deg, #2B0A0D, #5C1216, #8C1A1C);
    padding: 38px 42px;
    border-radius: 20px;
    color: white;
    margin-bottom: 25px;
    border-bottom: 5px solid #E0A526;
}

.dashboard-header .tag {
    color: #F6D083;
    font-size: 13px;
    font-weight: 700;
    letter-spacing: 1px;
}

.dashboard-header h1 {
    color: white;
    font-size: 32px;
    font-weight: 800;
    margin: 12px 0;
}

.dashboard-header p {
    color: #F6E6E6;
    font-size: 15px;
    margin-bottom: 0;
}

/* JUDUL BAGIAN */
.section-heading {
    color: #2B0A0D;
    font-size: 23px;
    font-weight: 800;
    margin-top: 30px;
    margin-bottom: 13px;
}

/* KARTU STATISTIK */
div[data-testid="stMetric"] {
    background: white;
    border: 1px solid #E6DEDE;
    border-left: 5px solid #E0A526;
    border-radius: 14px;
    padding: 18px;
    box-shadow: 0 5px 15px rgba(43,10,13,0.07);
}

div[data-testid="stMetricLabel"] {
    color: #6A5757;
    font-weight: 600;
}

div[data-testid="stMetricValue"] {
    color: #2B0A0D;
    font-weight: 800;
}

/* PANEL */
.panel {
    background: white;
    padding: 22px;
    border-radius: 16px;
    border: 1px solid #E6DEDE;
    box-shadow: 0 4px 15px rgba(43,10,13,0.05);
    margin-bottom: 15px;
}

.info-box {
    background: #F9F0E1;
    border-left: 5px solid #E0A526;
    padding: 15px 18px;
    border-radius: 9px;
    color: #4A3B3B;
    font-size: 14px;
    margin: 15px 0;
}

/* FILTER */
.stSelectbox label, .stMultiSelect label,
.stSlider label {
    color: #2B0A0D;
    font-weight: 700;
}

/* TABEL */
div[data-testid="stDataFrame"] {
    border: 1px solid #E6DEDE;
    border-radius: 12px;
    overflow: hidden;
}

/* FOOTER */
.footer {
    border-top: 1px solid #DDD0D0;
    padding-top: 18px;
    margin-top: 35px;
    color: #6A5757;
    text-align: center;
    font-size: 13px;
}
</style>
""", unsafe_allow_html=True)


# ==========================================
# MEMUAT DATA
# ==========================================

@st.cache_data
def load_data(path):
    try:
        data = pd.read_csv(path, sep=";", encoding="utf-8-sig")
    except UnicodeDecodeError:
        data = pd.read_csv(path, sep=None, engine="python", encoding="latin-1")

    data.columns = data.columns.astype(str).str.strip()
    return data


def run():

    # Cek file
    if not FILE_PATH.exists():
        st.error("File CSV tidak ditemukan.")

        st.write("Pastikan file CSV berada satu folder dengan page2.py.")
        st.write("Nama file yang sedang dicari:")
        st.code(FILE_PATH.name)

        return

    try:
        df = load_data(FILE_PATH)

    except Exception as e:
        st.error(f"Data gagal dibaca: {e}")
        return

    if df.empty:
        st.warning("File CSV tidak memiliki data.")
        return

    # ======================================
    # HEADER
    # ======================================

    st.markdown("""
    <div class="dashboard-header">
        <div class="tag">📊 DASHBOARD DATA EKONOMI</div>
        <h1>Data Pertumbuhan Ekonomi Aceh</h1>
        <p>
            Menampilkan perkembangan dan perbandingan pertumbuhan
            ekonomi Aceh dengan dan tanpa sektor minyak dan gas bumi.
        </p>
    </div>
    """, unsafe_allow_html=True)

    # ======================================
    # MENGENALI KOLOM DATA
    # ======================================

    # Membersihkan data angka
    for col in df.columns:
        if df[col].dtype == "object":
            cleaned = (
                df[col].astype(str)
                .str.strip()
                .str.replace("%", "", regex=False)
            )

            # Mengubah desimal koma menjadi titik
            cleaned = cleaned.str.replace(",", ".", regex=False)

            converted = pd.to_numeric(cleaned, errors="coerce")

            if converted.notna().sum() >= max(2, len(df) * 0.5):
                df[col] = converted

    # Mencari kolom tahun
    year_col = None

    for col in df.columns:
        if any(word in col.lower() for word in ["tahun", "year", "periode"]):
            year_col = col
            break

    # Mencari kolom angka
    numeric_cols = [
        col for col in df.select_dtypes(include="number").columns
        if col != year_col
    ]

    # ======================================
    # RINGKASAN DATA
    # ======================================

    st.markdown(
        '<div class="section-heading">📌 Ringkasan Data</div>',
        unsafe_allow_html=True
    )

    if year_col:
        years = sorted(df[year_col].dropna().unique())
        period_text = (
            f"{years[0]} – {years[-1]}" if len(years) > 0 else "-"
        )
    else:
        years = []
        period_text = "Tidak tersedia"

    c1, c2, c3 = st.columns(3)

    with c1:
        st.metric("Jumlah Observasi", f"{len(df):,}")

    with c2:
        st.metric("Periode Pengamatan", period_text)

    with c3:
        st.metric("Jumlah Indikator Angka", len(numeric_cols))

    st.markdown("""
    <div class="info-box">
        💡 Gunakan filter di bawah untuk memilih periode dan indikator
        yang ingin ditampilkan.
    </div>
    """, unsafe_allow_html=True)

    # ======================================
    # FILTER DATA
    # ======================================

    st.markdown(
        '<div class="section-heading">⚙️ Filter Data</div>',
        unsafe_allow_html=True
    )

    filtered_df = df.copy()

    if year_col and len(years) >= 2:
        selected_years = st.select_slider(
            "Pilih rentang tahun",
            options=years,
            value=(years[0], years[-1])
        )

        filtered_df = filtered_df[
            (filtered_df[year_col] >= selected_years[0]) &
            (filtered_df[year_col] <= selected_years[1])
        ]

    elif year_col and len(years) == 1:
        st.caption(f"Tahun pengamatan: {years[0]}")

    if numeric_cols:
        default_cols = numeric_cols[:min(2, len(numeric_cols))]

        selected_cols = st.multiselect(
            "Pilih indikator yang ingin dibandingkan",
            options=numeric_cols,
            default=default_cols
        )
    else:
        selected_cols = []

    # ======================================
    # VISUALISASI
    # ======================================

    st.markdown(
        '<div class="section-heading">📈 Visualisasi Pertumbuhan Ekonomi</div>',
        unsafe_allow_html=True
    )

    if selected_cols:

        if year_col:
            chart_data = filtered_df[[year_col] + selected_cols].copy()
            chart_data = chart_data.dropna(subset=[year_col])
            chart_data = chart_data.set_index(year_col)

            st.markdown(
                '<div class="panel">',
                unsafe_allow_html=True
            )

            st.line_chart(
                chart_data,
                use_container_width=True
            )

            st.markdown(
                '</div>',
                unsafe_allow_html=True
            )

        else:
            st.bar_chart(
                filtered_df[selected_cols],
                use_container_width=True
            )

        # Statistik indikator pertama
        main_col = selected_cols[0]
        values = filtered_df[main_col].dropna()

        if not values.empty:
            st.markdown(
                '<div class="section-heading">🔎 Statistik Indikator</div>',
                unsafe_allow_html=True
            )

            a, b, c = st.columns(3)

            with a:
                st.metric("Nilai Tertinggi", f"{values.max():.2f}")

            with b:
                st.metric("Nilai Terendah", f"{values.min():.2f}")

            with c:
                st.metric("Nilai Rata-rata", f"{values.mean():.2f}")

    else:
        st.info(
            "Belum ada indikator angka yang dipilih. "
            "Pastikan data CSV memiliki kolom angka."
        )

    # ======================================
    # TABEL DATA
    # ======================================

    st.markdown(
        '<div class="section-heading">📋 Tabel Data Pertumbuhan Ekonomi</div>',
        unsafe_allow_html=True
    )

    st.caption(
        "Berikut merupakan data sesuai periode yang dipilih pada filter."
    )

    st.dataframe(
        filtered_df,
        use_container_width=True,
        hide_index=True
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
