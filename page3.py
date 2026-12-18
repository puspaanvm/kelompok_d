"""
Halaman VISUALISASI - Dashboard Ekonomi Aceh
Versi tampilan baru: font konsisten, hero tidak lagi tampil sebagai kode,
KPI, insight otomatis, dan beberapa jenis grafik interaktif (Plotly).

Pastikan requirements.txt berisi:  streamlit, pandas, plotly
"""

import html
import re
from pathlib import Path

import pandas as pd
import plotly.graph_objects as go
import streamlit as st

# ============================================================
# TEMA & KONFIGURASI
# ============================================================

BG_COLOR = "#F6F2EC"
CARD_COLOR = "#FFFFFF"
TEXT_DARK = "#35110F"
TEXT_MUTED = "#81716B"
ACCENT_MAROON = "#8B261D"
ACCENT_GOLD = "#D4A13A"
GRID_COLOR = "#EDE6DD"
BORDER_COLOR = "#E4DBD2"
POSITIF = "#2E7D5B"
NEGATIF = "#B3261E"

FONT = "Plus Jakarta Sans"
FONT_STACK = f"'{FONT}', 'Segoe UI', Arial, sans-serif"

NAMA_FILE = "Pertumbuhan Ekonomi Aceh Migas vs Non-Migas.csv"

# Ubah dua baris ini kalau satuan datamu berbeda
LABEL_NILAI = "Pertumbuhan (%)"
SATUAN = "%"

# Warna tiap kategori (urutan tetap, tidak berubah saat filter diganti)
PALETTE = [
    "#8B261D",  # maroon
    "#D4A13A",  # gold
    "#2E7D5B",  # hijau
    "#5B4B8A",  # ungu
    "#C2703D",  # tembaga
    "#2F6F9F",  # biru
    "#6B4A3A",  # cokelat
    "#C45A7A",  # mawar
]


def html_block(markup: str) -> None:
    """Render HTML tanpa indentasi/baris kosong.

    Markdown menganggap baris yang menjorok 4 spasi sebagai code block.
    Itu penyebab hero di versi lama tampil sebagai kode.
    """
    rapi = " ".join(b.strip() for b in markup.strip().splitlines() if b.strip())
    st.markdown(rapi, unsafe_allow_html=True)


# ============================================================
# CSS
# ============================================================

CSS_VARS = f"""
:root {{
  --bg:{BG_COLOR}; --card:{CARD_COLOR}; --dark:{TEXT_DARK}; --muted:{TEXT_MUTED};
  --maroon:{ACCENT_MAROON}; --gold:{ACCENT_GOLD}; --grid:{GRID_COLOR}; --border:{BORDER_COLOR};
}}
"""

