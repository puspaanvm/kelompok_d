import streamlit as st

st.set_page_config(
    page_title="Home | ASEAN Employment Analysis",
    page_icon="🌏",
    layout="wide"
)

# ==============================
# GAMBAR (ganti URL jika ingin foto lain)
# ==============================

HERO_IMG = "https://images.unsplash.com/photo-1519501025264-65ba15a82390?auto=format&fit=crop&w=1800&q=80"
SIDE_IMG = "https://images.unsplash.com/photo-1486406146926-c627a92ad1ab?auto=format&fit=crop&w=1000&q=80"

# ==============================
# CUSTOM CSS
# ==============================

CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;700;800&display=swap');

html, body, [class*="css"], .stApp {
    font-family: 'Plus Jakarta Sans', sans-serif;
}

.stApp {
    background-color: #eef3f6;
}

.block-container {
    padding-top: 1.5rem;
    padding-bottom: 2rem;
    max-width: 1250px;
}

/* ---------- HERO (gambar latar penuh) ---------- */
.hero {
    position: relative;
    min-height: 430px;
    border-radius: 22px;
    padding: 70px 56px 110px 56px;
    background-image:
        linear-gradient(100deg, rgba(8,32,48,0.93) 0%, rgba(8,32,48,0.72) 48%, rgba(8,32,48,0.18) 100%),
        url('{{HERO}}');
    background-size: cover;
    background-position: center;
    background-color: #0b2a3c;
    color: white;
    display: flex;
    flex-direction: column;
    justify-content: center;
}

.hero .tag {
    display: inline-block;
    align-self: flex-start;
    background: rgba(242,165,65,0.18);
    border: 1px solid rgba(242,165,65,0.6);
    color: #ffd08a;
    padding: 6px 14px;
    border-radius: 999px;
    font-size: 14px;
    font-weight: 700;
    margin-bottom: 18px;
}

.hero h1 {
    color: white;
    font-size: 50px;
    line-height: 1.1;
    font-weight: 800;
    max-width: 640px;
    margin: 0 0 16px 0;
    padding: 0;
}

.hero p.lead {
    color: #d6e6ef;
    font-size: 18px;
    line-height: 1.6;
    max-width: 560px;
    margin: 0;
}

/* ---------- KARTU STATISTIK (menimpa bawah hero) ---------- */
.stat-row {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 18px;
    margin: -62px 36px 10px 36px;
    position: relative;
    z-index: 5;
}

.stat-card {
    background: white;
    border-radius: 16px;
    padding: 22px 24px;
    border: 1px solid #dde7ee;
    border-left: 6px solid #f2a541;
    box-shadow: 0 10px 28px rgba(8,32,48,0.12);
}

.stat-card .big {
    color: #0b2a3c;
    font-size: 26px;
    font-weight: 800;
    margin-bottom: 4px;
}

.stat-card .small {
    color: #54697a;
    font-size: 14.5px;
    line-height: 1.5;
}

/* ---------- JUDUL SEKSI ---------- */
.section-title {
    color: #0b2a3c;
    font-size: 28px;
    font-weight: 800;
    margin: 28px 0 10px 0;
}

.body-text {
    color: #3f5565;
    font-size: 16.5px;
    line-height: 1.75;
    max-width: 680px;
}

/* ---------- GAMBAR SAMPING ---------- */
.photo {
    min-height: 380px;
    border-radius: 20px;
    background-size: cover;
    background-position: center;
    background-color: #176b87;
    position: relative;
    overflow: hidden;
}

.photo .cap {
    position: absolute;
    left: 0; right: 0; bottom: 0;
    padding: 40px 20px 16px 20px;
    color: white;
    font-size: 14px;
    background: linear-gradient(0deg, rgba(8,32,48,0.85), rgba(8,32,48,0));
}

