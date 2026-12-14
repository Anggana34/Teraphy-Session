"""db_manager.py - Baca dan simpan data ke data.json.

File ini hanya mengurus file. Tidak ada menu, tidak ada perhitungan.
"""
import json
import os

# data.json selalu dicari di folder yang sama dengan file ini,
# jadi program tetap jalan walau dibuka dari folder lain.
FOLDER = os.path.dirname(os.path.abspath(__file__))
NAMA_FILE = os.path.join(FOLDER, "data.json")


def muat_data():
    """Baca data.json. Mengembalikan (data, pesan).

    Kalau file hilang atau rusak, program tidak crash:
    data dikembalikan sebagai list kosong dan pesan menjelaskan kenapa.
    """
    try:
        with open(NAMA_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
    except FileNotFoundError:
        return [], "File data.json tidak ditemukan. Mulai dengan data kosong."
    except json.JSONDecodeError:
        return [], "File data.json rusak. Mulai dengan data kosong."

    if not isinstance(data, list):
        return [], "Isi data.json tidak valid (harus berupa list). Mulai dengan data kosong."
    return data, ""


def simpan_data(data):
    """Tulis data ke data.json. Mengembalikan True kalau berhasil, False kalau gagal."""
    try:
        with open(NAMA_FILE, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
        return True
    except OSError:
        return False
