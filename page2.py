
import streamlit as st
import pandas as pd
from pathlib import Path
from html import escape
from textwrap import dedent
import re

# ==================================================
# 1. PENGATURAN FILE
# ==================================================

BASE_DIR = Path(__file__).resolve().parent

NAMA_FILE = "sumber-pertumbuhan-ekonomi-y-on-y-menurut-pengeluaran.csv"
FILE_PATH = BASE_DIR / NAMA_FILE

IMAGE_URL = (
    "https://upload.wikimedia.org/wikipedia/commons/e/ed/"
    "Masjid_Baiturrahman_Banda_Aceh.jpg"
)


# ==================================================
# 2. FUNGSI MENAMPILKAN HTML
# ==================================================

def render_html(content):
    """
    Membersihkan indentasi HTML agar tidak dianggap
    sebagai blok kode oleh Streamlit.
    """
    st.markdown(
        dedent(content).strip(),
        unsafe_allow_html=True
    )


# ==================================================
# 3. CSS PAGE 2
# ==================================================

render_html("""
<style>

/* FONT KHUSUS PAGE 2 */
.hero,
.summary-card,
.section-title,
.section-description,
.modern-table,
.footer {
    font-family: "Segoe UI", Arial, sans-serif !important;
}

/* UKURAN TULISAN */
.hero-title {
    font-size: 34px !important;
}

.hero-subtitle {
    font-size: 16px !important;
}

.summary-value {
    font-size: 27px !important;
}

/* HEADER FOTO */
.hero {
    min-height: 270px;
    padding: 35px;
    border-radius: 18px;
    overflow: hidden;

    background-image:
        linear-gradient(
            90deg,
            rgba(75, 15, 34, 0.90),
            rgba(75, 15, 34, 0.60),
            rgba(75, 15, 34, 0.10)
        ),
        url("https://upload.wikimedia.org/wikipedia/commons/e/ed/Masjid_Baiturrahman_Banda_Aceh.jpg");

    background-size: cover;
    background-position: center;
    display: flex;
    align-items: center;
    margin-bottom: 24px;
}

.hero-content {
    max-width: 650px;
}

.hero-title {
    color: #FFFFFF;
    font-weight: 750;
    line-height: 1.25;
    margin-bottom: 12px;
}

.hero-subtitle {
    color: #FFF1E6;
    line-height: 1.6;
}

/* TIGA KOTAK RINGKASAN SAJA */
.summary-card {
    min-height: 112px;
    padding: 20px;
    border-radius: 15px;
    border: 1px solid #C9A45F;
    box-shadow: 0 4px 12px rgba(70, 25, 38, 0.12);
    position: relative;
    overflow: hidden;
}

.card-one {
    background: linear-gradient(135deg, #651B32, #842C48);
}

.card-two {
    background: linear-gradient(135deg, #7A3048, #9A5261);
}

.card-three {
    background: linear-gradient(135deg, #512333, #703044);
}

.summary-label {
    color: #F5D68B;
    font-size: 13px;
    font-weight: 600;
    margin-bottom: 10px;
    letter-spacing: 0.5px;
}

.summary-value {
    color: #FFFFFF;
    font-weight: 750;
    line-height: 1.2;
}

/* JUDUL BAGIAN */
.section-title {
    color: #651B32;
    font-size: 22px;
    font-weight: 750;
    margin-top: 24px;
    margin-bottom: 5px;
}

.section-description {
    color: #78635B;
    font-size: 14px;
    margin-bottom: 13px;
}

/* INPUT PENCARIAN */
div[data-testid="stTextInput"] input {
    border-radius: 10px;
    min-height: 45px;
    font-size: 15px !important;
}

/* TOMBOL DOWNLOAD */
div.stDownloadButton > button {
    background: #651B32;
    color: #F5D68B;
    border: 1px solid #B68A43;
    border-radius: 10px;
    padding: 11px 20px;
    font-weight: 700;
    transition: 0.2s ease;
}

div.stDownloadButton > button:hover {
    background: #842C48;
    color: #FFFFFF;
    border-color: #D7B66E;
}

/* TABEL DATA */
.table-container {
    width: 100%;
    overflow-x: auto;
    padding-bottom: 8px;
}

.modern-table {
    width: 100%;
    min-width: 650px;
    border-collapse: separate;
    border-spacing: 0 7px;
    font-size: 14px;
}

/* HEADER TABEL */
.modern-table thead th {
    background: #651B32;
    color: #F5D68B;
    padding: 16px 15px;
    text-align: left;
    font-size: 14px;
    font-weight: 700;
    white-space: nowrap;
}

.modern-table thead th:first-child {
    border-radius: 10px 0 0 10px;
}

.modern-table thead th:last-child {
    border-radius: 0 10px 10px 0;
}

/* SELURUH BARIS DATA */
.modern-table tbody tr {
    background: #F1E6D6;
    transition: background 0.2s ease;
}

.modern-table tbody tr:nth-child(even) {
    background: #E8D8C2;
}

.modern-table tbody tr:hover {
    background: #D9C19D;
}

.modern-table tbody td {
    color: #49303A;
    padding: 15px;
    border-top: 1px solid #DDCBB2;
    border-bottom: 1px solid #DDCBB2;
    white-space: nowrap;
    font-size: 14px;
}

.modern-table tbody td:first-child {
    border-left: 4px solid #B68A43;
    border-radius: 9px 0 0 9px;
    font-weight: 600;
}

.modern-table tbody td:last-child {
    border-radius: 0 9px 9px 0;
}

/* FOOTER */
.footer {
    text-align: center;
    color: #806B62;
    font-size: 12px;
    margin-top: 28px;
    padding: 12px;
}

</style>
""")


