import base64
import io
import re
from html import escape
from pathlib import Path
from urllib.parse import quote

import pandas as pd
import streamlit as st

# ==================================================
# 1. PENGATURAN FILE
# ==================================================
BASE_DIR = Path(__file__).resolve().parent
NAMA_SCRIPT = Path(__file__).name
NAMA_FILE = "sumber-pertumbuhan-ekonomi-y-on-y-menurut-pengeluaran.csv"
FILE_PATH = BASE_DIR / NAMA_FILE
IMAGE_URL = "https://upload.wikimedia.org/wikipedia/commons/e/ed/Masjid_Baiturrahman_Banda_Aceh.jpg"

# Sumber data (bisa diklik)
SUMBER_URL = "https://data.acehprov.go.id/dataset/b85947ce-dd86-44a6-99a3-ad2465dfd93f/resource/3fdc7a82-c522-4402-844c-f11895090ac0"
SUMBER_NAMA = "Portal Data Aceh (data.acehprov.go.id)"


def commons(nama_file):
    return "https://commons.wikimedia.org/wiki/Special:FilePath/" + quote(nama_file.replace(" ", "_")) + "?width=1400"


# Foto cadangan (Wikimedia Commons). Foto di folder "foto/" akan DIPAKAI LEBIH DULU.
FOTO_DEFAULT = [
    ("Masjid Raya Baiturrahman, Banda Aceh", IMAGE_URL),
    ("Masjid Raya Baiturrahman", commons("Banda Aceh's Grand Mosque, Indonesia.jpg")),
    ("Pelabuhan Balohan, Pulau Weh, Sabang", commons("Balohan Sea Port from the hill of east side of Weh Island, Sabang. Aceh.jpg")),
    ("Sekitar Banda Aceh", commons("Banda Aceh environs (8217741480).jpg")),
]


