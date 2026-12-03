"""
Pengaturan di satu tempat (baru di 13.4).

Sampai 13.3, nama model dan pembacaan API key untuk AI logic layer ditulis
dua kali, di app/ai/workflow_sesi12.py dan app/ai/text_tasks.py. Mengganti
model berarti mengubah dua file, dan mudah terlewat satu. Mulai 13.4, AI logic
layer mengambil keduanya dari sini.

Data layer (data/rag_sesi11.py) sengaja tetap membaca API key sendiri untuk
embedding, supaya bisa diuji sendirian tanpa folder app/.

API layer (main.py) tidak membaca file ini: ia tidak perlu tahu model apa
yang dipakai di belakangnya.
"""

import os

try:
    from dotenv import load_dotenv
    load_dotenv()   # mencari .env mulai dari folder file ini, naik sampai sesi-13/
except ImportError:
    pass            # tanpa python-dotenv, GEMINI_API_KEY harus diset sebagai environment variable

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
MODEL = "gemini-2.5-flash"
STUB_SECONDS = 6        # lama tunggu stub, meniru satu panggilan LLM


def create_gemini_client():
    """Buat client Gemini. Error jika API key kosong, supaya adapter bisa memakai stub."""
    if not GEMINI_API_KEY:
        raise RuntimeError("GEMINI_API_KEY kosong. Periksa file .env di folder sesi-13/.")
    from google import genai
    return genai.Client(api_key=GEMINI_API_KEY)