# ==================================================
# 4. MEMBACA DATA CSV
# ==================================================

@st.cache_data
def load_data(file_path):

    try:
        data = pd.read_csv(
            file_path,
            sep=None,
            engine="python",
            dtype=str,
            keep_default_na=False,
            encoding="utf-8-sig"
        )

    except Exception:
        data = pd.read_csv(
            file_path,
            dtype=str,
            keep_default_na=False,
            encoding="utf-8-sig"
        )

    return data


# ==================================================
# 5. MENGAMBIL PERIODE DATA
# ==================================================

def get_period(data):

    year_column = next(
        (
            col for col in data.columns
            if "tahun" in str(col).lower()
        ),
        None
    )

    if year_column is None:
        return "-"

    years = []

    for value in data[year_column]:

        match = re.search(r"(19|20)\d{2}", str(value))

        if match:
            years.append(int(match.group(0)))

    if not years:
        return "-"

    return f"{min(years)}–{max(years)}"


# ==================================================
# 6. MEMBUAT TABEL HTML
# ==================================================

def create_html_table(data):

    headers = "".join(
        f"<th>{escape(str(column))}</th>"
        for column in data.columns
    )

    rows = []

    for _, row in data.iterrows():

        cells = "".join(
            f"<td>{escape(str(value))}</td>"
            for value in row
        )

        rows.append(f"<tr>{cells}</tr>")

    table_html = f"""
    <div class="table-container">
        <table class="modern-table">
            <thead>
                <tr>{headers}</tr>
            </thead>
            <tbody>
                {''.join(rows)}
            </tbody>
        </table>
    </div>
    """

    return dedent(table_html).strip()


# ==================================================
# 7. HALAMAN UTAMA PAGE 2
# ==================================================

def run():

    # CEK FILE CSV
    if not FILE_PATH.exists():

        st.error(
            f"File CSV tidak ditemukan: {NAMA_FILE}. "
            "Pastikan CSV berada satu folder dengan page2.py."
        )

        return

    # MEMBACA DATA
    try:
        df = load_data(str(FILE_PATH))

    except Exception as error:

        st.error(f"Gagal membaca file CSV: {error}")
        return

    if df.empty:

        st.warning("File CSV belum memiliki data.")
        return

    # CEK KOLOM DATA
    if len(df.columns) == 0:

        st.error("Kolom CSV tidak terbaca. Periksa format file.")
        return

    # ==================================================
    # HEADER FOTO DAN JUDUL
    # ==================================================

    render_html("""
    <div class="hero">
        <div class="hero-content">
            <div class="hero-title">
                Data Pertumbuhan Ekonomi Aceh
            </div>
            <div class="hero-subtitle">
                Informasi pertumbuhan ekonomi berdasarkan
                komponen pengeluaran, termasuk Migas dan Non-Migas.
            </div>
        </div>
    </div>
    """)

    # ==================================================
    # TIGA KOTAK RINGKASAN
    # ==================================================

    total_data = len(df)
    total_kolom = len(df.columns)
    periode = get_period(df)

    col1, col2, col3 = st.columns(3, gap="medium")

    with col1:

        render_html(f"""
        <div class="summary-card card-one">
            <div class="summary-label">TOTAL DATA</div>
            <div class="summary-value">{total_data:,}</div>
        </div>
        """)

    with col2:

        render_html(f"""
        <div class="summary-card card-two">
            <div class="summary-label">PERIODE DATA</div>
            <div class="summary-value">{escape(periode)}</div>
        </div>
        """)

    with col3:

        render_html(f"""
        <div class="summary-card card-three">
            <div class="summary-label">JUMLAH KOLOM</div>
            <div class="summary-value">{total_kolom}</div>
        </div>
        """)

    # ==================================================
    # PENCARIAN
    # ==================================================

    render_html("""
    <div class="section-title">
        Database Pertumbuhan Ekonomi
    </div>
    <div class="section-description">
        Cari data berdasarkan tahun, kategori,
        atau isi kolom lainnya.
    </div>
    """)

    keyword = st.text_input(
        "Cari data",
        placeholder="Ketik kata kunci yang ingin dicari...",
        label_visibility="collapsed"
    )

    if keyword.strip():

        mask = df.apply(
            lambda column: column.str.contains(
                keyword,
                case=False,
                na=False,
                regex=False
            )
        ).any(axis=1)

        filtered_df = df[mask]

    else:

        filtered_df = df

    st.caption(
        f"Menampilkan {len(filtered_df):,} dari {len(df):,} baris data."
    )

    # ==================================================
    # DOWNLOAD DI ATAS TABEL
    # ==================================================

    render_html("""
    <div class="section-title">
        Unduh Data
    </div>
    <div class="section-description">
        Download seluruh data asli dalam format CSV.
    </div>
    """)

    original_csv = FILE_PATH.read_bytes()

    st.download_button(
        label="⬇ DOWNLOAD DATA CSV",
        data=original_csv,
        file_name=NAMA_FILE,
        mime="text/csv",
        use_container_width=True
    )

    # ==================================================
    # TABEL DATA
    # ==================================================

    render_html("""
    <div class="section-title">
        Tabel Data Pertumbuhan Ekonomi
    </div>
    """)

    if filtered_df.empty:

        st.warning("Data yang dicari tidak ditemukan.")

    else:

        table_html = create_html_table(filtered_df)

        render_html(table_html)

    # ==================================================
    # FOOTER
    # ==================================================

    render_html("""
    <div class="footer">
        DATA PERTUMBUHAN EKONOMI ACEH
    </div>
    """)


# ==================================================
# 8. JALANKAN PAGE 2
# ==================================================

run()
