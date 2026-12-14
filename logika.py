"""logika.py - Proses dan perhitungan (CRUD, validasi, rekap).

Semua fungsi di sini memakai return dan tidak memakai print/input.
Yang menampilkan hasilnya adalah main.py.
"""

STATUS_VALID = ["Antri", "Proses", "Selesai"]


def validasi_angka_positif(teks):
    """Ubah teks jadi angka bulat > 0. Mengembalikan (ok, angka, pesan)."""
    try:
        angka = int(teks)
    except ValueError:
        return False, 0, "Harus berupa angka bulat, bukan huruf."
    if angka <= 0:
        return False, 0, "Angka harus lebih dari 0."
    return True, angka, ""


def cari_indeks(data, nomor_teks):
    """Ubah nomor urut (mulai 1) dari pengguna jadi indeks list (mulai 0).

    Mengembalikan (ok, indeks, pesan).
    """
    if len(data) == 0:
        return False, -1, "Belum ada sesi."
    ok, nomor, pesan = validasi_angka_positif(nomor_teks)
    if not ok:
        return False, -1, pesan
    if nomor > len(data):
        return False, -1, f"Sesi nomor {nomor} tidak ada. Pilih 1 sampai {len(data)}."
    return True, nomor - 1, ""


def tambah_sesi(data, nama, alasan, konselor, menit_teks):
    """CREATE: tambah sesi baru dengan status awal 'Antri'. Mengembalikan (ok, pesan)."""
    nama = nama.strip()
    alasan = alasan.strip()
    konselor = konselor.strip()

    if nama == "" or alasan == "" or konselor == "":
        return False, "Nama, alasan, dan konselor tidak boleh kosong."

    ok, menit, pesan = validasi_angka_positif(menit_teks)
    if not ok:
        return False, "Menit: " + pesan

    sesi_baru = {
        "nama": nama,
        "alasan": alasan,
        "konselor": konselor,
        "durasi_menit": menit,
        "status": "Antri",
    }
    data.append(sesi_baru)
    return True, f"Sesi untuk {nama} berhasil ditambahkan."


def lihat_sesi(data, filter_status=""):
    """READ: kembalikan list (nomor, sesi). Kalau filter_status diisi, hanya status itu."""
    hasil = []
    nomor = 1
    for sesi in data:
        if filter_status == "" or sesi["status"] == filter_status:
            hasil.append((nomor, sesi))
        nomor += 1
    return hasil


def ubah_sesi(data, nomor_teks, nama, alasan, konselor, menit_teks, status_teks):
    """UPDATE: ubah field sesi. Field yang dikosongkan tidak diubah.

    Semua input dicek dulu, baru data diubah, jadi tidak ada perubahan setengah jalan.
    Mengembalikan (ok, pesan).
    """
    ok, indeks, pesan = cari_indeks(data, nomor_teks)
    if not ok:
        return False, pesan

    menit_baru = None
    if menit_teks.strip() != "":
        ok, menit_baru, pesan = validasi_angka_positif(menit_teks)
        if not ok:
            return False, "Menit: " + pesan

    status_baru = None
    if status_teks.strip() != "":
        status_baru = status_teks.strip().capitalize()
        if status_baru not in STATUS_VALID:
            return False, "Status harus salah satu dari: " + ", ".join(STATUS_VALID) + "."

    sesi = data[indeks]
    if nama.strip() != "":
        sesi["nama"] = nama.strip()
    if alasan.strip() != "":
        sesi["alasan"] = alasan.strip()
    if konselor.strip() != "":
        sesi["konselor"] = konselor.strip()
    if menit_baru is not None:
        sesi["durasi_menit"] = menit_baru
    if status_baru is not None:
        sesi["status"] = status_baru
    return True, f"Sesi untuk {sesi['nama']} berhasil diubah."


def hapus_sesi(data, nomor_teks):
    """DELETE: hapus sesi berdasarkan nomor urut. Mengembalikan (ok, pesan)."""
    ok, indeks, pesan = cari_indeks(data, nomor_teks)
    if not ok:
        return False, pesan
    sesi = data.pop(indeks)
    return True, f"Sesi untuk {sesi['nama']} berhasil dihapus."


def hitung_rekap(data):
    """Hitung jumlah sesi per status dan total menit. Mengembalikan (rekap, total_menit)."""
    rekap = {"Antri": 0, "Proses": 0, "Selesai": 0}
    total_menit = 0
    for sesi in data:
        if sesi["status"] in rekap:
            rekap[sesi["status"]] += 1
        total_menit += sesi["durasi_menit"]
    return rekap, total_menit
