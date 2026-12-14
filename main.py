"""main.py - Menu dan tampilan SesiPulih.

Menampilkan menu, mengambil input, lalu memanggil fungsi dari
logika.py dan db_manager.py. Semua print ada di file ini.
"""
import logika
import db_manager


def tampilkan_menu():
    print("\n=== SesiPulih: Pencatat Sesi Konseling ===")
    print("1. Tambah sesi")
    print("2. Lihat sesi")
    print("3. Ubah sesi")
    print("4. Hapus sesi")
    print("5. Rekap")
    print("0. Keluar")


def tampilkan_daftar(daftar):
    """Cetak hasil lihat_sesi() sebagai tabel sederhana."""
    if len(daftar) == 0:
        print("Tidak ada sesi untuk ditampilkan.")
        return
    print(f"{'No':<4}{'Nama':<14}{'Alasan':<40}{'Konselor':<14}{'Menit':<7}{'Status'}")
    print("-" * 88)
    for nomor, sesi in daftar:
        print(f"{nomor:<4}{sesi['nama']:<14}{sesi['alasan']:<40}"
              f"{sesi['konselor']:<14}{sesi['durasi_menit']:<7}{sesi['status']}")


def simpan_dan_lapor(data, pesan):
    """Cetak pesan hasil operasi, lalu simpan ke file."""
    print(pesan)
    if not db_manager.simpan_data(data):
        print("PERINGATAN: data gagal disimpan ke data.json.")


def menu_tambah(data):
    nama = input("Nama (inisial atau nama panggilan): ")
    alasan = input("Alasan: ")
    konselor = input("Konselor: ")
    menit = input("Berapa menit: ")
    ok, pesan = logika.tambah_sesi(data, nama, alasan, konselor, menit)
    if ok:
        simpan_dan_lapor(data, pesan)
    else:
        print("Gagal: " + pesan)


def menu_lihat(data):
    pilihan = input("Filter status (Antri/Proses/Selesai, kosongkan untuk semua): ").strip().capitalize()
    if pilihan != "" and pilihan not in logika.STATUS_VALID:
        print("Status tidak dikenal. Menampilkan semua sesi.")
        pilihan = ""
    tampilkan_daftar(logika.lihat_sesi(data, pilihan))


def menu_ubah(data):
    tampilkan_daftar(logika.lihat_sesi(data))
    nomor = input("Nomor sesi yang diubah: ")
    print("Kosongkan jawaban kalau tidak ingin mengubah bagian itu.")
    nama = input("Nama baru: ")
    alasan = input("Alasan baru: ")
    konselor = input("Konselor baru: ")
    menit = input("Menit baru: ")
    status = input("Status baru (Antri/Proses/Selesai): ")
    ok, pesan = logika.ubah_sesi(data, nomor, nama, alasan, konselor, menit, status)
    if ok:
        simpan_dan_lapor(data, pesan)
    else:
        print("Gagal: " + pesan)


def menu_hapus(data):
    tampilkan_daftar(logika.lihat_sesi(data))
    nomor = input("Nomor sesi yang dihapus: ")
    ok, pesan = logika.hapus_sesi(data, nomor)
    if ok:
        simpan_dan_lapor(data, pesan)
    else:
        print("Gagal: " + pesan)


def menu_rekap(data):
    rekap, total_menit = logika.hitung_rekap(data)
    print("\n--- Rekap Sesi ---")
    for status in logika.STATUS_VALID:
        print(f"{status:<8}: {rekap[status]} sesi")
    print(f"Total sesi  : {len(data)}")
    print(f"Total menit : {total_menit}")


def main():
    data, pesan = db_manager.muat_data()
    if pesan != "":
        print(pesan)

    while True:
        tampilkan_menu()
        pilihan = input("Pilih menu: ").strip()
        if pilihan == "1":
            menu_tambah(data)
        elif pilihan == "2":
            menu_lihat(data)
        elif pilihan == "3":
            menu_ubah(data)
        elif pilihan == "4":
            menu_hapus(data)
        elif pilihan == "5":
            menu_rekap(data)
        elif pilihan == "0":
            print("Terima kasih. Data sudah tersimpan.")
            break
        else:
            print("Menu tidak dikenal. Masukkan angka 0 sampai 5.")


if __name__ == "__main__":
    main()