# ==================================================
# 2. CSS (warna: marun, emas, krem)
# ==================================================
CSS = """
.hero,.summary-card,.section-title,.section-description,.modern-table,.bar-box,.footer{font-family:"Segoe UI",Arial,sans-serif !important}
@keyframes zoom{from{transform:scale(1)}to{transform:scale(1.12)}}
@keyframes grow{from{width:0}}

.hero{position:relative;min-height:350px;padding:42px;border-radius:22px;overflow:hidden;background:#4B0F22;display:flex;align-items:center;margin-bottom:26px;box-shadow:0 14px 34px rgba(75,15,34,.28)}
.hero::before{content:"";position:absolute;inset:0;z-index:1;background:linear-gradient(90deg,rgba(75,15,34,.93),rgba(75,15,34,.62),rgba(75,15,34,.08))}
.slides{position:absolute;inset:0;z-index:0}
.slide{position:absolute;inset:0;opacity:0}
.ph{position:absolute;inset:0;background:center/cover no-repeat;animation:zoom 14s ease-in-out infinite alternate}
.ph-cap{position:absolute;right:22px;bottom:22px;padding:6px 14px;border-radius:999px;background:rgba(0,0,0,.42);color:#F5D68B;border:1px solid #D7B66E;font-size:13px;font-weight:600}
.hero::after{content:"";position:absolute;left:0;right:0;bottom:0;height:5px;background:linear-gradient(90deg,#B68A43,#F5D68B,#B68A43)}
.hero-content{position:relative;z-index:2;max-width:680px}
.hero-title{color:#fff;font-size:40px;font-weight:800;line-height:1.2;margin-bottom:14px}
.hero-subtitle{color:#FFF1E6;font-size:16px;line-height:1.7;margin-bottom:20px}
.chip{display:inline-block;margin:0 8px 8px 0;padding:6px 14px;border:1px solid #D7B66E;border-radius:999px;color:#F5D68B;background:rgba(0,0,0,.28);font-size:13px;font-weight:600}

.summary-card{position:relative;overflow:hidden;min-height:124px;padding:22px;border-radius:18px;border:1px solid #C9A45F;box-shadow:0 6px 16px rgba(70,25,38,.16);transition:transform .3s,box-shadow .3s}
.summary-card:hover{transform:translateY(-6px);box-shadow:0 16px 30px rgba(70,25,38,.30)}
.summary-card::after{content:"";position:absolute;top:0;left:-80%;width:50%;height:100%;background:linear-gradient(100deg,transparent,rgba(245,214,139,.28),transparent);transform:skewX(-20deg);transition:left .7s}
.summary-card:hover::after{left:130%}
.card-one{background:linear-gradient(135deg,#651B32,#842C48)}
.card-two{background:linear-gradient(135deg,#7A3048,#9A5261)}
.card-three{background:linear-gradient(135deg,#512333,#703044)}
.summary-icon{position:absolute;right:16px;bottom:4px;font-size:60px;opacity:.16}
.summary-label{color:#F5D68B;font-size:13px;font-weight:600;margin-bottom:10px;letter-spacing:.5px}
.summary-value{color:#fff;font-size:30px;font-weight:800;line-height:1.2}

.section-title{color:#651B32;font-size:23px;font-weight:800;margin:30px 0 5px;padding-left:14px;border-left:5px solid #B68A43}
.section-description{color:#78635B;font-size:14px;margin:0 0 14px 19px}

div[data-testid="stTextInput"] input,div[data-baseweb="select"]>div{border-radius:10px !important;min-height:45px}
div[data-testid="stTextInput"] input:focus{border-color:#B68A43 !important;box-shadow:0 0 0 2px rgba(182,138,67,.35) !important}
button[data-baseweb="tab"]{font-weight:700;color:#78635B}
button[data-baseweb="tab"][aria-selected="true"]{color:#651B32}
div[data-baseweb="tab-highlight"]{background:#B68A43 !important;height:3px}
div.stDownloadButton>button{background:#651B32;color:#F5D68B;border:1px solid #B68A43;border-radius:10px;padding:11px 20px;font-weight:700;transition:.2s}
div.stDownloadButton>button:hover{background:#842C48;color:#fff;border-color:#D7B66E}

.table-container{max-height:560px;overflow:auto;border-radius:14px;border:1px solid #DDCBB2;box-shadow:0 8px 22px rgba(70,25,38,.10);background:#FBF6EE}
.modern-table{width:100%;min-width:650px;border-collapse:collapse;font-size:14px}
.modern-table thead th{position:sticky;top:0;z-index:2;background:#651B32;color:#F5D68B;padding:16px 15px;text-align:left;font-weight:700;white-space:nowrap;border-bottom:3px solid #B68A43}
.modern-table tbody tr{background:#F1E6D6;transition:background .2s}
.modern-table tbody tr:nth-child(even){background:#E8D8C2}
.modern-table tbody tr:hover{background:#D9C19D}
.modern-table tbody td{color:#49303A;padding:14px 15px;border-bottom:1px solid #DDCBB2;white-space:nowrap}
.modern-table tbody td:first-child{border-left:4px solid #B68A43;font-weight:600}
.pill{display:inline-block;min-width:54px;text-align:center;padding:3px 12px;border-radius:999px;font-weight:700}
.pill.pos{background:rgba(182,138,67,.28);color:#6E4F14}
.pill.neg{background:rgba(101,27,50,.16);color:#651B32}
.pill.zero{background:rgba(73,48,58,.10);color:#78635B}

.bar-box{background:#FBF6EE;border:1px solid #DDCBB2;border-radius:16px;padding:20px 24px;box-shadow:0 8px 22px rgba(70,25,38,.10)}
.bar-row{display:grid;grid-template-columns:minmax(150px,280px) 1fr 64px;gap:14px;align-items:center;margin:12px 0;font-size:14px;color:#49303A}
.bar-track{height:14px;background:#E8D8C2;border-radius:99px;overflow:hidden}
.bar-fill{height:100%;border-radius:99px;background:linear-gradient(90deg,#651B32,#B68A43);animation:grow 1.1s ease both}
.bar-fill.neg{background:linear-gradient(90deg,#9A5261,#C9A45F)}
.bar-val{font-weight:800;text-align:right;color:#651B32}

.footer{text-align:center;color:#806B62;font-size:12px;margin-top:30px;padding:14px;border-top:1px solid #DDCBB2}

a.chip{text-decoration:none !important;color:#F5D68B !important;transition:background .2s,color .2s}
a.chip:hover{background:#F5D68B;color:#4B0F22 !important}
.source-box{margin:14px 0 4px;padding:12px 18px;border-radius:12px;background:#FBF6EE;border:1px solid #DDCBB2;border-left:5px solid #B68A43;color:#49303A;font-size:14px;font-family:"Segoe UI",Arial,sans-serif}
.source-box a,.footer a{color:#651B32 !important;font-weight:700;text-decoration:underline !important}
.source-box a:hover,.footer a:hover{color:#B68A43 !important}

@media(max-width:700px){.hero{padding:26px}.hero-title{font-size:28px}.bar-row{grid-template-columns:1fr}}
@media(prefers-reduced-motion:reduce){*{animation:none !important;transition:none !important}.slide:first-child{opacity:1}}
"""


