"""
13.1 FastAPI Fundamentals: endpoint pertama.

Jalankan dari folder 13-1_hello_api/, bukan dari dalam app/:

    uvicorn app.main:app --reload

Lalu buka http://localhost:8000 dan http://localhost:8000/docs.
"""

from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def hello():
    return {"pesan": "Hello, AI Engineer Semuanya! Apa Kabar ??"}
