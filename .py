import json
import random
import math
import datetime
import os

# Nama file untuk menyimpan data barang
FILE_STOK = "stok_minimarket.json"


# --- FUNGSI MENYIMPAN DATA KE FILE JSON ---
def simpan_stok(data_stok):
    with open(FILE_STOK, "w", encoding="utf-8") as file:
        json.dump(data_stok, file, indent=4, ensure_ascii=False)


# --- FUNGSI MEMUAT DATA DARI FILE JSON ---
def muat_stok():
    if os.path.exists(FILE_STOK):
        with open(FILE_STOK, "r", encoding="utf-8") as file:
            data_stok = json.load(file)
        return data_stok
    else:
        # Data awal dibuat ketika file JSON belum tersedia
        data_awal = [
            {"kode": "B001", "nama": "Beras", "harga": 15000, "stok": 20},
            {"kode": "B002", "nama": "Gula", "harga": 14000, "stok": 25},
            {"kode": "B003", "nama": "Minyak Goreng", "harga": 18000, "stok": 15},
            {"kode": "B004", "nama": "Telur", "harga": 28000, "stok": 10},
            {"kode": "B005", "nama": "Mi Instan", "harga": 3500, "stok": 50}
        ]
        simpan_stok(data_awal)
        return data_awal


# --- FUNGSI VALIDASI INPUT TEKS ---
def input_teks(pesan):
    while True:
        teks = input(pesan).strip()

        if teks != "":
            return teks
        else:
            print("Input tidak boleh kosong. Silakan masukkan kembali!")


# --- FUNGSI VALIDASI INPUT ANGKA ---
def input_angka(pesan, minimal=0):
    while True:
        masukan = input(pesan).strip()

        # isdigit() memastikan input terdiri dari angka bulat
        if masukan.isdigit():
            nilai = int(masukan)

            if nilai >= minimal:
                return nilai
            else:
                print("Nilai minimal yang diperbolehkan adalah", minimal)
        else:
            print("Input harus berupa bilangan bulat yang valid!")


# --- FUNGSI PENCARIAN BARANG ---
def cari_barang(kode):
    for i in range(len(stok)):
        if stok[i]["kode"] == kode:
            return i

    # Mengembalikan string jika barang tidak ditemukan, bukan -1
    return "tidak ada"


# --- FUNGSI MENAMPILKAN KATALOG BARANG ---
def tampilkan_katalog():
    print("\n" + "=" * 60)
    print("                 KATALOG BARANG MINIMARKET")
    print("=" * 60)

    if len(stok) == 0:
        print("Belum ada barang di dalam katalog.")
    else:
        print("No. | Kode  | Nama Barang       | Harga       | Stok")
        print("-" * 60)

        for i in range(len(stok)):
            barang = stok[i]
            print(
                str(i + 1) + ".  | " + barang["kode"] + " | "
                + barang["nama"] + " | Rp " + str(barang["harga"])
                + " | " + str(barang["stok"])
            )

    print("=" * 60)


# --- FUNGSI MENAMBAHKAN BARANG ---
def tambah_barang():
    print("\n--- TAMBAH BARANG ---")

    kode = input_teks("Masukkan kode barang: ").upper()

    # Memeriksa agar kode barang tidak digunakan dua kali
    if cari_barang(kode) != "tidak ada":
        print("Kode barang sudah digunakan. Barang tidak ditambahkan!")
        return

    nama = input_teks("Masukkan nama barang: ")
    harga = input_angka("Masukkan harga barang (Rp): ", 1)
    jumlah_stok = input_angka("Masukkan stok awal barang: ", 0)

    barang_baru = {
        "kode": kode,
        "nama": nama,
        "harga": harga,
        "stok": jumlah_stok
    }

    stok.append(barang_baru)
    simpan_stok(stok)

    print("Barang berhasil ditambahkan!")
    print("Kode  :", kode)
    print("Nama  :", nama)
    print("Harga : Rp", harga)
    print("Stok  :", jumlah_stok)


# --- FUNGSI KASIR / TRANSAKSI PEMBELIAN ---
def kasir():
    print("\n--- TRANSAKSI KASIR ---")

    if len(stok) == 0:
        print("Belum ada barang yang dapat dibeli.")
        return

    kode = input_teks("Masukkan kode barang: ").upper()
    indeks = cari_barang(kode)

    # SATPAM 1: Memeriksa apakah kode barang ditemukan
    if indeks == "tidak ada":
        print("Barang dengan kode", kode, "tidak ditemukan!")
        return

    jumlah_beli = input_angka("Masukkan jumlah beli: ", 1)
    barang = stok[indeks]

    # SATPAM 2: Memeriksa apakah stok mencukupi
    if barang["stok"] < jumlah_beli:
        print("Stok tidak mencukupi!")
        print("Sisa stok", barang["nama"], ":", barang["stok"])
        return

    # Menghitung total belanja dan PPN 11%
    total_belanja = barang["harga"] * jumlah_beli
    ppn = total_belanja * 0.11
    total_sebelum_pembulatan = total_belanja + ppn

    # Membulatkan total tagihan ke atas
    total_bayar = math.ceil(total_sebelum_pembulatan)

    # Membuat ID struk pembelian secara acak
    id_struk = "STRUK-" + str(random.randint(1000, 9999))

    # Mengambil tanggal dan waktu transaksi
    waktu_transaksi = datetime.datetime.now()

    # Mengurangi stok setelah kedua pemeriksaan berhasil
    barang["stok"] = barang["stok"] - jumlah_beli
    simpan_stok(stok)

    # Menampilkan struk pembelian
    print("\n" + "=" * 45)
    print("              STRUK PEMBELIAN")
    print("             MINIMARKET SEJAHTERA")
    print("=" * 45)
    print("ID Struk       :", id_struk)
    print("Kode Barang    :", barang["kode"])
    print("Nama Barang    :", barang["nama"])
    print("Harga Satuan   : Rp", barang["harga"])
    print("Jumlah Beli    :", jumlah_beli)
    print("Total Belanja  : Rp", total_belanja)
    print("PPN (11%)      : Rp", ppn)
    print("Total Bayar    : Rp", total_bayar)
    print("=" * 45)
    print("Stok tersisa   :", barang["stok"])
    print("Terima kasih telah berbelanja!")
    print("=" * 45)
    print("Waktu Transaksi:", waktu_transaksi.strftime("%d-%m-%Y %H:%M:%S"))
    print("=" * 45)


# --- PROGRAM UTAMA / MENU INTERAKTIF ---
stok = muat_stok()

while True:
    print("\n========================================")
    print("       SIMULASI KASIR MINIMARKET")
    print("========================================")
    print("1. Katalog")
    print("2. Tambah Barang")
    print("3. Beli (Kasir)")
    print("4. Tutup Toko")
    print("========================================")

    pilihan = input("Pilih menu (1-4): ").strip()

    if pilihan == "1":
        tampilkan_katalog()

    elif pilihan == "2":
        tambah_barang()

    elif pilihan == "3":
        kasir()

    elif pilihan == "4":
        print("\nToko telah ditutup. Terima kasih!")
        break

    else:
        print("Pilihan tidak valid! Masukkan pilihan 1 sampai 4.")