def render_html(content):
    """Rapatkan HTML jadi satu baris supaya tidak dianggap blok kode oleh Streamlit."""
    st.markdown(" ".join(line.strip() for line in content.splitlines() if line.strip()),
                unsafe_allow_html=True)


# ==================================================
# 3. FUNGSI DATA
# ==================================================
@st.cache_data
def load_data(file_path):
    try:
        return pd.read_csv(file_path, sep=None, engine="python", dtype=str,
                           keep_default_na=False, encoding="utf-8-sig")
    except Exception:
        return pd.read_csv(file_path, dtype=str, keep_default_na=False, encoding="utf-8-sig")


def find_col(df, key):
    return next((c for c in df.columns if key in str(c).lower()), None)


def to_num(series):
    return pd.to_numeric(series.str.replace(",", ".", regex=False), errors="coerce")


def get_period(df):
    col = find_col(df, "tahun")
    if col is None:
        return "-"
    years = [int(m.group(0)) for v in df[col] if (m := re.search(r"(19|20)\d{2}", str(v)))]
    return f"{min(years)}–{max(years)}" if years else "-"


# ==================================================
# 4. FUNGSI TAMPILAN (HTML)
# ==================================================
def folder_sig():
    """Penanda isi folder foto/ supaya cache ikut diperbarui saat foto berubah."""
    folder = BASE_DIR / "foto"
    if not folder.exists():
        return ()
    return tuple((p.name, p.stat().st_mtime) for p in sorted(folder.iterdir()))


@st.cache_data
def foto_lokal(sig):
    """Baca foto dari folder foto/ (jpg, png, webp), kecilkan, lalu jadikan data URI.
    Argumen `sig` sengaja tanpa underscore agar ikut menjadi kunci cache."""
    from PIL import Image
    hasil = []
    folder = BASE_DIR / "foto"
    if not folder.exists():
        return hasil
    for p in sorted(folder.iterdir())[:12]:
        if p.suffix.lower() not in {".jpg", ".jpeg", ".png", ".webp"}:
            continue
        try:
            im = Image.open(p).convert("RGB")
            im.thumbnail((1400, 1400))
            buf = io.BytesIO()
            im.save(buf, "JPEG", quality=80)
            uri = "data:image/jpeg;base64," + base64.b64encode(buf.getvalue()).decode()
            hasil.append((p.stem.replace("_", " ").replace("-", " ").title(), uri))
        except Exception:
            continue
    return hasil


