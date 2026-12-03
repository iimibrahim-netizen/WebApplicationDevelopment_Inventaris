from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from pathlib import Path
import json

app = FastAPI(title="API Dashboard Inventaris")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

DATA_FILE = Path(__file__).parent / "data" / "barang.json"


class BarangBaru(BaseModel):
    nama: str = Field(min_length=2)
    kategori: str = Field(min_length=2)
    jumlah_stok: int = Field(ge=0)
    lokasi_gudang: str = Field(min_length=2)


def baca_barang():
    with open(DATA_FILE, "r", encoding="utf-8") as file:
        return json.load(file)


def simpan_barang(data):
    with open(DATA_FILE, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=2, ensure_ascii=False)


@app.get("/")
def home():
    return {"message": "API Dashboard Inventaris berjalan"}


@app.get("/barang")
def get_barang():
    return baca_barang()


@app.post("/barang", status_code=201)
def tambah_barang(barang: BarangBaru):
    data = baca_barang()

    id_baru = max(
        (item["id"] for item in data),
        default=0
    ) + 1

    barang_baru = {
        "id": id_baru,
        **barang.model_dump()
    }

    data.append(barang_baru)
    simpan_barang(data)

    return barang_baru


@app.delete("/barang/{barang_id}")
def hapus_barang(barang_id: int):
    data = baca_barang()

    barang = next(
        (item for item in data if item["id"] == barang_id),
        None
    )

    if barang is None:
        raise HTTPException(
            status_code=404,
            detail="Barang tidak ditemukan"
        )

    data.remove(barang)
    simpan_barang(data)

    return {
        "message": "Barang berhasil dihapus",
        "barang": barang
    }
