import base64
import io
import re
import urllib.parse
from pathlib import Path

import streamlit as st
from PIL import Image, ImageOps

st.set_page_config(
    page_title="Home | Pertumbuhan Ekonomi Aceh",
    page_icon="📈",
    layout="wide"
)

# ==============================
# PENGATURAN (edit di sini)
# ==============================

PERIODE = "2011–2023"      # sesuaikan dengan data
SUMBER = "BPS Aceh"        # sesuaikan dengan sumber data

# Taruh foto Aceh (jpg/png/webp) di folder "foto_aceh" di samping file ini.
# Nama file jadi keterangan foto, contoh: "01_Masjid_Raya_Baiturrahman.jpg"
FOTO_DIR_NAME = "foto_aceh"

# Opsional: kredit foto yang tampil di footer, contoh: "Foto: Unsplash / Wikimedia Commons"
KREDIT_FOTO = ""

DETIK_PER_FOTO = 6

try:
    BASE = Path(__file__).resolve().parent
except NameError:
    BASE = Path.cwd()

FOTO_DIR = BASE / FOTO_DIR_NAME
if not FOTO_DIR.exists() and (Path.cwd() / FOTO_DIR_NAME).exists():
    FOTO_DIR = Path.cwd() / FOTO_DIR_NAME

# ==============================
# MEMUAT FOTO
# ==============================

EXTS = {".jpg", ".jpeg", ".png", ".webp"}


def _signature():
    if not FOTO_DIR.exists():
        return ()
    files = [p for p in sorted(FOTO_DIR.iterdir()) if p.suffix.lower() in EXTS]
    return tuple((p.name, p.stat().st_mtime) for p in files)


@st.cache_data(show_spinner=False)
def load_photos(signature):
    photos = []
    for name, _ in signature:
        try:
            img = ImageOps.exif_transpose(Image.open(FOTO_DIR / name)).convert("RGB")
        except Exception:
            continue

        def enc(max_side, quality):
            im = img.copy()
            im.thumbnail((max_side, max_side))
            buf = io.BytesIO()
            im.save(buf, "JPEG", quality=quality, optimize=True)
            return "data:image/jpeg;base64," + base64.b64encode(buf.getvalue()).decode()

        cap = re.sub(r"^\d+[_\- ]*", "", Path(name).stem)
        cap = cap.replace("_", " ").replace("-", " ").strip()
        photos.append({"big": enc(1600, 78), "small": enc(800, 75), "cap": cap})
    return photos


PHOTOS = load_photos(_signature())

# ==============================
# ILUSTRASI CADANGAN (dipakai bila belum ada foto)
# ==============================

def _dome(cx, r, body, base=320):
    top = base - body
    return (
        f'<rect x="{cx - r}" y="{top}" width="{2 * r}" height="{body}"/>'
        f'<path d="M{cx - r},{top} A{r},{r} 0 0 1 {cx + r},{top} Z"/>'
        f'<rect x="{cx - 3}" y="{top - r - 26}" width="6" height="28"/>'
    )


def _minaret(x, h, base=320):
    top = base - h
    return (
        f'<rect x="{x - 11}" y="{top}" width="22" height="{h}"/>'
        f'<rect x="{x - 16}" y="{top + 30}" width="32" height="8"/>'
        f'<path d="M{x - 16},{top} A16,16 0 0 1 {x + 16},{top} Z"/>'
        f'<rect x="{x - 2}" y="{top - 34}" width="4" height="20"/>'
    )


def mosque_svg(color):
    parts = [
        '<rect x="90" y="280" width="1020" height="40"/>',
        _dome(600, 95, 80),
        _dome(425, 62, 60), _dome(775, 62, 60),
        _dome(285, 46, 48), _dome(915, 46, 48),
        _minaret(150, 210), _minaret(1050, 210),
        _minaret(215, 150), _minaret(985, 150),
    ]
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 340" '
            f'fill="{color}">' + "".join(parts) + "</svg>")