/* ---------- NEGARA ---------- */
.country-strip {
    background: linear-gradient(120deg, #0b2a3c, #176b87);
    border-radius: 22px;
    padding: 34px 30px 30px 30px;
    margin-top: 10px;
}

.country-strip .section-title {
    color: white;
    margin-top: 0;
}

.country-card {
    background: rgba(255,255,255,0.10);
    border: 1px solid rgba(255,255,255,0.22);
    padding: 20px 8px;
    border-radius: 16px;
    text-align: center;
}

.country-card .flag {
    font-size: 42px;
    line-height: 1.2;
}

.country-card p {
    color: white;
    font-weight: 700;
    margin: 6px 0 0 0;
}

/* ---------- TUJUAN ---------- */
.goal-card {
    background: white;
    padding: 26px 28px;
    border-radius: 16px;
    border: 1px solid #dde7ee;
    border-top: 6px solid #176b87;
    min-height: 150px;
    box-shadow: 0 4px 16px rgba(8,32,48,0.06);
}

.goal-card h3 {
    color: #0b2a3c;
    font-size: 20px;
    margin: 0 0 8px 0;
    padding: 0;
}

.goal-card p {
    color: #54697a;
    font-size: 15.5px;
    line-height: 1.6;
    margin: 0;
}

/* ---------- FOOTER ---------- */
.footer {
    border-top: 1px solid #cfdbe4;
    padding: 18px 0 0 0;
    color: #54697a;
    text-align: center;
    margin-top: 36px;
    font-size: 14px;
}

/* ---------- RESPONSIF ---------- */
@media (max-width: 800px) {
    .hero { padding: 40px 24px 100px 24px; }
    .hero h1 { font-size: 34px; }
    .stat-row { grid-template-columns: 1fr; margin: -60px 12px 10px 12px; }
}
</style>
"""

st.markdown(CSS.replace("{{HERO}}", HERO_IMG), unsafe_allow_html=True)


# ==============================
# HERO SECTION
# ==============================

st.markdown("""
<div class="hero">
    <span class="tag">🌏 Dashboard riset ekonomi</span>
    <h1>Pengangguran di Lima Negara ASEAN, 2015–2024</h1>
    <p class="lead">
        Bandingkan tingkat pengangguran total dan pengangguran usia muda
        di Indonesia, Malaysia, Thailand, Vietnam, dan Filipina
        lewat data dan grafik interaktif.
    </p>
</div>

<div class="stat-row">
    <div class="stat-card">
        <div class="big">🌏 5 negara</div>
        <div class="small">Indonesia, Malaysia, Thailand, Vietnam, dan Filipina.</div>
    </div>
    <div class="stat-card">
        <div class="big">📅 2015–2024</div>
        <div class="small">Periode pengamatan perkembangan pengangguran.</div>
    </div>
    <div class="stat-card">
        <div class="big">📚 World Bank</div>
        <div class="small">Data dari World Development Indicators.</div>
    </div>
</div>
""", unsafe_allow_html=True)


# ==============================
# WELCOME + LATAR BELAKANG
# ==============================

st.markdown("<br>", unsafe_allow_html=True)

col1, col2 = st.columns([1.15, 1], gap="large")

with col1:
    st.markdown('<div class="section-title">👋 Selamat datang</div>', unsafe_allow_html=True)
    st.markdown("""
    <p class="body-text">
    Dashboard ini menyajikan analisis perbandingan kondisi ketenagakerjaan
    di lima negara ASEAN. Lewat data dan visualisasi, Anda dapat melihat
    perkembangan tingkat pengangguran serta tantangan ketenagakerjaan
    yang dihadapi masing-masing negara.
    </p>
    """, unsafe_allow_html=True)

    st.markdown('<div class="section-title">📖 Latar belakang</div>', unsafe_allow_html=True)
    st.markdown("""
    <p class="body-text">
    Pengangguran memengaruhi kesejahteraan masyarakat dan pertumbuhan
    ekonomi suatu negara. Negara-negara ASEAN memiliki karakter ekonomi
    dan pasar tenaga kerja yang berbeda, sehingga perlu dibandingkan
    untuk memahami kondisi di Asia Tenggara.
    <br><br>
    Penelitian ini berfokus pada pengangguran total dan pengangguran
    usia muda selama periode 2015–2024.
    </p>
    """, unsafe_allow_html=True)

with col2:
    st.markdown(f"""
    <div class="photo" style="background-image: url('{SIDE_IMG}');">
        <div class="cap">Perkembangan ekonomi dan kawasan perkotaan</div>
    </div>
    """, unsafe_allow_html=True)


# ==============================
# NEGARA
# ==============================

st.markdown("<br>", unsafe_allow_html=True)

countries = [
    ("🇮🇩", "Indonesia"),
    ("🇲🇾", "Malaysia"),
    ("🇹🇭", "Thailand"),
    ("🇻🇳", "Vietnam"),
    ("🇵🇭", "Filipina"),
]

flag_html = "".join(
    f'<div class="country-card"><div class="flag">{flag}</div><p>{name}</p></div>'
    for flag, name in countries
)

st.markdown(f"""
<div class="country-strip">
    <div class="section-title">🌍 Negara yang dibandingkan</div>
    <div style="display:grid; grid-template-columns:repeat(5,1fr); gap:14px;">
        {flag_html}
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
        <h3>📈 Analisis pengangguran</h3>
        <p>Membandingkan tingkat pengangguran total dan perkembangannya
        di lima negara ASEAN.</p>
    </div>
    """, unsafe_allow_html=True)

with g2:
    st.markdown("""
    <div class="goal-card">
        <h3>👩‍🎓 Pengangguran usia muda</h3>
        <p>Menganalisis kondisi pengangguran penduduk usia 15–24 tahun.</p>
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

st.markdown("""
<div class="footer">
    ASEAN Employment Analysis Dashboard &nbsp;|&nbsp; Sumber data: World Bank
</div>
""", unsafe_allow_html=True)