CSS = """
html, body, .stApp, .stApp p, .stApp label, .stApp li, .stApp h1, .stApp h2, .stApp h3,
.stApp button, .stApp input, .stApp textarea, .stApp [data-baseweb="select"] *,
.stApp [data-testid="stCaptionContainer"], .stApp [data-testid="stMarkdownContainer"] {
  font-family: 'Plus Jakarta Sans', 'Segoe UI', Arial, sans-serif !important;
}
span[data-testid="stIconMaterial"], .material-symbols-rounded, .material-icons {
  font-family: 'Material Symbols Rounded' !important;
}
.stApp { background: var(--bg); color: var(--dark); }
[data-testid="stHeader"] { background: transparent; }
.block-container { padding-top: 2rem; padding-bottom: 3rem; max-width: 1380px; }

/* HERO */
.hero { position: relative; overflow: hidden; padding: 40px 44px; margin-bottom: 28px;
  border-radius: 26px; box-shadow: 0 16px 40px rgba(53,17,15,.20);
  background: linear-gradient(125deg, #2B0D0B 0%, #5E1C16 55%, #8B261D 100%); }
.hero::before { content: ""; position: absolute; width: 380px; height: 380px; right: -100px; top: -140px;
  border-radius: 50%; background: radial-gradient(circle, rgba(212,161,58,.42), rgba(212,161,58,0) 70%); }
.hero::after { content: ""; position: absolute; width: 280px; height: 280px; right: 170px; bottom: -190px;
  border-radius: 50%; border: 1px solid rgba(255,255,255,.14); }
.hero > * { position: relative; z-index: 1; }
.hero-label { color: #E6C27A; font-size: 11px; font-weight: 800; letter-spacing: 3px; margin-bottom: 14px; }
.hero-title { color: #FFFFFF; font-size: 36px; font-weight: 800; line-height: 1.22; letter-spacing: -0.6px; margin-bottom: 14px; }
.hero-title span { color: #F1C66B; }
.hero-desc { color: #EBDDD6; font-size: 14.5px; line-height: 1.75; max-width: 760px; }
.hero-chips { display: flex; flex-wrap: wrap; gap: 10px; margin-top: 24px; }
.chip { padding: 8px 15px; border-radius: 999px; font-size: 12px; font-weight: 600; color: #F6E3B9;
  background: rgba(255,255,255,.10); border: 1px solid rgba(255,255,255,.18); }

/* JUDUL SECTION */
.section-heading { color: var(--dark); font-size: 21px; font-weight: 800; letter-spacing: -0.3px; margin: 8px 0 4px; }
.section-desc { color: var(--muted); font-size: 13.5px; line-height: 1.6; margin-bottom: 16px; }
.filter-title { color: var(--dark); font-size: 13px; font-weight: 800; letter-spacing: .4px; margin-bottom: 4px; }

/* KARTU */
.st-key-filter_card, .st-key-chart_card {
  background: var(--card); border: 1px solid var(--border); border-radius: 22px;
  padding: 24px 28px; box-shadow: 0 4px 18px rgba(53,17,15,.05); }

/* KPI */
.kpi-grid { display: grid; grid-template-columns: repeat(4, 1fr); gap: 16px; margin: 6px 0 22px; }
@media (max-width: 1000px) { .kpi-grid { grid-template-columns: repeat(2, 1fr); } }
.kpi { position: relative; overflow: hidden; background: #fff; border: 1px solid var(--border);
  border-radius: 18px; padding: 18px 20px 18px 24px; box-shadow: 0 2px 10px rgba(53,17,15,.04); }
.kpi::before { content: ""; position: absolute; left: 0; top: 0; bottom: 0; width: 6px; background: var(--accent, #8B261D); }
.kpi-label { font-size: 11px; font-weight: 700; letter-spacing: 1.2px; text-transform: uppercase; color: var(--muted); }
.kpi-value { font-size: 30px; font-weight: 800; color: var(--dark); margin: 6px 0 2px; letter-spacing: -0.6px; }
.kpi-sub { font-size: 12px; color: var(--muted); line-height: 1.4; }

/* INSIGHT */
.insight { background: linear-gradient(135deg, #FFF7E3, #FFFFFF); border: 1px solid #F0DDB0;
  border-radius: 18px; padding: 18px 24px; margin-bottom: 24px; }
.insight-title { font-weight: 800; font-size: 12px; color: var(--maroon); letter-spacing: 1.5px; margin-bottom: 8px; }
.insight ul { margin: 0; padding-left: 18px; }
.insight li { font-size: 14px; line-height: 1.8; color: var(--dark); }

.chart-caption { color: var(--muted); font-size: 13px; line-height: 1.6; margin: 2px 0 10px; }

/* WIDGET */
.stApp label { color: var(--dark) !important; font-weight: 600 !important; font-size: 13px !important; }
.stApp div[data-baseweb="select"] > div { background: #fff !important; border: 1px solid var(--border) !important;
  border-radius: 12px !important; color: var(--dark) !important; }
.stApp div[data-baseweb="select"] input { color: var(--dark) !important; }
.stApp span[data-baseweb="tag"] { background-color: var(--maroon) !important; border-radius: 8px !important; }
.stApp span[data-baseweb="tag"] * { color: #fff !important; }
.stApp div[data-testid="stSlider"] { padding-top: 6px; }

/* TAB */
.stTabs [data-baseweb="tab-list"] { gap: 6px; border-bottom: 1px solid var(--border); }
.stTabs [data-baseweb="tab"] { height: 46px; padding: 0 18px; font-weight: 700; color: var(--muted); }
.stTabs [data-baseweb="tab"] p { font-weight: 700; font-size: 14px; }
.stTabs [aria-selected="true"], .stTabs [aria-selected="true"] p { color: var(--maroon) !important; }
.stTabs [data-baseweb="tab-highlight"] { background-color: var(--maroon) !important; height: 3px; }

/* FOOTER */
.footer { text-align: center; color: var(--muted); font-size: 11.5px; line-height: 1.8; letter-spacing: .5px;
  margin-top: 34px; padding-top: 20px; border-top: 1px solid var(--border); }
"""

