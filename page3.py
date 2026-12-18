
from pathlib import Path

import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# ============================================================
# THEME & COLOR
# ============================================================

BG_COLOR = "#F5F3EF"
CARD_COLOR = "#FFFFFF"
TEXT_DARK = "#35110F"
TEXT_MUTED = "#81716B"
ACCENT_MAROON = "#8B261D"
ACCENT_GOLD = "#D4A13A"
GRID_COLOR = "#E8E1D9"
BORDER_COLOR = "#E4DBD2"

# ============================================================
# CUSTOM CSS
# ============================================================

st.markdown(
    f"""
    <style>
    .stApp {{
        background-color: {BG_COLOR};
        color: {TEXT_DARK};
    }}

    [data-testid="stHeader"] {{
        background-color: {BG_COLOR};
    }}

    .block-container {{
        padding-top: 2rem;
        padding-bottom: 3rem;
        max-width: 1450px;
    }}

    /* HEADER */
    .hero {{
        background: linear-gradient(
            120deg,
            #35110F 0%,
            #6D211A 60%,
            #8B261D 100%
        );
        padding: 32px 36px;
        border-radius: 20px;
        margin-bottom: 30px;
        box-shadow: 0 8px 25px rgba(53,17,15,0.10);
    }}

    .hero-label {{
        color: #DDB66F;
        font-size: 11px;
        font-weight: 800;
        letter-spacing: 3px;
        margin-bottom: 14px;
    }}

    .hero-title {{
        color: #FFFFFF;
        font-size: 32px;
        font-weight: 800;
        line-height: 1.3;
        margin-bottom: 12px;
    }}

    .hero-desc {{
        color: #E8DAD3;
        font-size: 14px;
        line-height: 1.7;
        max-width: 750px;
    }}

    .hero-tag {{
        display: inline-block;
        margin-top: 20px;
        padding: 7px 14px;
        color: #F1D9A8;
        background: rgba(255,255,255,0.09);
        border: 1px solid rgba(255,255,255,0.13);
        border-radius: 30px;
        font-size: 11px;
        letter-spacing: 0.5px;
    }}

    /* SECTION */
    .section-heading {{
        color: {TEXT_DARK};
        font-size: 20px;
        font-weight: 800;
        margin-bottom: 6px;
    }}

    .section-desc {{
        color: {TEXT_MUTED};
        font-size: 13px;
        margin-bottom: 22px;
        line-height: 1.6;
    }}

    /* FILTER CONTAINER */
    div[data-testid="stVerticalBlockBorderWrapper"] {{
        background-color: {CARD_COLOR};
        border: 1px solid {BORDER_COLOR};
        border-radius: 16px;
    }}

    /* FILTER LABEL */
    label {{
        color: {TEXT_DARK} !important;
        font-weight: 600 !important;
        font-size: 13px !important;
    }}

    /* SELECT BOX */
    div[data-baseweb="select"] > div {{
        border-radius: 10px;
        border-color: {BORDER_COLOR};
        background-color: #FFFFFF;
    }}

    /* SLIDER */
    div[data-testid="stSlider"] {{
        padding-top: 8px;
    }}

    /* CHART CARD */
    .chart-caption {{
        color: {TEXT_MUTED};
        font-size: 12px;
        margin-top: 5px;
        margin-bottom: 15px;
    }}

    /* EXPANDER */
    details {{
        background-color: {CARD_COLOR};
        border: 1px solid {BORDER_COLOR};
        border-radius: 12px;
        padding: 5px 10px;
    }}

    /* FOOTER */
    .footer {{
        text-align: center;
        color: {TEXT_MUTED};
        font-size: 11px;
        margin-top: 30px;
        padding-top: 20px;
        border-top: 1px solid {BORDER_COLOR};
    }}

    </style>
    """,
    unsafe_allow_html=True,
)

# ============================================================
# HEADER
# ============================================================

