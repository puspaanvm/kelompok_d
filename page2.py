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
NAMA_FILE = "sumber-pertumbuhan-ekonomi-y-on-y-menurut-pengeluaran.csv"
FILE_PATH = BASE_DIR / NAMA_FILE
IMAGE_URL = "https://upload.wikimedia.org/wikipedia/commons/e/ed/Masjid_Baiturrahman_Banda_Aceh.jpg"
SOURCE_URL = "https://data.acehprov.go.id/dataset/b85947ce-dd86-44a6-99a3-ad2465dfd93f/resource/3fdc7a82-c522-4402-844c-f11895090ac0"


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