FONT_IMPORT = (
    "@import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:"
    "wght@400;500;600;700;800&display=swap');"
)

html_block(f"<style>{FONT_IMPORT}{CSS_VARS}{CSS}</style>")


# ============================================================
# MEMBACA & MEMBERSIHKAN DATA
# ============================================================

def bersihkan_angka(series: pd.Series) -> pd.Series:
    s = (
        series.astype(str)
        .str.replace("%", "", regex=False)
        .str.replace("\u2212", "-", regex=False)
        .str.replace(",", ".", regex=False)
        .str.strip()
    )
    return pd.to_numeric(s, errors="coerce")


ROMAWI = {"I": 1, "II": 2, "III": 3, "IV": 4}


def urut_triwulan(v) -> int:
    s = str(v).upper()
    m = re.search(r"\b(IV|III|II|I)\b", s)
    if m:
        return ROMAWI[m.group(1)]
    m = re.search(r"[1-4]", s)
    return int(m.group(0)) if m else 99


@st.cache_data(show_spinner=False)
def muat_data(path_str: str) -> pd.DataFrame:
    df = pd.read_csv(path_str, encoding="utf-8-sig")
    if len(df.columns) == 1 and ";" in str(df.columns[0]):
        df = pd.read_csv(path_str, sep=";", encoding="utf-8-sig")
    return df


base = Path(__file__).resolve().parent
kandidat_path = [base / NAMA_FILE, base.parent / NAMA_FILE, Path.cwd() / NAMA_FILE]
file_path = next((p for p in kandidat_path if p.exists()), None)

if file_path is None:
    st.error(f"File `{NAMA_FILE}` tidak ditemukan.")
    st.stop()

df = muat_data(str(file_path))


def cari_kolom(*kata):
    return next((c for c in df.columns if any(k in str(c).lower() for k in kata)), None)


tahun_col = cari_kolom("tahun")
triwulan_col = cari_kolom("triwulan")
kat_col = cari_kolom("kategori", "jenis")
nilai_col = cari_kolom("jumlah", "nilai", "pertumbuhan")

if nilai_col is None:
    for c in reversed(df.columns):
        if c != tahun_col and bersihkan_angka(df[c]).notna().sum() > 0:
            nilai_col = c
            break

if tahun_col is None or nilai_col is None:
    st.error("Kolom tahun atau nilai numerik tidak ditemukan.")
    st.stop()

# Data kerja dengan nama kolom baku
data = pd.DataFrame(
    {
        "Tahun": bersihkan_angka(df[tahun_col]),
        "Nilai": bersihkan_angka(df[nilai_col]),
        "Kategori": df[kat_col].astype(str).str.strip() if kat_col else "Pertumbuhan Ekonomi",
    }
)
if triwulan_col:
    data["Triwulan"] = df[triwulan_col].astype(str).str.strip()