st.markdown(
    """
    <div class="hero">
        <div class="hero-label">
            ECONOMIC DATA INSIGHT
        </div>

        <div class="hero-title">
            Visualisasi Pertumbuhan Ekonomi<br>
            Provinsi Aceh
        </div>

        <div class="hero-desc">
            Eksplorasi perkembangan ekonomi Provinsi Aceh melalui
            visualisasi data berdasarkan tahun, triwulan, dan kategori
            pengeluaran. Grafik ini membantu melihat pola perubahan
            ekonomi serta membandingkan perkembangan antar kategori.
        </div>

        <div class="hero-tag">
            📊 Interactive Economic Visualization
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

# ============================================================
# READ CSV
# ============================================================

nama_file = "Pertumbuhan Ekonomi Aceh Migas vs Non-Migas.csv"

kandidat_path = [
    Path(__file__).resolve().parent / nama_file,
    Path(__file__).resolve().parent.parent / nama_file,
    Path.cwd() / nama_file,
]

file_path = next(
    (p for p in kandidat_path if p.exists()),
    None,
)

if file_path is None:
    st.error(f"File `{nama_file}` tidak ditemukan.")
    st.stop()

df = pd.read_csv(file_path)

if len(df.columns) == 1 and ";" in str(df.columns[0]):
    df = pd.read_csv(file_path, sep=";")


# ============================================================
# CLEANING NUMERIC DATA
# ============================================================

def bersihkan_angka(series):
    s = (
        series.astype(str)
        .str.replace("%", "", regex=False)
        .str.replace("\u2212", "-", regex=False)
        .str.replace(",", ".", regex=False)
        .str.strip()
    )

    return pd.to_numeric(s, errors="coerce")


# ============================================================
# DETECT COLUMN
# ============================================================

tahun_col = next(
    (c for c in df.columns if "tahun" in str(c).lower()),
    None,
)

triwulan_col = next(
    (c for c in df.columns if "triwulan" in str(c).lower()),
    None,
)

kat_col = next(
    (
        c for c in df.columns
        if "kategori" in str(c).lower()
        or "jenis" in str(c).lower()
    ),
    None,
)

nilai_col = next(
    (
        c for c in df.columns
        if "jumlah" in str(c).lower()
        or "nilai" in str(c).lower()
        or "pertumbuhan" in str(c).lower()
    ),
    None,
)

# Fallback numeric column
if nilai_col is None:
    for c in reversed(df.columns):
        if c != tahun_col and bersihkan_angka(df[c]).notna().sum() > 0:
            nilai_col = c
            break

if tahun_col is None or nilai_col is None:
    st.error("Kolom tahun atau nilai numerik tidak ditemukan.")
    st.stop()


# ============================================================
# PREPARE DATA
# ============================================================

df_clean = df.copy()

df_clean[tahun_col] = bersihkan_angka(df_clean[tahun_col])
df_clean[nilai_col] = bersihkan_angka(df_clean[nilai_col])

df_clean = df_clean.dropna(
    subset=[tahun_col, nilai_col]
).copy()

df_clean[tahun_col] = df_clean[tahun_col].astype(int)

if df_clean.empty:
    st.warning("Data tidak tersedia untuk divisualisasikan.")
    st.stop()

tahun_min = int(df_clean[tahun_col].min())
tahun_max = int(df_clean[tahun_col].max())


# ============================================================
# FILTER SECTION
# ============================================================

st.markdown(
    '<div class="section-heading">Eksplorasi Data</div>',
    unsafe_allow_html=True,
)

st.markdown(
    '<div class="section-desc">'
    'Atur periode dan kategori pengeluaran untuk melihat '
    'perubahan pertumbuhan ekonomi.'
    '</div>',
    unsafe_allow_html=True,
)

with st.container(border=True):

    col1, col2 = st.columns([1, 1.4], gap="large")

    with col1:

        st.markdown("**Periode Analisis**")

        rentang_tahun = st.slider(
            "Rentang Tahun",
            min_value=tahun_min,
            max_value=tahun_max,
            value=(tahun_min, tahun_max),
            label_visibility="visible",
        )

        st.caption(
            f"Periode: {rentang_tahun[0]} — {rentang_tahun[1]}"
        )

    with col2:

        st.markdown("**Kategori Pengeluaran**")

        if kat_col is not None:

            opsi_kat = sorted(
                df_clean[kat_col]
                .dropna()
                .astype(str)
                .unique()
                .tolist()
            )

            default_kat = opsi_kat[:2] if len(opsi_kat) >= 2 else opsi_kat

            dipilih_kat = st.multiselect(
                "Pilih kategori",
                options=opsi_kat,
                default=default_kat,
                label_visibility="collapsed",
            )

        else:
            dipilih_kat = []


# ============================================================
# APPLY FILTER
# ============================================================

df_filtered = df_clean[
    (df_clean[tahun_col] >= rentang_tahun[0])
    &
    (df_clean[tahun_col] <= rentang_tahun[1])
].copy()

if kat_col is not None and dipilih_kat:

    df_filtered = df_filtered[
        df_filtered[kat_col].astype(str).isin(dipilih_kat)
    ].copy()

elif kat_col is not None and not dipilih_kat:

    st.info("Pilih minimal satu kategori pengeluaran.")
    st.stop()

if df_filtered.empty:
    st.warning("Tidak ada data pada filter yang dipilih.")
    st.stop()


# ============================================================
# CHART SECTION
# ============================================================

st.markdown(
    '<div class="section-heading">Tren Pertumbuhan Ekonomi</div>',
    unsafe_allow_html=True,
)

st.markdown(
    '<div class="section-desc">'
    'Perbandingan perkembangan ekonomi berdasarkan kategori '
    'pengeluaran dalam periode yang dipilih.'
    '</div>',
    unsafe_allow_html=True,
)


# ============================================================
# YEARLY AGGREGATION
# ============================================================

df_chart = df_filtered.copy()

if kat_col is not None:

    df_chart["_kategori"] = df_chart[kat_col].astype(str)

    df_agg = (
        df_chart
        .groupby(
            [tahun_col, "_kategori"],
            as_index=False,
        )[nilai_col]
        .mean()
        .sort_values(tahun_col)
    )

    pivot_df = df_agg.pivot(
        index=tahun_col,
        columns="_kategori",
        values=nilai_col,
    ).sort_index()

else:

    pivot_df = (
        df_chart
        .groupby(tahun_col)[nilai_col]
        .mean()
        .to_frame()
        .sort_index()
    )


# ============================================================
# PLOT
# ============================================================

with st.container(border=True):

    st.markdown(
        '<div class="chart-caption">'
        'Annual economic growth trend'
        '</div>',
        unsafe_allow_html=True,
    )

    fig, ax = plt.subplots(
        figsize=(12, 5.5),
        dpi=160,
    )

    fig.patch.set_facecolor(CARD_COLOR)
    ax.set_facecolor(CARD_COLOR)

    palette = [
        ACCENT_MAROON,
        ACCENT_GOLD,
        "#684338",
        "#B86B43",
        "#53765F",
        "#79648C",
    ]

    markers = ["o", "s", "^", "D", "P", "X"]

    for idx, kategori in enumerate(pivot_df.columns):

        warna = palette[idx % len(palette)]
        marker = markers[idx % len(markers)]

        seri = pivot_df[kategori].dropna()

        ax.plot(
            seri.index,
            seri.values,
            color=warna,
            marker=marker,
            markersize=6,
            linewidth=2.7,
            label=str(kategori),
            solid_capstyle="round",
            zorder=3,
        )

        # Value labels
        for x_val, y_val in zip(seri.index, seri.values):

            offset_y = 9 if idx % 2 == 0 else -14

            ax.annotate(
                f"{float(y_val):.2f}",
                (x_val, y_val),
                textcoords="offset points",
                xytext=(0, offset_y),
                ha="center",
                fontsize=7.5,
                color=warna,
                fontweight="bold",
            )

    # Zero reference line
    ax.axhline(
        0,
        color=TEXT_MUTED,
        linestyle="--",
        linewidth=1.1,
        alpha=0.65,
    )

    # Axis
    ax.set_xlabel(
        "Tahun",
        fontsize=10,
        fontweight="bold",
        color=TEXT_DARK,
        labelpad=10,
    )

    ax.set_ylabel(
        str(nilai_col).replace("_", " ").title(),
        fontsize=10,
        fontweight="bold",
        color=TEXT_DARK,
        labelpad=10,
    )

    ax.set_xticks(pivot_df.index)

    ax.tick_params(
        axis="both",
        colors=TEXT_MUTED,
        labelsize=9,
        length=0,
        pad=8,
    )

    # Grid
    ax.grid(
        axis="y",
        color=GRID_COLOR,
        linewidth=0.8,
    )

    ax.set_axisbelow(True)

    # Remove unnecessary borders
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)

    ax.spines["left"].set_color(BORDER_COLOR)
    ax.spines["bottom"].set_color(BORDER_COLOR)

    # Legend
    legend = ax.legend(
        loc="upper left",
        frameon=True,
        facecolor=CARD_COLOR,
        edgecolor=BORDER_COLOR,
        fontsize=8.5,
        ncol=min(len(pivot_df.columns), 3),
    )

    for text in legend.get_texts():
        text.set_color(TEXT_DARK)

    plt.tight_layout(pad=2)

    st.pyplot(
        fig,
        use_container_width=True,
    )

    plt.close(fig)


# ============================================================
# FOOTER
# ============================================================

st.markdown(
    """
    <div class="footer">
        ECONOMIC DATA INSIGHT
        <br>
        Economic Visualization · Aceh
    </div>
    """,
    unsafe_allow_html=True,
)