def hero_html(periode):
    fotos = foto_lokal(folder_sig()) or FOTO_DEFAULT
    n, dur = len(fotos), 6
    if n > 1:
        a = 100 / n
        anim = (f"@keyframes fade{{0%{{opacity:0}}{a * .12:.2f}%{{opacity:1}}{a:.2f}%{{opacity:1}}"
                f"{a * 1.12:.2f}%{{opacity:0}}100%{{opacity:0}}}}.slide{{animation:fade {n * dur}s infinite backwards}}")
    else:
        anim = ".slide{opacity:1}"
    slides = "".join(
        f'<div class="slide" style="animation-delay:{i * dur}s"><div class="ph" style="background-image:url({u})"></div>'
        f'<div class="ph-cap">📍 {escape(c)}</div></div>'
        for i, (c, u) in enumerate(fotos)
    )
    return f"""
    <style>{anim}</style>
    <div class="hero"><div class="slides">{slides}</div><div class="hero-content">
      <div class="hero-title">Data Pertumbuhan Ekonomi Aceh</div>
      <div class="hero-subtitle">Informasi pertumbuhan ekonomi berdasarkan komponen pengeluaran, termasuk Migas dan Non-Migas.</div>
      <span class="chip">📍 Provinsi Aceh</span><span class="chip">🗓 {escape(periode)}</span>
      <a class="chip" href="{escape(SUMBER_URL)}" target="_blank" rel="noopener noreferrer" title="Buka sumber data">📚 Sumber: Portal Data Aceh ↗</a>
    </div></div>"""


def card_html(css_class, label, value, icon):
    return f"""<div class="summary-card {css_class}"><div class="summary-icon">{icon}</div>
    <div class="summary-label">{label}</div><div class="summary-value">{escape(str(value))}</div></div>"""


def table_html(df):
    val = find_col(df, "jumlah")

    def cell(col, v):
        t = escape(str(v))
        if col == val:
            try:
                x = float(str(v).replace(",", "."))
            except ValueError:
                return f"<td>{t}</td>"
            kind = "pos" if x > 0 else "neg" if x < 0 else "zero"
            return f'<td><span class="pill {kind}">{t}</span></td>'
        return f"<td>{t}</td>"

    head = "".join(f"<th>{escape(str(c))}</th>" for c in df.columns)
    rows = "".join("<tr>" + "".join(cell(c, v) for c, v in r.items()) + "</tr>" for _, r in df.iterrows())
    return f'<div class="table-container"><table class="modern-table"><thead><tr>{head}</tr></thead><tbody>{rows}</tbody></table></div>'


def bars_html(df):
    kat, val = find_col(df, "kategori"), find_col(df, "jumlah")
    if not kat or not val:
        return ""
    d = (df.assign(_v=to_num(df[val])).dropna(subset=["_v"])
           .groupby(kat)["_v"].mean().sort_values(ascending=False))
    if d.empty:
        return ""
    top = max(d.abs().max(), 1e-9)
    rows = "".join(
        f'<div class="bar-row"><div>{escape(str(k))}</div><div class="bar-track">'
        f'<div class="bar-fill{" neg" if v < 0 else ""}" style="width:{max(abs(v) / top * 100, 2):.1f}%"></div></div>'
        f'<div class="bar-val">{v:.2f}</div></div>'
        for k, v in d.items()
    )
    return f'<div class="bar-box">{rows}</div>'


