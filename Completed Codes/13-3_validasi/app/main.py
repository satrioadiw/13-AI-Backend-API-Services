"""
API layer: endpoint saja, tanpa logika AI.

13.3 API Endpoint Design: endpoint /pesan dengan request validation.

Di kelas, /pesan ditulis dua kali:
  1. dulu dengan `data: dict` (tanpa validation), lalu dikirimi
     contoh_request/pesan_salah_crash.json sampai server mengembalikan 500;
  2. lalu dengan `data: Pesanan` dari app/schemas.py, dan request yang sama
     ditolak dengan 422 yang jelas.
File ini berisi hasil akhirnya, versi 2.

Jalankan dari folder 13-3_validasi/:

    uvicorn app.main:app --reload
"""

from fastapi import FastAPI

from app.schemas import Pesanan

app = FastAPI()


@app.get("/")
def hello():
    return {"pesan": "Hello, AI Engineer!"}


@app.post("/pesan")
def create_order(data: Pesanan):
    if data.jumlah > 10:
        return {'status': 'ok', 'diskon': True}
    return {'status': 'ok', 'diskon': False}