data = data.dropna(subset=["Tahun", "Nilai"]).copy()
data["Tahun"] = data["Tahun"].astype(int)

if data.empty:
    st.warning("Data tidak tersedia untuk divisualisasikan.")
    st.stop()

tahun_min, tahun_max = int(data["Tahun"].min()), int(data["Tahun"].max())
opsi_kat = sorted(data["Kategori"].unique().tolist())
warna_kat = {k: PALETTE[i % len(PALETTE)] for i, k in enumerate(opsi_kat)}
opsi_tw = (
    sorted(data["Triwulan"].unique().tolist(), key=urut_triwulan) if triwulan_col else []
)


# ============================================================
# HERO
# ============================================================

html_block(
    f"""
    <div class="hero">
      <div class="hero-label">ECONOMIC DATA INSIGHT</div>
      <div class="hero-title">Visualisasi Pertumbuhan Ekonomi<br><span>Provinsi Aceh</span></div>
      <div class="hero-desc">
        Eksplorasi perkembangan ekonomi Provinsi Aceh melalui visualisasi data berdasarkan
        tahun, triwulan, dan kategori pengeluaran. Bandingkan pola perubahan antar kategori
        dengan grafik interaktif.
      </div>
      <div class="hero-chips">
        <span class="chip">📅 {tahun_min} – {tahun_max}</span>
        <span class="chip">🗂️ {len(opsi_kat)} kategori</span>
        <span class="chip">📈 {len(data):,} observasi</span>
        <span class="chip">📊 Interactive Economic Visualization</span>
      </div>
    </div>
    """
)


# ============================================================
# FILTER
# ============================================================

html_block('<div class="section-heading">Eksplorasi Data</div>')
html_block(
    '<div class="section-desc">Atur periode dan kategori pengeluaran untuk melihat '
    "perubahan pertumbuhan ekonomi.</div>"
)

with st.container(key="filter_card"):
    col1, col2 = st.columns([1, 1.5], gap="large")

    with col1:
        html_block('<div class="filter-title">📅 Periode Analisis</div>')
        if tahun_min < tahun_max:
            rentang = st.slider("Rentang Tahun", tahun_min, tahun_max, (tahun_min, tahun_max))
        else:
            rentang = (tahun_min, tahun_max)
            st.caption(f"Data hanya tersedia untuk tahun {tahun_min}.")
        tampil_label = st.toggle("Tampilkan label nilai pada grafik", value=False)

    with col2:
        html_block('<div class="filter-title">🗂️ Kategori Pengeluaran</div>')
        dipilih_kat = st.multiselect(
            "Pilih kategori",
            options=opsi_kat,
            default=opsi_kat[:2],
            label_visibility="collapsed",
        )
        dipilih_tw = opsi_tw
        if triwulan_col:
            html_block('<div class="filter-title" style="margin-top:10px">🕒 Triwulan</div>')
            dipilih_tw = st.multiselect(
                "Pilih triwulan",
                options=opsi_tw,
                default=opsi_tw,
                label_visibility="collapsed",
            )

if not dipilih_kat:
    st.info("Pilih minimal satu kategori pengeluaran.")
    st.stop()
if triwulan_col and not dipilih_tw:
    st.info("Pilih minimal satu triwulan.")
    st.stop()

mask = data["Tahun"].between(rentang[0], rentang[1]) & data["Kategori"].isin(dipilih_kat)
if triwulan_col:
    mask &= data["Triwulan"].isin(dipilih_tw)
df_f = data[mask].copy()

if df_f.empty:
    st.warning("Tidak ada data pada filter yang dipilih.")
    st.stop()

urutan_kat = [k for k in opsi_kat if k in dipilih_kat]

