import base64
import html
import io
import urllib.parse
from pathlib import Path

import streamlit as st
from PIL import Image, ImageOps

st.set_page_config(
    page_title="Profil Pembuat | Ekonomi Aceh",
    page_icon="👥",
    layout="wide"
)

# ==========================================
# DATA (edit di sini)
# ==========================================

# "foto" opsional: nama file di folder "foto_tim" (mis. "fabiano.jpg"). Kosongkan "" untuk inisial.
MEMBERS = [
    {"name": "Alaudy Utari Avril Hawahni", "nim": "NIM: [Isi NIM]",
     "task": "[Isi pembagian tugas]", "foto": ""},
    {"name": "Muhammad Fabiano", "nim": "NIM: [Isi NIM]",
     "task": "[Isi pembagian tugas]", "foto": ""},
    {"name": "Nada", "nim": "NIM: [Isi NIM]",
     "task": "[Isi pembagian tugas]", "foto": ""},
    {"name": "Puspa Nevi Melinda", "nim": "NIM: 021002405005",
     "task": "[Isi pembagian tugas]", "foto": ""},
]

CONTACT_EMAIL = "[Tambahkan email]"
CONTACT_PERSON = "[Tambahkan kontak]"

REFERENCES = [
    "Badan Pusat Statistik Provinsi Aceh.",
    "[Tambahkan judul publikasi BPS]",
    "[Tambahkan referensi lainnya]",
]

PERIODE = "2015–2024"

# ==========================================
# LOKASI FOLDER
# ==========================================

try:
    BASE = Path(__file__).resolve().parent
except NameError:
    BASE = Path.cwd()


def find_dir(name):
    for cand in (BASE / name, BASE.parent / name, Path.cwd() / name):
        if cand.exists():
            return cand
    return None


FOTO_ACEH_DIR = find_dir("foto_aceh")
FOTO_TIM_DIR = find_dir("foto_tim")
EXTS = {".jpg", ".jpeg", ".png", ".webp"}

# ==========================================
# FOTO
# ==========================================


def _encode(img, size, quality, crop=False):
    im = img.copy()
    if crop:
        im = ImageOps.fit(im, size)
    else:
        im.thumbnail(size)
    buf = io.BytesIO()
    im.save(buf, "JPEG", quality=quality, optimize=True)
    return "data:image/jpeg;base64," + base64.b64encode(buf.getvalue()).decode()


@st.cache_data(show_spinner=False)
def hero_photo(path_str, mtime):
    try:
        img = ImageOps.exif_transpose(Image.open(path_str)).convert("RGB")
        return _encode(img, (1600, 1600), 74)
    except Exception:
        return ""


@st.cache_data(show_spinner=False)
def member_photo(path_str, mtime):
    try:
        img = ImageOps.exif_transpose(Image.open(path_str)).convert("RGB")
        return _encode(img, (480, 360), 80, crop=True)
    except Exception:
        return ""


def pick_hero():
    if not FOTO_ACEH_DIR:
        return ""
    files = [p for p in sorted(FOTO_ACEH_DIR.iterdir()) if p.suffix.lower() in EXTS]
    if not files:
        return ""
    p = files[-1]  # foto terakhir di folder (beda dari foto pertama di Home)
    return hero_photo(str(p), p.stat().st_mtime)


def pattern_svg(color):
    svg = ('<svg xmlns="http://www.w3.org/2000/svg" width="56" height="56">'
           f'<path d="M28 4 L52 28 L28 52 L4 28 Z" fill="none" stroke="{color}" stroke-width="1.5"/>'
           f'<path d="M28 16 L40 28 L28 40 L16 28 Z" fill="{color}"/></svg>')
    return "url(\"data:image/svg+xml;utf8," + urllib.parse.quote(svg) + "\")"


PATTERN = pattern_svg("rgba(224,165,38,0.13)")
HERO_PHOTO = pick_hero()

# ==========================================
# CSS  (layout berbeda dari halaman 1: hero tengah, tim sebagai kartu vertikal,
#       tujuan sebagai timeline, proyek sebagai panel terbelah)
# ==========================================

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;700;800&display=swap');

