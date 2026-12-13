from pathlib import Path
import matplotlib.pyplot as plt
import pandas as pd
import streamlit as st

BG_COLOR = "#F5F3EF"
TEXT_DARK = "#2B0807"
TEXT_MUTED = "#6E5D57"
ACCENT_GOLD = "#D49B2A"
ACCENT_MAROON = "#8B261D"
GRID_COLOR = "#E2DDD5"

st.markdown(
    f"""
    <style>
    .stApp {{ background-color: {BG_COLOR}; color: {TEXT_DARK}; }}
    .kicker {{ color: {ACCENT_MAROON}; font-weight: 700; letter-spacing: 2px; font-size: 12px; }}
    .judul-halaman {{ color: {TEXT_DARK}; font-weight: 800; font-size: 30px; margin: 4px 0 6px 0; }}
    .sub-halaman {{ color: {TEXT_MUTED}; font-size: 15px; margin-bottom: 18px; }}
    </style>
    """,
    unsafe_allow_html=True,
)

st.markdown('<div class="kicker">VISUALISASI DATA</div>', unsafe_allow_html=True)
st.markdown('<div class="judul-halaman">Visualisasi Pertumbuhan Ekonomi Provinsi Aceh</div>', unsafe_allow_html=True)
st.markdown(
    '<div class="sub-halaman">Eksplorasi data ekonomi Provinsi Aceh berdasarkan tahun, triwulan, dan kategori pengeluaran.</div>',
    unsafe_allow_html=True,
)

def bersihkan_angka(series):
    s = (
        series.astype(str)
        .str.replace("%", "", regex=False)
        .str.replace("\u2212", "-", regex=False)
        .str.replace(",", ".", regex=False)
        .str.strip()
    )
    return pd.to_numeric(s, errors="coerce")

nama_file = "Pertumbuhan Ekonomi Aceh Migas vs Non-Migas.csv"
kandidat_path = [
    Path(__file__).resolve().parent / nama_file,
    Path(__file__).resolve().parent.parent / nama_file,
    Path.cwd() / nama_file,
]
file_path = next((p for p in kandidat_path if p.exists()), None)

if file_path is None:
    st.error(f"File `{nama_file}` tidak ditemukan.")
    st.stop()

df = pd.read_csv(file_path)
if len(df.columns) == 1 and ";" in str(df.columns[0]):
    df = pd.read_csv(file_path, sep=";")

tahun_col = next((c for c in df.columns if "tahun" in str(c).lower()), None)
triwulan_col = next((c for c in df.columns if "triwulan" in str(c).lower()), None)
kat_col = next((c for c in df.columns if "kategori" in str(c).lower() or "jenis" in str(c).lower()), None)
nilai_col = next((c for c in df.columns if "jumlah" in str(c).lower() or "nilai" in str(c).lower() or "pertumbuhan" in str(c).lower()), None)

# Cadangan jika nama kolom berbeda
if nilai_col is None:
    for c in reversed(df.columns):
        if c != tahun_col and bersihkan_angka(df[c]).notna().sum() > 0:
            nilai_col = c
            break

if tahun_col is None or nilai_col is None:
    st.error("Kolom tahun atau nilai numerik tidak ditemukan.")
    st.dataframe(df.head(15), use_container_width=True)
    st.stop()

df_clean = df.copy()
df_clean[tahun_col] = bersihkan_angka(df_clean[tahun_col])
df_clean[nilai_col] = bersihkan_angka(df_clean[nilai_col])
df_clean = df_clean.dropna(subset=[tahun_col, nilai_col]).copy()
df_clean[tahun_col] = df_clean[tahun_col].astype(int)

if df_clean.empty:
    st.warning("Tidak ada baris data numerik yang valid.")
    st.dataframe(df.head(15), use_container_width=True)
    st.stop()

# Filter interaktif
col_f1, col_f2 = st.columns(2)
tahun_min, tahun_max = int(df_clean[tahun_col].min()), int(df_clean[tahun_col].max())

with col_f1:
    rentang_tahun = st.slider(
        "Rentang Tahun",
        min_value=tahun_min,
        max_value=tahun_max,
        value=(tahun_min, tahun_max),
    )

df_filtered = df_clean[
    (df_clean[tahun_col] >= rentang_tahun[0]) & (df_clean[tahun_col] <= rentang_tahun[1])
].copy()

with col_f2:
    if kat_col is not None:
        opsi_kat = sorted(df_filtered[kat_col].dropna().astype(str).unique().tolist())
        default_kat = opsi_kat[:2] if len(opsi_kat) >= 2 else opsi_kat
        dipilih_kat = st.multiselect("Pilih Kategori Pengeluaran", options=opsi_kat, default=default_kat)
    else:
        dipilih_kat = []

if kat_col is not None and dipilih_kat:
    df_filtered = df_filtered[df_filtered[kat_col].astype(str).isin(dipilih_kat)].copy()

if df_filtered.empty:
    st.info("Data kosong untuk kombinasi filter yang dipilih. Ubah rentang tahun atau kategori.")
    st.stop()

# Agregasi tahunan (rata-rata jika ada data triwulanan)
if kat_col is not None and dipilih_kat:
    df_agg = (
        df_filtered.groupby([tahun_col, df_filtered[kat_col].astype(str)], as_index=False)[nilai_col]
        .mean()
        .sort_values(tahun_col)
    )
    pivot_df = df_agg.pivot(index=tahun_col, columns=kat_col, values=nilai_col).sort_index()
else:
    pivot_df = (
        df_filtered.groupby(tahun_col, as_index=False)[nilai_col]
        .mean()
        .sort_values(tahun_col)
        .set_index(tahun_col)
    )

fig, ax = plt.subplots(figsize=(10, 5), dpi=150)
fig.patch.set_facecolor(BG_COLOR)
ax.set_facecolor(BG_COLOR)

palette = [ACCENT_MAROON, ACCENT_GOLD, "#5C3A21", "#A85A28", "#2B0807"]
markers = ["o", "s", "^", "D", "P"]

for idx, col_name in enumerate(pivot_df.columns):
    warna = palette[idx % len(palette)]
    marker = markers[idx % len(markers)]
    seri = pivot_df[col_name].dropna()
    ax.plot(
        seri.index,
        seri.values,
        marker=marker,
        linewidth=2.5,
        markersize=6,
        color=warna,
        label=str(col_name),
    )
    for x_val, y_val in zip(seri.index, seri.values):
        offset_y = 8 if idx % 2 == 0 else -14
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

ax.axhline(0, color=TEXT_MUTED, linestyle="--", linewidth=1, alpha=0.6)
ax.set_xlabel("Tahun", fontsize=10, fontweight="bold", color=TEXT_DARK, labelpad=8)
ax.set_ylabel(str(nilai_col), fontsize=10, fontweight="bold", color=TEXT_DARK, labelpad=8)
ax.set_xticks(pivot_df.index)
ax.tick_params(colors=TEXT_MUTED, labelsize=9)
ax.grid(axis="y", color=GRID_COLOR, linestyle="-", linewidth=0.8)
ax.set_axisbelow(True)
ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)

leg = ax.legend(frameon=True, facecolor=BG_COLOR, edgecolor="#D8D0C5", fontsize=8.5, loc="best")
for text in leg.get_texts():
    text.set_color(TEXT_DARK)

plt.tight_layout()
st.pyplot(fig)

with st.expander("Lihat Tabel Data"):
    st.dataframe(df_filtered, use_container_width=True)