# Agregasi tahunan (rata-rata, sama seperti versi sebelumnya)
df_agg = df_f.groupby(["Tahun", "Kategori"], as_index=False)["Nilai"].mean().sort_values("Tahun")


# ============================================================
# RINGKASAN (KPI + INSIGHT)
# ============================================================

def fmt(v: float) -> str:
    return f"{v:.2f}{SATUAN}"


rata_total = df_agg["Nilai"].mean()
b_max = df_agg.loc[df_agg["Nilai"].idxmax()]
b_min = df_agg.loc[df_agg["Nilai"].idxmin()]
n_neg = int((df_agg["Nilai"] < 0).sum())
n_all = len(df_agg)
esc = html.escape

html_block('<div class="section-heading">Ringkasan Periode</div>')
html_block(
    f"""
    <div class="kpi-grid">
      <div class="kpi" style="--accent:{ACCENT_MAROON}">
        <div class="kpi-label">Rata-rata Pertumbuhan</div>
        <div class="kpi-value">{fmt(rata_total)}</div>
        <div class="kpi-sub">{rentang[0]} – {rentang[1]} · {len(urutan_kat)} kategori</div>
      </div>
      <div class="kpi" style="--accent:{POSITIF}">
        <div class="kpi-label">Puncak Tertinggi</div>
        <div class="kpi-value">{fmt(b_max['Nilai'])}</div>
        <div class="kpi-sub">{esc(b_max['Kategori'])} · {int(b_max['Tahun'])}</div>
      </div>
      <div class="kpi" style="--accent:{NEGATIF}">
        <div class="kpi-label">Titik Terendah</div>
        <div class="kpi-value">{fmt(b_min['Nilai'])}</div>
        <div class="kpi-sub">{esc(b_min['Kategori'])} · {int(b_min['Tahun'])}</div>
      </div>
      <div class="kpi" style="--accent:{ACCENT_GOLD}">
        <div class="kpi-label">Periode Kontraksi</div>
        <div class="kpi-value">{n_neg} <span style="font-size:15px;font-weight:600;color:{TEXT_MUTED}">dari {n_all}</span></div>
        <div class="kpi-sub">titik tahun-kategori dengan nilai negatif</div>
      </div>
    </div>
    """
)

# Insight otomatis
poin = []
rata_kat = df_agg.groupby("Kategori")["Nilai"].mean().sort_values()
if len(rata_kat) > 1:
    poin.append(
        f"<b>{esc(rata_kat.index[-1])}</b> punya rata-rata pertumbuhan tertinggi "
        f"({fmt(rata_kat.iloc[-1])}), sedangkan <b>{esc(rata_kat.index[0])}</b> "
        f"yang terendah ({fmt(rata_kat.iloc[0])})."
    )
std_kat = df_agg.groupby("Kategori")["Nilai"].std().dropna()
if len(std_kat) > 1:
    poin.append(
        f"<b>{esc(std_kat.idxmax())}</b> paling fluktuatif "
        f"(simpangan baku {std_kat.max():.2f}), <b>{esc(std_kat.idxmin())}</b> paling stabil."
    )
seri_tahun = df_agg.groupby("Tahun")["Nilai"].mean()
if len(seri_tahun) >= 2:
    t_akhir, t_sebelum = seri_tahun.index[-1], seri_tahun.index[-2]
    delta = seri_tahun.iloc[-1] - seri_tahun.iloc[-2]
    arah = "naik" if delta >= 0 else "turun"
    poin.append(
        f"Pada <b>{t_akhir}</b>, rata-rata pertumbuhan kategori terpilih {arah} "
        f"<b>{abs(delta):.2f} poin</b> dibanding {t_sebelum}."
    )
if poin:
    html_block(
        '<div class="insight"><div class="insight-title">💡 INSIGHT OTOMATIS</div><ul>'
        + "".join(f"<li>{p}</li>" for p in poin)
        + "</ul></div>"
    )


# ============================================================
# FUNGSI GRAFIK
# ============================================================