# ==================================================
# 5. HALAMAN UTAMA
# ==================================================
def run():
    render_html(f"<style>{CSS}</style>")

    if not FILE_PATH.exists():
        st.error(f"File CSV tidak ditemukan: {NAMA_FILE}. Pastikan CSV satu folder dengan {NAMA_SCRIPT}.")
        return
    try:
        df = load_data(str(FILE_PATH))
    except Exception as error:
        st.error(f"Gagal membaca file CSV: {error}")
        return
    if df.empty:
        st.warning("File CSV belum memiliki data.")
        return

    periode = get_period(df)
    render_html(hero_html(periode))

    c1, c2, c3 = st.columns(3, gap="medium")
    c1.markdown(card_html("card-one", "TOTAL DATA", f"{len(df):,}", "🗂"), unsafe_allow_html=True)
    c2.markdown(card_html("card-two", "PERIODE DATA", periode, "🗓"), unsafe_allow_html=True)
    c3.markdown(card_html("card-three", "JUMLAH KOLOM", len(df.columns), "🧱"), unsafe_allow_html=True)

    render_html("""<div class="section-title">Database Pertumbuhan Ekonomi</div>
    <div class="section-description">Saring berdasarkan tahun dan triwulan, atau cari kata kunci di semua kolom.</div>""")

    f1, f2, f3 = st.columns([1, 1, 2])
    col_th, col_tw = find_col(df, "tahun"), find_col(df, "triwulan")
    opsi_th = sorted(v for v in df[col_th].unique() if v.strip()) if col_th else []
    opsi_tw = [v for v in dict.fromkeys(df[col_tw]) if v.strip()] if col_tw else []
    pilih_th = f1.selectbox("Tahun", ["Semua"] + opsi_th) if col_th else "Semua"
    pilih_tw = f2.selectbox("Triwulan", ["Semua"] + opsi_tw) if col_tw else "Semua"
    keyword = f3.text_input("Cari data", placeholder="Ketik kata kunci yang ingin dicari...")

    hasil = df
    if col_th and pilih_th != "Semua":
        hasil = hasil[hasil[col_th] == pilih_th]
    if col_tw and pilih_tw != "Semua":
        hasil = hasil[hasil[col_tw] == pilih_tw]
    if keyword.strip():
        mask = hasil.apply(lambda c: c.str.contains(keyword, case=False, na=False, regex=False)).any(axis=1)
        hasil = hasil[mask]

    st.caption(f"Menampilkan {len(hasil):,} dari {len(df):,} baris data.")

    render_html(
        f'<div class="source-box">📚 <b>Sumber data:</b> '
        f'<a href="{escape(SUMBER_URL)}" target="_blank" rel="noopener noreferrer">{escape(SUMBER_NAMA)} ↗</a></div>'
    )

    tab_tabel, tab_ringkas, tab_unduh = st.tabs(["📋 Tabel Data", "📊 Ringkasan Kategori", "⬇ Unduh"])

    with tab_tabel:
        if hasil.empty:
            st.warning("Data yang dicari tidak ditemukan. Coba ubah filter atau kata kunci.")
        else:
            p1, p2 = st.columns(2)
            per = p1.selectbox("Baris per halaman", [10, 25, 50, 100], index=1)
            total_hal = max(1, -(-len(hasil) // per))
            hal = p2.number_input("Halaman", min_value=1, max_value=total_hal, value=1,
                                  key=f"hal_{pilih_th}_{pilih_tw}_{keyword}_{per}")
            awal = (hal - 1) * per
            render_html(table_html(hasil.iloc[awal:awal + per]))
            st.caption(f"Halaman {hal} dari {total_hal}.")

    with tab_ringkas:
        render_html("""<div class="section-title">Rata-rata per Kategori Pengeluaran</div>
        <div class="section-description">Dihitung dari data yang sedang ditampilkan. Batang emas-marun untuk nilai positif, batang lebih terang untuk nilai negatif.</div>""")
        bars = bars_html(hasil)
        if bars:
            render_html(bars)
        else:
            st.info("Ringkasan belum bisa dibuat untuk data ini.")

    with tab_unduh:
        st.download_button("⬇ Unduh data yang ditampilkan (CSV)",
                           hasil.to_csv(index=False).encode("utf-8-sig"),
                           file_name="data_terfilter.csv", mime="text/csv", use_container_width=True)
        st.download_button("⬇ Unduh seluruh data asli (CSV)", FILE_PATH.read_bytes(),
                           file_name=NAMA_FILE, mime="text/csv", use_container_width=True)

    render_html(
        f'<div class="footer">DATA PERTUMBUHAN EKONOMI ACEH<br>Sumber: '
        f'<a href="{escape(SUMBER_URL)}" target="_blank" rel="noopener noreferrer">{escape(SUMBER_NAMA)}</a></div>'
    )


run()