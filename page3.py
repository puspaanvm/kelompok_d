
import pandas as pd
import plotly.graph_objects as go
import streamlit as st

# WARNA DASHBOARD
BG_COLOR = "#F5F3EF"
TEXT_DARK = "#2B0807"
TEXT_MUTED = "#6E5D57"
ACCENT_GOLD = "#D49B2A"
ACCENT_MAROON = "#8B261D"
GRID_COLOR = "#E2DDD5"

# DATA TAHUNAN PERTUMBUHAN EKONOMI ACEH (%)
data = {
    "Tahun": list(range(2011, 2024)),
    "Migas": [
        3.28, 3.85, 2.61, 1.55, -0.73,
        3.26, 4.18, 4.61, 4.14, -0.37,
        2.79, 4.21, 4.23
    ],
    "Non-Migas": [
        4.95, 4.61, 4.15, 4.02, 4.28,
        4.18, 4.13, 4.49, 4.14, -0.74,
        3.59, 4.16, 4.91
    ]
}

df = pd.DataFrame(data)

# TAMPILAN HALAMAN
st.markdown(
    f"""
    <style>
    .stApp {{
        background-color: {BG_COLOR};
        color: {TEXT_DARK};
    }}
    .kicker {{
        color: {ACCENT_MAROON};
        font-weight: 700;
        letter-spacing: 2px;
        font-size: 12px;
    }}
    .judul-halaman {{
        color: {TEXT_DARK};
        font-weight: 800;
        font-size: 30px;
        margin: 4px 0 6px 0;
    }}
    .sub-halaman {{
        color: {TEXT_MUTED};
        font-size: 15px;
        margin-bottom: 18px;
    }}
    </style>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    '<div class="kicker">VISUALISASI DATA</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="judul-halaman">Perbandingan Pertumbuhan Ekonomi Aceh: Migas vs Non-Migas</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="sub-halaman">Perbandingan pertumbuhan ekonomi Provinsi Aceh berdasarkan kategori Migas dan Non-Migas pada periode 2011–2023.</div>',
    unsafe_allow_html=True
)

# GRAFIK PERBANDINGAN
st.markdown("### Grafik Pertumbuhan Ekonomi (%)")

fig = go.Figure()

fig.add_trace(go.Scatter(
    x=df["Tahun"],
    y=df["Migas"],
    mode="lines+markers",
    name="Migas",
    line=dict(color=ACCENT_MAROON, width=3),
    marker=dict(size=8)
))

fig.add_trace(go.Scatter(
    x=df["Tahun"],
    y=df["Non-Migas"],
    mode="lines+markers",
    name="Non-Migas",
    line=dict(color=ACCENT_GOLD, width=3),
    marker=dict(size=8)
))

fig.update_layout(
    xaxis_title="Tahun",
    yaxis_title="Pertumbuhan Ekonomi (%)",
    hovermode="x unified",
    plot_bgcolor="#FFFFFF",
    paper_bgcolor=BG_COLOR,
    font=dict(color=TEXT_DARK),
    legend=dict(
        orientation="h",
        y=1.12,
        x=1,
        xanchor="right"
    ),
    margin=dict(l=20, r=20, t=50, b=20)
)

fig.update_xaxes(
    tickmode="linear",
    dtick=1,
    showgrid=False
)

fig.update_yaxes(
    ticksuffix="%",
    gridcolor=GRID_COLOR,
    zeroline=True
)

st.plotly_chart(fig, use_container_width=True)

# TABEL DATA
st.markdown("### Data Pertumbuhan Ekonomi Migas dan Non-Migas")

df_tabel = df.copy()
df_tabel["Migas"] = df_tabel["Migas"].map(lambda x: f"{x:.2f}%")
df_tabel["Non-Migas"] = df_tabel["Non-Migas"].map(lambda x: f"{x:.2f}%")

st.dataframe(
    df_tabel,
    use_container_width=True,
    hide_index=True
)

st.caption(
    "Sumber: BPS Provinsi Aceh, dikutip melalui dokumen RPJPA Aceh 2025–2045."
)