PLOT_CONFIG = {"displaylogo": False, "modeBarButtonsToRemove": ["lasso2d", "select2d"]}


def tema(fig: go.Figure, tinggi: int = 470, hover: str = "x unified") -> go.Figure:
    fig.update_layout(
        height=tinggi,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(family=FONT_STACK, color=TEXT_DARK, size=13),
        margin=dict(l=8, r=8, t=36, b=8),
        hovermode=hover,
        hoverlabel=dict(
            bgcolor="white",
            bordercolor=BORDER_COLOR,
            font=dict(family=FONT_STACK, size=13, color=TEXT_DARK),
        ),
        legend=dict(
            orientation="h", yanchor="bottom", y=1.02, xanchor="left", x=0,
            bgcolor="rgba(0,0,0,0)", font=dict(size=12, color=TEXT_DARK),
        ),
    )
    fig.update_xaxes(
        showgrid=False, showline=True, linecolor=BORDER_COLOR, ticks="", automargin=True,
        tickfont=dict(color=TEXT_MUTED, size=12), title=None,
    )
    fig.update_yaxes(
        gridcolor=GRID_COLOR, gridwidth=1, zeroline=True, zerolinecolor=TEXT_MUTED,
        zerolinewidth=1.2, showline=False, ticks="", automargin=True,
        tickfont=dict(color=TEXT_MUTED, size=12), title_standoff=14,
    )
    return fig


def tampilkan(fig: go.Figure, key: str) -> None:
    st.plotly_chart(fig, theme=None, config=PLOT_CONFIG, key=key)


def grafik_tren() -> go.Figure:
    fig = go.Figure()
    y_min, y_max = df_agg["Nilai"].min(), df_agg["Nilai"].max()
    pad = max((y_max - y_min) * 0.12, 0.5)

    if y_min < 0:
        fig.add_hrect(y0=y_min - pad, y1=0, fillcolor="rgba(139,38,29,0.045)", line_width=0, layer="below")
        fig.add_annotation(
            xref="paper", x=1, y=y_min - pad * 0.4, text="zona kontraksi", showarrow=False,
            xanchor="right", font=dict(size=11, color=TEXT_MUTED),
        )

    for kat in urutan_kat:
        d = df_agg[df_agg["Kategori"] == kat]
        warna = warna_kat[kat]
        fig.add_trace(
            go.Scatter(
                x=d["Tahun"], y=d["Nilai"], name=kat,
                mode="lines+markers+text" if tampil_label else "lines+markers",
                line=dict(color=warna, width=3),
                marker=dict(size=9, color=warna, line=dict(color="white", width=2)),
                text=[f"{v:.1f}" for v in d["Nilai"]],
                textposition="top center",
                textfont=dict(size=11, color=TEXT_DARK),
                hovertemplate="%{y:.2f}" + SATUAN + "<extra>" + kat + "</extra>",
            )
        )

    fig.add_annotation(
        x=b_max["Tahun"], y=b_max["Nilai"], text=f"Puncak {b_max['Nilai']:.2f}{SATUAN}",
        showarrow=True, arrowhead=0, arrowcolor=TEXT_MUTED, ax=0, ay=-38,
        font=dict(size=11, color=TEXT_DARK), bgcolor="white", bordercolor=BORDER_COLOR, borderpad=4,
    )

    tema(fig)
    fig.update_xaxes(dtick=1)
    fig.update_yaxes(title_text=LABEL_NILAI, ticksuffix=SATUAN, range=[min(y_min - pad, -pad * 0.2), y_max + pad * 1.6])
    return fig


