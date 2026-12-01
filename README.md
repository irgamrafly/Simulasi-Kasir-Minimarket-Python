# 🛒 Simulasi Kasir Minimarket Berbasis Python

Program **Simulasi Kasir Minimarket** merupakan aplikasi berbasis terminal yang dibuat menggunakan bahasa pemrograman Python. Program ini dirancang untuk mensimulasikan proses operasional kasir minimarket, mulai dari pengelolaan katalog barang, penambahan produk, hingga transaksi pembelian.

Program ini juga menerapkan penyimpanan data secara persisten menggunakan file JSON, sehingga perubahan stok barang tetap tersimpan meskipun program ditutup dan dijalankan kembali.

## ✨ Fitur Utama

1. **Katalog Barang**  
   Menampilkan daftar barang yang tersedia beserta kode, nama, harga, dan jumlah stok.

2. **Tambah Barang**  
   Memungkinkan pengguna menambahkan barang baru dengan validasi kode agar tidak terjadi duplikasi.

3. **Transaksi Kasir**  
   Memproses pembelian berdasarkan kode barang dan jumlah pembelian yang dimasukkan pengguna.

4. **Validasi Input**  
   Memastikan input teks tidak kosong serta input angka sesuai dengan ketentuan yang ditetapkan.

5. **Pengecekan Stok**  
   Memastikan barang tersedia dan jumlah stok mencukupi sebelum transaksi diproses.

6. **Perhitungan PPN 11%**  
   Menghitung pajak pertambahan nilai sebesar 11% dari total belanja dan membulatkan total pembayaran ke atas menggunakan `math.ceil()`.

7. **Pembuatan Struk Pembelian**  
   Menghasilkan struk transaksi yang berisi ID struk acak, informasi barang, jumlah pembelian, total belanja, PPN, dan waktu transaksi.

8. **Penyimpanan Data JSON**  
   Menyimpan dan memuat data barang secara otomatis menggunakan file `stok_minimarket.json`, sehingga perubahan data tidak hilang ketika program ditutup.

## 🛠️ Teknologi dan Modul

Program ini menggunakan bahasa pemrograman dan modul bawaan Python berikut:

| Modul | Fungsi |
|---|---|
| `json` | Menyimpan dan membaca data barang dalam format JSON. |
| `random` | Menghasilkan ID struk transaksi secara acak. |
| `math` | Membulatkan total pembayaran menggunakan `ceil()`. |
| `datetime` | Mengambil dan menampilkan waktu transaksi. |
| `os` | Memeriksa keberadaan file penyimpanan data. |

## 📂 Struktur File

```text
Simulasi-Kasir-Minimarket-Python/
│
├── kasir_minimarket.py
├── stok_minimarket.json
└── README.md
```

Keterangan:
- `kasir_minimarket.py` : File utama yang berisi seluruh kode program.
- `stok_minimarket.json` : File penyimpanan data barang dan stok minimarket.
- `README.md` : Dokumentasi repository.

*Catatan: File JSON akan dibuat secara otomatis ketika program pertama kali dijalankan apabila file tersebut belum tersedia.*

## 🚀 Cara Menjalankan Program

**1. Clone Repository**

```bash
git clone https://github.com/username/Simulasi-Kasir-Minimarket-Python.git
```

**2. Masuk ke Folder Repository**

```bash
cd Simulasi-Kasir-Minimarket-Python
```

**3. Jalankan Program**

```bash
python kasir_minimarket.py
```

Pastikan Python sudah terinstal pada perangkat.

## 📋 Tampilan Menu Program

```text
========================================
       SIMULASI KASIR MINIMARKET
========================================
1. Katalog
2. Tambah Barang
3. Beli (Kasir)
4. Tutup Toko
========================================
Pilih menu (1-4):
```

## 📚 Konsep Pemrograman yang Digunakan

Program ini menerapkan beberapa konsep dasar pemrograman Python, yaitu:

- Variabel dan tipe data.
- List dan dictionary.
- Percabangan menggunakan `if`, `elif`, dan `else`.
- Perulangan menggunakan `while` dan `for`.
- Fungsi (`def`) dan parameter.
- Validasi input pengguna.
- Pengolahan file JSON.
- Penggunaan modul bawaan Python.
- Pengolahan tanggal dan waktu.
- Operasi aritmatika dan perhitungan pajak.

## 🎯 Tujuan Proyek

Proyek ini dibuat sebagai sarana pembelajaran dan penerapan konsep dasar algoritma dan pemrograman menggunakan Python, khususnya dalam membangun program sederhana yang memiliki fitur pengelolaan data, validasi input, transaksi, dan penyimpanan data secara persisten.

---

**Language:** Python  
**Data Storage:** JSON  
**Project Type:** Console-Based Application