html, body, [class*="css"], .stApp { font-family: 'Plus Jakarta Sans', sans-serif; }
.stApp { background-color: #f5f4f2; }
.block-container { max-width: 1250px; padding-top: 1.5rem; padding-bottom: 2rem; }

@keyframes rise { from { opacity: 0; transform: translateY(20px); } to { opacity: 1; transform: translateY(0); } }
.rise { opacity: 0; animation: rise 0.7s ease forwards; animation-delay: var(--d, 0s); }

/* ---------- HERO TENGAH ---------- */
.c-hero {
    border-radius: 24px;
    padding: 64px 40px 56px 40px;
    text-align: center;
    color: white;
    border-bottom: 6px solid #e0a526;
    background-color: #2b0a0d;
}
.c-tag {
    display: inline-block;
    background: rgba(224,165,38,0.16);
    border: 1px solid #e0a526;
    color: #f6d083;
    padding: 7px 16px;
    border-radius: 30px;
    font-size: 13px;
    font-weight: 700;
    margin-bottom: 20px;
}
.c-hero h1 {
    color: white;
    font-size: 56px;
    line-height: 1.05;
    font-weight: 800;
    margin: 0 0 14px 0;
    padding: 0;
}
.c-hero h1 span { color: #f6d083; }
.c-divider { display: flex; align-items: center; justify-content: center; gap: 14px; margin: 14px auto 18px auto; max-width: 360px; }
.c-divider i { flex: 1; height: 2px; background: linear-gradient(90deg, rgba(224,165,38,0), #e0a526); }
.c-divider i:last-child { background: linear-gradient(270deg, rgba(224,165,38,0), #e0a526); }
.c-divider b { color: #e0a526; font-size: 18px; }
.c-hero p.lead { color: #f6e6e6; font-size: 17.5px; line-height: 1.7; max-width: 640px; margin: 0 auto 24px auto; }
.chips { display: flex; flex-wrap: wrap; gap: 10px; justify-content: center; }
.chip {
    background: rgba(255,255,255,0.10);
    border: 1px solid rgba(224,165,38,0.5);
    color: white;
    padding: 8px 16px;
    border-radius: 30px;
    font-size: 14.5px;
    font-weight: 700;
}

/* ---------- JUDUL SEKSI TENGAH ---------- */
.c-heading { text-align: center; margin: 56px 0 26px 0; }
.c-heading .kicker { color: #9c1c1c; font-size: 13px; font-weight: 800; letter-spacing: 0.1em; }
.c-heading h2 {
    color: #2b0a0d;
    font-size: 32px;
    font-weight: 800;
    margin: 4px 0 0 0;
    padding: 0;
    display: flex;
    align-items: center;
    gap: 18px;
}
.c-heading h2::before, .c-heading h2::after { content: ""; flex: 1; height: 2px; background: linear-gradient(90deg, rgba(224,165,38,0), #e0a526); }
.c-heading h2::after { background: linear-gradient(270deg, rgba(224,165,38,0), #e0a526); }
.c-sub { color: #6a5757; font-size: 16px; line-height: 1.7; text-align: center; max-width: 720px; margin: -8px auto 26px auto; }

/* ---------- TIM: KARTU VERTIKAL ---------- */
.team4 { display: grid; grid-template-columns: repeat(4, 1fr); gap: 18px; }
.mcard {
    background: white;
    border: 1px solid #e6dede;
    border-radius: 20px;
    overflow: hidden;
    box-shadow: 0 6px 20px rgba(43,10,13,0.09);
    transition: transform 0.3s ease, box-shadow 0.3s ease;
}
.mcard:hover { transform: translateY(-7px); box-shadow: 0 16px 34px rgba(43,10,13,0.18); }
.m-top {
    height: 180px;
    border-bottom: 5px solid #e0a526;
    background-size: cover;
    background-position: center;
    display: flex;
    align-items: center;
    justify-content: center;
    color: #f6d083;
    font-size: 56px;
    font-weight: 800;
}
.m-body { padding: 20px 20px 24px 20px; }
.m-body h3 { color: #2b0a0d; font-size: 18px; line-height: 1.3; margin: 0 0 8px 0; padding: 0; }
.m-nim {
    display: inline-block;
    background: rgba(156,28,28,0.09);
    color: #9c1c1c;
    font-size: 12.5px;
    font-weight: 800;
    padding: 3px 10px;
    border-radius: 20px;
    margin-bottom: 12px;
}
.m-label { color: #2b0a0d; font-size: 12.5px; font-weight: 800; letter-spacing: 0.06em; margin-bottom: 2px; }
.m-task { color: #6a5757; font-size: 14px; line-height: 1.55; margin: 0; }
.m-task.empty { font-style: italic; opacity: 0.65; }

/* ---------- TUJUAN: TIMELINE ---------- */
.tl { display: grid; grid-template-columns: repeat(3, 1fr); position: relative; }
.tl::before {
    content: "";
    position: absolute;
    top: 34px;
    left: 16.6%;
    right: 16.6%;
    height: 4px;
    border-radius: 4px;
    background: linear-gradient(90deg, #e0a526, #9c1c1c);
}
.tl-item { text-align: center; padding: 0 22px; position: relative; }
.node {
    width: 68px; height: 68px;
    border-radius: 50%;
    margin: 0 auto 16px auto;
    background: #2b0a0d;
    color: #f6d083;
    border: 4px solid #e0a526;
    box-shadow: 0 0 0 7px #f5f4f2;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 28px;
    position: relative;
    z-index: 1;
}
.tl-item .step { color: #9c1c1c; font-size: 12.5px; font-weight: 800; letter-spacing: 0.08em; }
.tl-item h3 { color: #2b0a0d; font-size: 20px; margin: 4px 0 8px 0; padding: 0; }
.tl-item p { color: #6a5757; font-size: 15px; line-height: 1.65; margin: 0; }

/* ---------- PROYEK: PANEL TERBELAH ---------- */
.split { display: grid; grid-template-columns: 1fr 1.25fr; border-radius: 24px; overflow: hidden; box-shadow: 0 10px 30px rgba(43,10,13,0.14); }
.split-left {
    position: relative;
    padding: 44px 36px;
    color: white;
    background-color: #2b0a0d;
    background-size: cover;
    background-position: center;
    display: flex;
    flex-direction: column;
    justify-content: flex-end;
    min-height: 360px;
}
.split-left .kicker { color: #f6d083; font-size: 13px; font-weight: 800; letter-spacing: 0.1em; margin-bottom: 10px; }
.split-left .judul { font-size: 27px; line-height: 1.25; font-weight: 800; margin: 0; }
.split-left .judul span { color: #f6d083; }
.split-right { background: white; padding: 12px 34px; }
.spec { display: flex; gap: 18px; align-items: flex-start; padding: 20px 0; border-bottom: 1px solid #eadfdf; }
.spec:last-child { border-bottom: none; }
.spec .si {
    flex: 0 0 46px; width: 46px; height: 46px;
    border-radius: 14px;
    background: rgba(224,165,38,0.18);
    border: 1px solid rgba(224,165,38,0.6);
    display: flex; align-items: center; justify-content: center;
    font-size: 22px;
}
.spec .sl { color: #9c1c1c; font-size: 12px; font-weight: 800; letter-spacing: 0.07em; margin-bottom: 3px; }
.spec .sv { color: #2b0a0d; font-size: 16.5px; font-weight: 700; line-height: 1.45; }

/* ---------- KONTAK & REFERENSI ---------- */
.cr { display: grid; grid-template-columns: 1fr 1.4fr; border-radius: 22px; overflow: hidden; border: 1px solid #e6dede; background: white; box-shadow: 0 6px 20px rgba(43,10,13,0.09); }
.cr-left { background: rgba(224,165,38,0.16); padding: 30px 32px; border-right: 5px solid #e0a526; }
.cr-right { padding: 30px 34px; }
.cr h3 { color: #2b0a0d; font-size: 19px; margin: 0 0 16px 0; padding: 0; }
.cr .row { color: #4a3b3b; font-size: 15px; line-height: 1.6; margin-bottom: 12px; }
.cr .row b { color: #9c1c1c; }
.cr ol { margin: 0; padding-left: 20px; color: #4a3b3b; font-size: 15px; line-height: 1.8; }

/* ---------- FOOTER ---------- */
.c-footer {
    margin-top: 48px;
    border-radius: 20px;
    padding: 30px 24px;
    text-align: center;
    color: #f6e6e6;
    font-size: 14px;
    line-height: 1.8;
    background-color: #2b0a0d;
    border-top: 5px solid #e0a526;
}
.c-footer b { color: #f6d083; font-size: 16px; }

@media (max-width: 1000px) {
    .team4 { grid-template-columns: repeat(2, 1fr); }
}
@media (max-width: 800px) {
    .c-hero h1 { font-size: 36px; }
    .team4, .split, .cr { grid-template-columns: 1fr; }
    .tl { grid-template-columns: 1fr; gap: 26px; }
    .tl::before { display: none; }
    .c-heading h2 { font-size: 24px; gap: 10px; }
}
@media (prefers-reduced-motion: reduce) {
    .rise { animation: none; opacity: 1; }
}
</style>
""", unsafe_allow_html=True)

# latar elemen bermotif (hero, kartu tanpa foto, footer) + foto Aceh di panel proyek bila ada
if HERO_PHOTO:
    split_bg = (
        "linear-gradient(0deg, rgba(43,10,13,0.92) 0%, rgba(43,10,13,0.45) 60%, rgba(43,10,13,0.25) 100%), "
        f"url('{HERO_PHOTO}')"
    )
else:
    split_bg = f"{PATTERN}, linear-gradient(160deg, #2b0a0d, #8c1a1c)"

st.markdown(f"""
<style>
.c-hero {{ background-image: {PATTERN}, linear-gradient(120deg, #2b0a0d 0%, #5c1216 60%, #8c1a1c 100%); background-size: 56px 56px, cover; }}
.m-top {{ background-image: {PATTERN}, linear-gradient(135deg, #2b0a0d, #8c1a1c); background-size: 56px 56px, cover; }}
.split-left {{ background-image: {split_bg}; }}
.c-footer {{ background-image: {PATTERN}; background-size: 56px 56px; }}
</style>
""", unsafe_allow_html=True)


def esc(s):
    return html.escape(str(s))


def heading(kicker, title):
    return (f'<div class="c-heading"><div class="kicker">{esc(kicker)}</div>'
            f'<h2>{esc(title)}</h2></div>')


# ==========================================
# HERO TENGAH
# ==========================================

st.markdown(
    '<div class="c-hero">'
    '<div class="c-tag rise" style="--d:.05s">👥 DASHBOARD RISET EKONOMI ACEH</div>'
    '<h1 class="rise" style="--d:.15s">Profil <span>Pembuat</span><br>Website</h1>'
    '<div class="c-divider rise" style="--d:.25s"><i></i><b>◆</b><i></i></div>'
    '<p class="lead rise" style="--d:.35s">Kenali tim di balik Dashboard Pertumbuhan Ekonomi Aceh '
    f'dengan dan tanpa Migas periode {PERIODE}.</p>'
    '<div class="chips rise" style="--d:.5s">'
    f'<span class="chip">👥 {len(MEMBERS)} peneliti</span>'
    f'<span class="chip">📅 {PERIODE}</span>'
    '<span class="chip">📊 Analisis Big Data</span>'
    '</div></div>',
    unsafe_allow_html=True,
)

# ==========================================
# TIM PENELITI (kartu vertikal, jadi bintang halaman)
# ==========================================


def initials(name):
    parts = name.split()
    if len(parts) == 1:
        return parts[0][0].upper()
    return (parts[0][0] + parts[-1][0]).upper()


def top_html(m):
    if m.get("foto") and FOTO_TIM_DIR:
        p = FOTO_TIM_DIR / m["foto"]
        if p.exists():
            uri = member_photo(str(p), p.stat().st_mtime)
            if uri:
                return f'<div class="m-top" style="background-image:url(\'{uri}\');"></div>'
    return f'<div class="m-top">{esc(initials(m["name"]))}</div>'


def member_html(i, m):
    task = m["task"]
    cls = "m-task empty" if task.strip().startswith("[") else "m-task"
    return (
        f'<div class="mcard rise" style="--d:{0.1 * i:.1f}s">{top_html(m)}'
        f'<div class="m-body"><h3>{esc(m["name"])}</h3><div class="m-nim">{esc(m["nim"])}</div>'
        f'<div class="m-label">KONTRIBUSI</div><p class="{cls}">{esc(task)}</p></div></div>'
    )


st.markdown(
    heading("TIM PENELITI", "Research Team")
    + '<div class="c-sub">Tim penyusun Dashboard Riset Ekonomi Aceh.</div>'
    + '<div class="team4">' + "".join(member_html(i, m) for i, m in enumerate(MEMBERS)) + '</div>',
    unsafe_allow_html=True,
)

# ==========================================
# TUJUAN DASHBOARD (timeline)
# ==========================================

OBJECTIVES = [
    ("📊", "Penyajian Data",
     "Menampilkan data pertumbuhan ekonomi Aceh secara sistematis dan informatif."),
    ("⚖️", "Perbandingan Ekonomi",
     "Membandingkan pertumbuhan ekonomi dengan migas dan tanpa migas."),
    ("📈", "Visualisasi Data",
     "Mempermudah pemahaman melalui grafik dan visualisasi interaktif."),
]

items = "".join(
    f'<div class="tl-item"><div class="node">{ico}</div><div class="step">TUJUAN {i}</div>'
    f'<h3>{esc(t)}</h3><p>{esc(d)}</p></div>'
    for i, (ico, t, d) in enumerate(OBJECTIVES, start=1)
)

st.markdown(
    heading("TUJUAN", "Dashboard Objectives")
    + f'<div class="c-sub">Dashboard ini menyajikan perkembangan ekonomi Provinsi Aceh melalui perbandingan '
      f'pertumbuhan ekonomi dengan migas dan tanpa migas selama periode {PERIODE}.</div>'
    + f'<div class="tl">{items}</div>',
    unsafe_allow_html=True,
)

# ==========================================
# INFORMASI PROYEK (panel terbelah)
# ==========================================

SPECS = [
    ("📌", "JUDUL PROYEK", f"Dashboard Riset Ekonomi Aceh: Pertumbuhan Ekonomi dengan dan Tanpa Migas Periode {PERIODE}"),
    ("📖", "MATA KULIAH", "Praktikum Analisis Big Data"),
    ("🎓", "PROGRAM STUDI", "Ekonomi Pembangunan"),
    ("🏛️", "INSTITUSI", "Fakultas Ekonomi dan Bisnis, Universitas Trisakti"),
]

spec_html = "".join(
    f'<div class="spec"><div class="si">{ico}</div><div><div class="sl">{esc(lbl)}</div>'
    f'<div class="sv">{esc(val)}</div></div></div>'
    for ico, lbl, val in SPECS
)

st.markdown(
    heading("PROYEK", "Project Information")
    + '<div class="split"><div class="split-left"><div class="kicker">TENTANG PROYEK</div>'
      f'<p class="judul">Pertumbuhan Ekonomi Aceh <span>dengan dan tanpa Migas</span></p></div>'
      f'<div class="split-right">{spec_html}</div></div>',
    unsafe_allow_html=True,
)

# ==========================================
# KONTAK & REFERENSI
# ==========================================

refs = "".join(f"<li>{esc(r)}</li>" for r in REFERENCES)

st.markdown(
    heading("INFORMASI", "Contact & References")
    + '<div class="cr"><div class="cr-left"><h3>📩 Contact Information</h3>'
      f'<div class="row"><b>Email kelompok</b><br>{esc(CONTACT_EMAIL)}</div>'
      f'<div class="row"><b>Contact person</b><br>{esc(CONTACT_PERSON)}</div></div>'
      f'<div class="cr-right"><h3>📚 Research References</h3><ol>{refs}</ol></div></div>',
    unsafe_allow_html=True,
)

# ==========================================
# FOOTER
# ==========================================

st.markdown(
    '<div class="c-footer"><b>Dashboard Pertumbuhan Ekonomi Aceh</b><br>'
    'Praktikum Analisis Big Data<br>Program Studi Ekonomi Pembangunan<br>'
    'Fakultas Ekonomi dan Bisnis, Universitas Trisakti</div>',
    unsafe_allow_html=True,
)