def grafik_batang() -> go.Figure:
    fig = go.Figure()
    for kat in urutan_kat:
        d = df_agg[df_agg["Kategori"] == kat]
        fig.add_trace(
            go.Bar(
                x=d["Tahun"], y=d["Nilai"], name=kat, marker_color=warna_kat[kat],
                text=[f"{v:.1f}" for v in d["Nilai"]] if tampil_label else None,
                textposition="outside", cliponaxis=False,
                hovertemplate="%{y:.2f}" + SATUAN + "<extra>" + kat + "</extra>",
            )
        )
    tema(fig)
    fig.update_layout(barmode="group", bargap=0.28, bargroupgap=0.06)
    fig.update_xaxes(dtick=1)
    fig.update_yaxes(title_text=LABEL_NILAI, ticksuffix=SATUAN)
    return fig


def grafik_heatmap(mode: str, kat_pilih: str | None) -> go.Figure:
    if mode == "Kategori × Tahun":
        pv = df_agg.pivot(index="Kategori", columns="Tahun", values="Nilai").reindex(urutan_kat)
        judul_y = None
    else:
        sub = df_f[df_f["Kategori"] == kat_pilih]
        pv = sub.pivot_table(index="Triwulan", columns="Tahun", values="Nilai", aggfunc="mean")
        pv = pv.reindex(sorted(pv.index, key=urut_triwulan))
        judul_y = "Triwulan"

    batas = max(abs(pv.min().min()), abs(pv.max().max()))
    fig = go.Figure(
        go.Heatmap(
            z=pv.values,
            x=[str(c) for c in pv.columns],
            y=[str(i) for i in pv.index],
            zmid=0, zmin=-batas, zmax=batas,
            colorscale=[[0, "#B3261E"], [0.5, "#F8F3EA"], [1, "#2E7D5B"]],
            xgap=3, ygap=3,
            text=[[("" if pd.isna(v) else f"{v:.1f}") for v in row] for row in pv.values],
            texttemplate="%{text}",
            textfont=dict(size=12),
            hovertemplate="%{y} · %{x}<br><b>%{z:.2f}" + SATUAN + "</b><extra></extra>",
            colorbar=dict(thickness=12, outlinewidth=0, ticksuffix=SATUAN, tickfont=dict(color=TEXT_MUTED)),
        )
    )
    tema(fig, tinggi=max(300, 70 * len(pv.index) + 120), hover="closest")
    fig.update_xaxes(type="category", showline=False)
    fig.update_yaxes(type="category", autorange="reversed", showgrid=False, zeroline=False, title_text=judul_y)
    return fig


def grafik_ranking() -> go.Figure:
    r = df_agg.groupby("Kategori")["Nilai"].mean().sort_values()
    fig = go.Figure(
        go.Bar(
            x=r.values, y=r.index, orientation="h",
            marker_color=[warna_kat[k] for k in r.index],
            text=[f"{v:.2f}{SATUAN}" for v in r.values], textposition="outside", cliponaxis=False,
            textfont=dict(color=TEXT_DARK, size=12),
            hovertemplate="%{x:.2f}" + SATUAN + "<extra>%{y}</extra>",
        )
    )
    tema(fig, tinggi=max(300, 60 * len(r) + 120), hover="closest")
    fig.update_layout(margin=dict(l=8, r=60, t=10, b=8), bargap=0.45)
    fig.update_xaxes(title_text="Rata-rata " + LABEL_NILAI, ticksuffix=SATUAN, showgrid=True, gridcolor=GRID_COLOR, zeroline=True)
    fig.update_yaxes(showgrid=False, zeroline=False)
    return fig


def grafik_sebaran() -> go.Figure:
    fig = go.Figure()
    for kat in urutan_kat:
        d = df_f[df_f["Kategori"] == kat]
        fig.add_trace(
            go.Box(
                y=d["Nilai"], name=kat, marker_color=warna_kat[kat], line=dict(width=2),
                boxmean=True, boxpoints="outliers", showlegend=False,
                hovertemplate="%{y:.2f}" + SATUAN + "<extra>" + kat + "</extra>",
            )
        )
    tema(fig, tinggi=max(300, 60 * len(urutan_kat) + 120), hover="closest")
    fig.update_layout(margin=dict(l=8, r=8, t=10, b=8))
    fig.update_xaxes(tickfont=dict(size=11, color=TEXT_DARK))
    fig.update_yaxes(title_text=LABEL_NILAI, ticksuffix=SATUAN)
    return fig