def pattern_svg(color):
    return ('<svg xmlns="http://www.w3.org/2000/svg" width="56" height="56">'
            f'<path d="M28 4 L52 28 L28 52 L4 28 Z" fill="none" stroke="{color}" stroke-width="1.5"/>'
            f'<path d="M28 16 L40 28 L28 40 L16 28 Z" fill="{color}"/></svg>')


def data_uri(svg):
    return "url(\"data:image/svg+xml;utf8," + urllib.parse.quote(svg) + "\")"


SIL_GOLD = data_uri(mosque_svg("rgba(224,165,38,0.30)"))
SIL_GOLD_SOFT = data_uri(mosque_svg("rgba(224,165,38,0.38)"))
PATTERN = data_uri(pattern_svg("rgba(224,165,38,0.13)"))

# ==============================
# CUSTOM CSS
# ==============================

CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;700;800&display=swap');

html, body, [class*="css"], .stApp { font-family: 'Plus Jakarta Sans', sans-serif; }
.stApp { background-color: #f5f4f2; }
.block-container { padding-top: 1.5rem; padding-bottom: 2rem; max-width: 1250px; }

/* ---------- HERO ---------- */
.hero {
    position: relative;
    min-height: 480px;
    border-radius: 22px;
    overflow: hidden;
    color: white;
    background-color: #2b0a0d;
}
.hero .slides, .hero .hero-overlay { position: absolute; inset: 0; }
.hero .hero-overlay {
    background:
        linear-gradient(100deg, rgba(43,10,13,0.93) 0%, rgba(43,10,13,0.72) 40%, rgba(43,10,13,0.08) 100%),
        linear-gradient(0deg, rgba(43,10,13,0.55) 0%, rgba(43,10,13,0) 35%);
}
.hero .hero-content {
    position: relative;
    z-index: 2;
    min-height: 480px;
    padding: 70px 56px 120px 56px;
    display: flex;
    flex-direction: column;
    justify-content: center;
    box-sizing: border-box;
}
.hero .tag {
    display: inline-block;
    align-self: flex-start;
    background: rgba(224,165,38,0.16);
    border: 1px solid rgba(224,165,38,0.7);
    color: #f6d083;
    padding: 6px 14px;
    border-radius: 999px;
    font-size: 14px;
    font-weight: 700;
    margin-bottom: 18px;
}
.hero h1 {
    color: white;
    font-size: 48px;
    line-height: 1.12;
    font-weight: 800;
    max-width: 640px;
    margin: 0 0 16px 0;
    padding: 0;
    text-shadow: 0 2px 18px rgba(0,0,0,0.35);
}
.hero p.lead {
    color: #f6e6e6;
    font-size: 18px;
    line-height: 1.6;
    max-width: 540px;
    margin: 0;
}
.hero .slide {
    position: absolute;
    inset: 0;
    background-size: cover;
    background-position: center;
    opacity: 0;
}
.hero .slide.only { opacity: 1; }
.hero .slidecap {
    position: absolute;
    z-index: 3;
    top: 22px;
    right: 24px;
    background: rgba(43,10,13,0.62);
    border: 1px solid rgba(224,165,38,0.6);
    color: #fbe3a6;
    padding: 7px 14px;
    border-radius: 999px;
    font-size: 14px;
    font-weight: 700;
    opacity: 0;
}
.hero .slidecap.only { opacity: 1; }

/* ---------- KARTU STATISTIK ---------- */
.stat-row {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 18px;
    margin: -66px 36px 10px 36px;
    position: relative;
    z-index: 5;
}
.stat-card {
    background: white;
    border-radius: 16px;
    padding: 22px 24px;
    border: 1px solid #e6dede;
    border-left: 6px solid #e0a526;
    box-shadow: 0 10px 28px rgba(43,10,13,0.16);
}
.stat-card .big { color: #2b0a0d; font-size: 26px; font-weight: 800; margin-bottom: 4px; }
.stat-card .small { color: #6a5757; font-size: 14.5px; line-height: 1.5; }

/* ---------- JUDUL & TEKS ---------- */
.section-title { color: #2b0a0d; font-size: 28px; font-weight: 800; margin: 28px 0 10px 0; }
.body-text { color: #4a3b3b; font-size: 16.5px; line-height: 1.75; max-width: 680px; }

/* ---------- PANEL SAMPING ---------- */
.photo {
    min-height: 400px;
    border-radius: 20px;
    position: relative;
    overflow: hidden;
    background-color: #14513a;
    background-size: cover;
    background-position: center;
}
.photo .cap {
    position: absolute;
    left: 0; right: 0; bottom: 0;
    padding: 40px 20px 16px 20px;
    color: white;
    font-size: 14px;
    font-weight: 700;
    background: linear-gradient(0deg, rgba(43,10,13,0.9), rgba(43,10,13,0));
}

/* ---------- GALERI ---------- */
.gallery { display: grid; gap: 16px; margin-bottom: 8px; }
.tile {
    position: relative;
    height: 240px;
    border-radius: 18px;
    overflow: hidden;
    background-size: cover;
    background-position: center;
    background-color: #5c1216;
    box-shadow: 0 6px 18px rgba(43,10,13,0.14);
    transition: transform 0.35s ease;
}
.tile:hover { transform: translateY(-5px); }
.tile .cap {
    position: absolute;
    left: 0; right: 0; bottom: 0;
    padding: 36px 16px 12px 16px;
    color: white;
    font-weight: 700;
    font-size: 15px;
    background: linear-gradient(0deg, rgba(43,10,13,0.9), rgba(43,10,13,0));
}

/* ---------- YANG DIBANDINGKAN ---------- */
.compare-strip {
    border-radius: 22px;
    padding: 34px 30px 30px 30px;
    margin-top: 10px;
    background-color: #2b0a0d;
}
.compare-strip .section-title { color: white; margin-top: 0; }
.compare-card {
    background: rgba(255,255,255,0.09);
    border: 1px solid rgba(224,165,38,0.45);
    padding: 22px 12px;
    border-radius: 16px;
    text-align: center;
}
.compare-card .icon { font-size: 40px; line-height: 1.2; }
.compare-card p { color: white; font-weight: 700; font-size: 17px; margin: 6px 0 0 0; }

/* ---------- TUJUAN ---------- */
.goal-card {
    background: white;
    padding: 26px 28px;
    border-radius: 16px;
    border: 1px solid #e6dede;
    border-top: 6px solid #9c1c1c;
    min-height: 150px;
    box-shadow: 0 4px 16px rgba(43,10,13,0.07);
}
.goal-card h3 { color: #2b0a0d; font-size: 20px; margin: 0 0 8px 0; padding: 0; }
.goal-card p { color: #6a5757; font-size: 15.5px; line-height: 1.6; margin: 0; }

/* ---------- FOOTER ---------- */
.footer {
    border-top: 1px solid #ddd0d0;
    padding: 18px 0 0 0;
    color: #6a5757;
    text-align: center;
    margin-top: 36px;
    font-size: 14px;
}

@media (max-width: 800px) {
    .hero .hero-content { padding: 70px 24px 110px 24px; }
    .hero h1 { font-size: 32px; }
    .stat-row { grid-template-columns: 1fr; margin: -60px 12px 10px 12px; }
    .gallery { grid-template-columns: 1fr !important; }
}
@media (prefers-reduced-motion: reduce) {
    .hero .slide, .hero .slidecap { animation: none !important; }
    .hero .slide:first-child, .hero .slidecap:first-of-type { opacity: 1; }
}
</style>
"""

st.markdown(CSS, unsafe_allow_html=True)

# ==============================
# LATAR HERO: slideshow foto Aceh (atau ilustrasi cadangan)
# ==============================

n = len(PHOTOS)

if n == 0:
    st.markdown(f"""
<style>
.hero {{
    background-image: {SIL_GOLD}, {PATTERN}, linear-gradient(105deg, #2b0a0d 0%, #5c1216 55%, #8c1a1c 100%);
    background-size: 62% auto, 56px 56px, cover;
    background-position: right bottom, 0 0, center;
    background-repeat: no-repeat, repeat, no-repeat;
}}
.hero .hero-overlay {{ display: none; }}
.photo {{
    background-image: {SIL_GOLD_SOFT}, {PATTERN}, linear-gradient(160deg, #14513a, #0b2e21);
    background-size: 92% auto, 56px 56px, cover;
    background-position: center 78%, 0 0, center;
    background-repeat: no-repeat, repeat, no-repeat;
}}
.compare-strip {{ background-image: {PATTERN}; background-size: 56px 56px; }}
</style>
""", unsafe_allow_html=True)
    slides_html = ""
else:
    total = n * DETIK_PER_FOTO
    vis = 100 / n
    fade = min(6.0, vis / 3)
    css = [
        f"@keyframes aceh-fade {{0%{{opacity:0}} {fade:.2f}%{{opacity:1}} {vis:.2f}%{{opacity:1}} "
        f"{vis + fade:.2f}%{{opacity:0}} 100%{{opacity:0}}}}",
        f"@keyframes aceh-zoom {{0%{{transform:scale(1)}} {vis + fade:.2f}%{{transform:scale(1.09)}} "
        f"100%{{transform:scale(1.09)}}}}",
    ]
    slides = []
    for i, p in enumerate(PHOTOS):
        css.append(f'.hero .slide.s{i}{{background-image:url("{p["big"]}");}}')
        if n > 1:
            delay = i * DETIK_PER_FOTO
            css.append(
                f".hero .slide.s{i}, .hero .slidecap.c{i}{{animation-duration:{total}s;"
                f"animation-iteration-count:infinite;animation-delay:{delay}s;"
                f"animation-timing-function:linear;}}"
            )
            css.append(f".hero .slide.s{i}{{animation-name:aceh-fade,aceh-zoom;}}")
            css.append(f".hero .slidecap.c{i}{{animation-name:aceh-fade;}}")
        slides.append(
            f'<div class="slide s{i}{" only" if n == 1 else ""}"></div>'
            f'<div class="slidecap c{i}{" only" if n == 1 else ""}">📍 {p["cap"]}</div>'
        )
    st.markdown("<style>" + "".join(css) + "</style>", unsafe_allow_html=True)
    slides_html = "".join(slides)

# ==============================
# HERO SECTION
# ==============================

st.markdown(
    f'<div class="hero"><div class="slides">{slides_html}</div><div class="hero-overlay"></div>'
    f'<div class="hero-content">'
    f'<span class="tag">📈 Dashboard riset ekonomi</span>'
    f'<h1>Pertumbuhan Ekonomi Aceh dengan dan tanpa Migas, {PERIODE}</h1>'
    f'<p class="lead">Bandingkan laju pertumbuhan ekonomi Aceh secara keseluruhan '
    f'dengan pertumbuhan sektor non migas lewat data dan grafik interaktif.</p>'
    f'</div></div>'
    f'<div class="stat-row">'
    f'<div class="stat-card"><div class="big">📍 Aceh</div><div class="small">Wilayah yang dianalisis.</div></div>'
    f'<div class="stat-card"><div class="big">📅 {PERIODE}</div><div class="small">Periode pengamatan pertumbuhan ekonomi.</div></div>'
    f'<div class="stat-card"><div class="big">📚 {SUMBER}</div><div class="small">Sumber data penelitian.</div></div>'
    f'</div>',
    unsafe_allow_html=True,
)

if n == 0:
    st.info(
        f"📷 Belum ada foto. Taruh foto Aceh (jpg/png/webp) di folder "
        f"`{FOTO_DIR_NAME}` di samping file ini, lalu muat ulang halaman."
    )

# ==============================
# WELCOME + LATAR BELAKANG
# ==============================

st.markdown("<br>", unsafe_allow_html=True)

col1, col2 = st.columns([1.15, 1], gap="large")

with col1:
    st.markdown('<div class="section-title">👋 Selamat datang</div>', unsafe_allow_html=True)
    st.markdown("""
<p class="body-text">
Dashboard ini menyajikan perbandingan pertumbuhan ekonomi Aceh
secara keseluruhan dengan pertumbuhan ekonomi tanpa sektor migas.
Lewat data dan visualisasi, Anda dapat melihat seberapa besar
pengaruh migas terhadap laju ekonomi Aceh.
</p>
""", unsafe_allow_html=True)

    st.markdown('<div class="section-title">📖 Latar belakang</div>', unsafe_allow_html=True)
    st.markdown(f"""
<p class="body-text">
Perekonomian Aceh pernah banyak bergantung pada sektor minyak dan gas
bumi, sehingga angka pertumbuhan keseluruhan bisa berbeda dengan
pertumbuhan sektor lainnya. Membandingkan keduanya membantu menilai
kekuatan ekonomi Aceh di luar migas.
<br><br>
Penelitian ini membandingkan pertumbuhan ekonomi Aceh dan pertumbuhan
ekonomi non migas selama periode {PERIODE}.
</p>
""", unsafe_allow_html=True)

with col2:
    if n:
        side = PHOTOS[1 % n]
        st.markdown(
            f'<div class="photo" style="background-image:url(\'{side["small"]}\');">'
            f'<div class="cap">📍 {side["cap"]}</div></div>',
            unsafe_allow_html=True,
        )
    else:
        st.markdown(
            '<div class="photo"><div class="cap">Siluet Masjid Raya Baiturrahman, ikon Banda Aceh</div></div>',
            unsafe_allow_html=True,
        )

# ==============================
# GALERI ACEH
# ==============================

if n >= 3:
    shown = PHOTOS[: min(6, n - (n % 3 if n > 3 else 0))]
    cols_n = 3
    tiles = "".join(
        f'<div class="tile" style="background-image:url(\'{p["small"]}\');">'
        f'<div class="cap">{p["cap"]}</div></div>'
        for p in shown
    )
    st.markdown('<div class="section-title">🌴 Menjelajah Aceh</div>', unsafe_allow_html=True)
    st.markdown(
        f'<div class="gallery" style="grid-template-columns:repeat({cols_n},1fr);">{tiles}</div>',
        unsafe_allow_html=True,
    )

# ==============================
# YANG DIBANDINGKAN
# ==============================

st.markdown("<br>", unsafe_allow_html=True)

st.markdown("""
<div class="compare-strip">
<div class="section-title">⚖️ Yang dibandingkan</div>
<div style="display:grid; grid-template-columns:repeat(2,1fr); gap:14px;">
<div class="compare-card"><div class="icon">🛢️</div><p>Ekonomi Aceh (dengan migas)</p></div>
<div class="compare-card"><div class="icon">🏗️</div><p>Ekonomi Aceh non migas</p></div>
</div>
</div>
""", unsafe_allow_html=True)

# ==============================
# TUJUAN PENELITIAN
# ==============================

st.markdown('<div class="section-title">🎯 Tujuan penelitian</div>', unsafe_allow_html=True)

g1, g2 = st.columns(2, gap="large")

with g1:
    st.markdown("""
<div class="goal-card">
<h3>📈 Tren pertumbuhan</h3>
<p>Melihat perkembangan pertumbuhan ekonomi Aceh dari tahun ke tahun.</p>
</div>
""", unsafe_allow_html=True)

with g2:
    st.markdown("""
<div class="goal-card">
<h3>🔍 Peran migas</h3>
<p>Membandingkan pertumbuhan dengan dan tanpa migas untuk melihat
pengaruh sektor ini.</p>
</div>
""", unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

st.info(
    "💡 Gunakan menu di sebelah kiri untuk melihat data, "
    "grafik visualisasi, dan hasil analisis."
)

# ==============================
# FOOTER
# ==============================

kredit = f" &nbsp;|&nbsp; {KREDIT_FOTO}" if KREDIT_FOTO else ""
st.markdown(
    f'<div class="footer">Dashboard Pertumbuhan Ekonomi Aceh &nbsp;|&nbsp; '
    f'Sumber data: {SUMBER}{kredit}</div>',
    unsafe_allow_html=True,
)