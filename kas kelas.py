
import json
import os
from datetime import datetime

DATA_FILE = "kas_kelas.json"

# ===== Fungsi load dan save data =====
def load_data():
    if not os.path.exists(DATA_FILE):
        return {"anggota": [], "transaksi": []}
    try:
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    except json.JSONDecodeError:
        return {"anggota": [], "transaksi": []}

def save_data(data):
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=4)

# ===== Fungsi tambah anggota =====
def tambah_anggota(data):
    nama = input("Masukkan nama anggota kelas: ").strip()
    if not nama:
        print("Nama anggota tidak boleh kosong!")
        return
    if nama in data["anggota"]:
        print(f"Anggota {nama} sudah terdaftar.")
    else:
        data["anggota"].append(nama)
        save_data(data)
        print(f"Anggota {nama} berhasil ditambahkan.")

# ===== Fungsi hapus anggota =====
def hapus_anggota(data):
    if not data["anggota"]:
        print("Belum ada anggota terdaftar.")
        return
    daftar_anggota(data)
    nama = input("Masukkan nama anggota yang ingin dihapus: ").strip()
    if nama not in data["anggota"]:
        print(f"Anggota {nama} tidak ditemukan.")
        return
    confirm = input(f"Apakah yakin ingin menghapus anggota {nama}? (y/n): ").strip().lower()
    if confirm == "y":
        data["anggota"].remove(nama)
        save_data(data)
        print(f"Anggota {nama} berhasil dihapus.")
    else:
        print("Penghapusan dibatalkan.")

# ===== Fungsi tampilkan anggota =====
def daftar_anggota(data):
    if not data["anggota"]:
        print("Belum ada anggota terdaftar.")
        return
    print("\nDaftar Anggota Kelas:")
    for i, nama in enumerate(data["anggota"], 1):
        print(f"{i}. {nama}")

# ===== Fungsi tambah setoran kas =====
def tambah_setoran(data):
    if not data["anggota"]:
        print("Belum ada anggota, tambahkan anggota dulu!")
        return
    daftar_anggota(data)
    nama = input("Masukkan nama anggota yang setor: ").strip()
    if nama not in data["anggota"]:
        print(f"Anggota {nama} tidak ditemukan.")
        return
    try:
        jumlah = float(input("Masukkan jumlah setoran: ").strip())
        if jumlah <= 0:
            print("Jumlah harus lebih dari 0!")
            return
    except ValueError:
        print("Input tidak valid!")
        return
    transaksi = {
        "tanggal": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "nama": nama,
        "jenis": "Setoran",
        "jumlah": jumlah
    }
    data["transaksi"].append(transaksi)
    save_data(data)
    print(f"Setoran {jumlah} dari {nama} berhasil dicatat.")

# ===== Fungsi catat pengeluaran =====
def catat_pengeluaran(data):
    try:
        jumlah = float(input("Masukkan jumlah pengeluaran: ").strip())
        if jumlah <= 0:
            print("Jumlah harus lebih dari 0!")
            return
    except ValueError:
        print("Input tidak valid!")
        return
    keterangan = input("Keterangan pengeluaran: ").strip()
    transaksi = {
        "tanggal": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "nama": "Kelas",
        "jenis": f"Pengeluaran - {keterangan}" if keterangan else "Pengeluaran",
        "jumlah": -jumlah
    }
    data["transaksi"].append(transaksi)
    save_data(data)
    print(f"Pengeluaran {jumlah} berhasil dicatat.")

# ===== Fungsi tampilkan saldo kas =====
def tampilkan_saldo(data):
    saldo = sum(t["jumlah"] for t in data["transaksi"])
    print(f"\nSaldo Kas Kelas Saat Ini: {saldo:.2f}")

# ===== Fungsi tampilkan semua transaksi =====
def tampilkan_transaksi(data):
    if not data["transaksi"]:
        print("Belum ada transaksi tercatat.")
        return
    print("\nDaftar Transaksi Kas:")
    for t in data["transaksi"]:
        print(f"{t['tanggal']} | {t['nama']} | {t['jenis']} | {t['jumlah']:.2f}")

# ===== Menu utama =====
def main():
    data = load_data()
    while True:
        print("\n=== APLIKASI KAS KELAS ===")
        print("1. Tambah Anggota Kelas")
        print("2. Hapus Anggota Kelas")
        print("3. Daftar Anggota")
        print("4. Tambah Setoran Kas")
        print("5. Catat Pengeluaran")
        print("6. Tampilkan Saldo Kas")
        print("7. Tampilkan Semua Transaksi")
        print("8. Keluar")
        pilihan = input("Pilih menu: ").strip()
        if pilihan == "1":
            tambah_anggota(data)
        elif pilihan == "2":
            hapus_anggota(data)
        elif pilihan == "3":
            daftar_anggota(data)
        elif pilihan == "4":
            tambah_setoran(data)
        elif pilihan == "5":
            catat_pengeluaran(data)
        elif pilihan == "6":
            tampilkan_saldo(data)
        elif pilihan == "7":
            tampilkan_transaksi(data)
        elif pilihan == "8":
            print("Terima kasih, aplikasi ditutup.")
            break
        else:
            print("Pilihan tidak valid!")

if __name__ == "__main__":
    main()