# ============================================================
# GRAFIK (TAB)
# ============================================================

html_block('<div class="section-heading">Visualisasi Pertumbuhan Ekonomi</div>')
html_block(
    '<div class="section-desc">Pilih tab untuk melihat data dari sudut pandang berbeda. '
    "Arahkan kursor ke grafik untuk melihat nilai detail.</div>"
)

with st.container(key="chart_card"):
    tab_tren, tab_banding, tab_heat, tab_rank, tab_data = st.tabs(
        ["📈 Tren Tahunan", "📊 Perbandingan", "🔥 Heatmap", "🏆 Ranking & Sebaran", "🗒️ Tabel Data"]
    )

    with tab_tren:
        html_block(
            '<div class="chart-caption">Rata-rata pertumbuhan per tahun untuk tiap kategori. '
            "Area merah muda menandai kontraksi (nilai di bawah nol).</div>"
        )
        tampilkan(grafik_tren(), "g_tren")

    with tab_banding:
        html_block('<div class="chart-caption">Perbandingan langsung antar kategori pada tiap tahun.</div>')
        tampilkan(grafik_batang(), "g_batang")

    with tab_heat:
        opsi_mode = ["Kategori × Tahun"] + (["Triwulan × Tahun"] if triwulan_col else [])
        mode = st.radio("Tampilan heatmap", opsi_mode, horizontal=True)
        kat_pilih = None
        if mode == "Triwulan × Tahun":
            kat_pilih = st.selectbox("Kategori", urutan_kat)
        html_block(
            '<div class="chart-caption">Hijau = pertumbuhan positif, merah = kontraksi. '
            "Semakin pekat warna, semakin besar nilainya.</div>"
        )
        tampilkan(grafik_heatmap(mode, kat_pilih), "g_heat")

    with tab_rank:
        kiri, kanan = st.columns(2, gap="large")
        with kiri:
            html_block('<div class="filter-title">Rata-rata per kategori</div>')
            tampilkan(grafik_ranking(), "g_rank")
        with kanan:
            html_block('<div class="filter-title">Sebaran nilai (box plot)</div>')
            tampilkan(grafik_sebaran(), "g_box")
        html_block(
            '<div class="chart-caption">Box plot menunjukkan rentang nilai; garis putus-putus adalah rata-rata '
            "dan titik di luar kotak adalah nilai ekstrem.</div>"
        )

    with tab_data:
        ringkas = (
            df_agg.groupby("Kategori")["Nilai"]
            .agg(Rata_rata="mean", Minimum="min", Maksimum="max", Simpangan_baku="std")
            .round(2)
            .reindex(urutan_kat)
        )
        ringkas.columns = [c.replace("_", " ") for c in ringkas.columns]
        st.markdown("**Ringkasan statistik per kategori**")
        st.dataframe(ringkas)

        pivot_tabel = df_agg.pivot(index="Tahun", columns="Kategori", values="Nilai")[urutan_kat]
        st.markdown("**Rata-rata tahunan**")
        st.dataframe(pivot_tabel.style.format("{:.2f}"))

        st.download_button(
            "⬇️ Unduh data terfilter (CSV)",
            data=df_f.to_csv(index=False).encode("utf-8"),
            file_name="pertumbuhan_ekonomi_aceh_terfilter.csv",
            mime="text/csv",
        )


# ============================================================
# FOOTER
# ============================================================

html_block(
    """
    <div class="footer">
      ECONOMIC DATA INSIGHT<br>Economic Visualization · Aceh
    </div>
    """
)