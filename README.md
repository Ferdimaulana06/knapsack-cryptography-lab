# Knapsack Cryptography Lab

Proyek pembelajaran Python untuk memahami **Knapsack Problem**, **Subset Sum Problem**, dan demonstrasi **Merkle–Hellman Knapsack Cryptosystem**.

Proyek ini dibuat untuk pembelajaran dan demonstrasi di kelas. Program-program di dalamnya bukan implementasi kriptografi yang aman untuk melindungi data sungguhan.

## Daftar Isi

1. [Gambaran Proyek](#gambaran-proyek)
2. [Struktur Folder](#struktur-folder)
3. [Persiapan dan Instalasi](#persiapan-dan-instalasi)
4. [Menjalankan Program](#menjalankan-program)
5. [Penjelasan Setiap Program](#penjelasan-setiap-program)
6. [Perbandingan Ketiga Program](#perbandingan-ketiga-program)
7. [Analisis Kelemahan](#analisis-kelemahan)
8. [Keterbatasan dan Catatan Keamanan](#keterbatasan-dan-catatan-keamanan)
9. [Troubleshooting](#troubleshooting)
10. [Referensi](#referensi)

---

## Gambaran Proyek

Proyek ini berisi tiga program Python yang saling berhubungan, tetapi memiliki tujuan yang berbeda.

| File | Materi | Tujuan |
|---|---|---|
| `knapsack_01.py` | 0/1 Knapsack | Memilih kombinasi barang dengan nilai maksimum tanpa melewati kapasitas. |
| `subset_sum.py` | Subset Sum | Mencari kombinasi angka yang jumlahnya tepat sama dengan target. |
| `merkle_hellman.py` | Merkle–Hellman | Mendemonstrasikan pembentukan kunci, enkripsi, dan dekripsi berbasis Subset Sum. |

Urutan belajar yang disarankan adalah menjalankan `knapsack_01.py`, kemudian `subset_sum.py`, dan terakhir `merkle_hellman.py`.

### Konsep utama

- **Knapsack Problem** adalah masalah optimasi pemilihan objek berdasarkan bobot dan nilai dengan batas kapasitas tertentu.
- **0/1 Knapsack** berarti setiap objek hanya dapat dipilih satu kali atau tidak dipilih.
- **Subset Sum Problem** mencari subset dari sekumpulan angka yang jumlahnya sama dengan nilai target.
- **Superincreasing sequence** adalah deret bilangan positif yang setiap elemennya lebih besar daripada jumlah seluruh elemen sebelumnya.
- **Merkle–Hellman** adalah sistem kriptografi kunci publik historis yang menggunakan transformasi modular dari deret superincreasing.

## Struktur Folder

Struktur proyek utama yang disarankan:

```text
knapsack-cryptography-lab/
├── README.md
├── knapsack_01.py
├── subset_sum.py
├── merkle_hellman.py
└── reference-wizardkids/       # Opsional: repository referensi dari GitHub
```

Folder `reference-wizardkids/` merupakan kode eksternal yang diunduh terpisah. README ini mendokumentasikan **tiga program yang dibuat sendiri** (`knapsack_01.py`, `subset_sum.py`, dan `merkle_hellman.py`). Kode referensi tidak diubah oleh proyek ini dan tidak diperlukan untuk menjalankan ketiga program tersebut.

## Persiapan dan Instalasi

### 1. Perangkat yang dibutuhkan

- Windows 10/11 atau sistem operasi lain yang dapat menjalankan Python.
- Visual Studio Code.
- Python 3.8 atau lebih baru (disarankan Python 3.10 atau lebih baru).
- Ekstensi **Python** dari Microsoft pada VS Code.
- Pylance dari Microsoft (opsional, untuk bantuan penulisan kode dan pemeriksaan kesalahan).

### 2. Memeriksa Python

Buka terminal VS Code melalui menu **Terminal → New Terminal**, lalu jalankan:

```powershell
python --version
```

Jika perintah `python` tidak dikenali, coba:

```powershell
py --version
```

Pastikan terminal menampilkan versi Python, misalnya `Python 3.13.x`.

### 3. Membuka folder proyek

1. Buat folder bernama `knapsack-cryptography-lab`.
2. Buka VS Code.
3. Pilih **File → Open Folder**.
4. Pilih folder `knapsack-cryptography-lab`.
5. Buat atau letakkan ketiga file Python di dalam folder tersebut.

### 4. Memasang ekstensi VS Code

1. Tekan `Ctrl + Shift + X` untuk membuka Extensions.
2. Cari ekstensi **Python** yang diterbitkan oleh Microsoft, lalu pilih **Install**.
3. (Opsional) Cari dan pasang **Pylance** dari Microsoft.

### 5. Memilih Python Interpreter

1. Tekan `Ctrl + Shift + P`.
2. Cari `Python: Select Interpreter`.
3. Pilih instalasi Python yang sudah diperiksa pada langkah sebelumnya.

### 6. Apakah perlu memasang library tambahan?

Tidak. Ketiga program buatan sendiri hanya menggunakan modul bawaan Python:

- `itertools` pada `knapsack_01.py` dan `subset_sum.py`.
- `math` pada `merkle_hellman.py`.

Karena itu, ketiga program dapat dijalankan tanpa `pip install` atau library eksternal.

## Menjalankan Program

Pastikan terminal VS Code berada di folder utama proyek, yaitu folder yang berisi ketiga file `.py`.

### Menjalankan 0/1 Knapsack

```powershell
python knapsack_01.py
```

Alternatif jika perintah `python` tidak tersedia:

```powershell
py knapsack_01.py
```

### Menjalankan Subset Sum

```powershell
python subset_sum.py
```

Atau:

```powershell
py subset_sum.py
```

### Menjalankan Merkle–Hellman

```powershell
python merkle_hellman.py
```

Atau:

```powershell
py merkle_hellman.py
```

Saat program Merkle–Hellman meminta input, masukkan pesan biner sepanjang lima bit, misalnya:

```text
10110
```

Pesan hanya boleh berisi karakter `0` dan `1`, serta panjangnya harus sama dengan jumlah elemen kunci publik, yaitu lima bit.

---

## Penjelasan Setiap Program

## 1. `knapsack_01.py` — 0/1 Knapsack

### Tujuan

Program mencari kombinasi barang dengan **total nilai paling tinggi** tanpa membuat total berat melebihi kapasitas tas.

### Data bawaan

| Barang | Berat | Nilai |
|---|---:|---:|
| Apel | 2 kg | 3 poin |
| Buku | 3 kg | 5 poin |
| Bola | 4 kg | 6 poin |

Kapasitas tas adalah `5 kg`.

### Cara kerja

1. Program menyimpan daftar barang beserta berat dan nilainya.
2. `itertools.product([0, 1], repeat=len(items))` menghasilkan seluruh kemungkinan pilihan.
3. Bit `1` berarti barang dipilih, sedangkan bit `0` berarti barang tidak dipilih.
4. Program menghitung total berat dan total nilai setiap kombinasi.
5. Kombinasi yang beratnya melebihi kapasitas diberi status `MELEBIHI`.
6. Dari kombinasi yang memenuhi kapasitas, program menyimpan kombinasi dengan nilai tertinggi.

### Contoh menjalankan

```powershell
python knapsack_01.py
```

### Hasil yang diharapkan

Program memeriksa delapan kemungkinan untuk tiga barang dan memperoleh solusi terbaik:

```text
Barang terpilih: Apel, Buku
Total berat   : 5 kg
Total nilai   : 8 poin
```

Kode `110` berarti Apel dipilih (`1`), Buku dipilih (`1`), dan Bola tidak dipilih (`0`).

### Mengubah data percobaan

Ubah kapasitas pada bagian:

```python
capacity = 5
```

Ubah daftar barang pada bagian:

```python
items = [
    {"name": "Apel", "weight": 2, "value": 3},
    {"name": "Buku", "weight": 3, "value": 5},
    {"name": "Bola", "weight": 4, "value": 6}
]
```

Setiap barang dalam program ini hanya dapat dipilih satu kali. Itulah alasan modelnya disebut 0/1 Knapsack.

## 2. `subset_sum.py` — Subset Sum Problem

### Tujuan

Program mencari seluruh kombinasi angka yang jumlahnya **tepat sama dengan target**.

### Data bawaan

```python
numbers = [2, 3, 5, 7]
target = 10
```

### Cara kerja

1. Program menyimpan sekumpulan angka dan target penjumlahan.
2. `itertools.product([0, 1], repeat=len(numbers))` menghasilkan seluruh kombinasi pemilihan angka.
3. Bit `1` berarti angka dipilih; bit `0` berarti angka dilewati.
4. Fungsi `sum()` menghitung jumlah angka yang dipilih.
5. Jika total sama dengan target, kombinasi tersebut disimpan sebagai solusi.
6. Setelah seluruh kombinasi diperiksa, program menampilkan semua solusi yang ditemukan.

### Contoh menjalankan

```powershell
python subset_sum.py
```

### Hasil yang diharapkan

Untuk angka `[2, 3, 5, 7]` dan target `10`, program menemukan dua solusi:

```text
Solusi 1: 3 + 7 = 10
Solusi 2: 2 + 3 + 5 = 10
```

Kode pilihan untuk solusi pertama adalah `0101`, sedangkan solusi kedua adalah `1110`, mengikuti urutan angka `[2, 3, 5, 7]`.

### Mengubah data percobaan

Ubah daftar angka dan target pada bagian awal file:

```python
numbers = [2, 3, 5, 7]
target = 10
```

Contoh percobaan lain:

```python
numbers = [1, 4, 6, 9]
target = 10
```

Program akan mencari kombinasi baru berdasarkan data tersebut.

## 3. `merkle_hellman.py` — Merkle–Hellman Knapsack Cryptosystem

### Tujuan

Program mendemonstrasikan satu siklus Merkle–Hellman sederhana, meliputi:

1. Pemeriksaan deret superincreasing.
2. Pembentukan kunci publik dari kunci privat.
3. Enkripsi pesan biner.
4. Pencarian invers modular.
5. Dekripsi ciphertext.
6. Pemeriksaan apakah pesan hasil dekripsi sama dengan pesan awal.

### Parameter contoh

```python
private_key = [2, 3, 7, 14, 30]
q = 61
r = 17
```

Deret privat tersebut bersifat superincreasing karena setiap elemen lebih besar daripada jumlah elemen sebelumnya:

- `3 > 2`
- `7 > 2 + 3`
- `14 > 2 + 3 + 7`
- `30 > 2 + 3 + 7 + 14`

Jumlah semua elemen privat adalah `56`, sehingga `q = 61` lebih besar dari jumlah tersebut. Selain itu, `gcd(17, 61) = 1`, sehingga pengali memiliki invers modular terhadap modulus.

### Pembentukan kunci publik

Rumus:

```math
b_i = (r \times w_i) \bmod q
```

Dengan `r = 17` dan `q = 61`, hasil kunci publik adalah:

```text
Private key : [2, 3, 7, 14, 30]
Public key  : [34, 51, 58, 55, 22]
```

### Enkripsi

Rumus enkripsi:

```math
C = \sum_{i=1}^{n} m_i b_i
```

$m_i$ adalah bit pesan dan $b_i$ adalah elemen kunci publik pada posisi yang sama. Jika bit bernilai `1`, elemen kunci publik dijumlahkan. Jika bit bernilai `0`, elemen tersebut dilewati.

Contoh pesan:

```text
10110
```

Perhitungannya:

```text
(1 × 34) + (0 × 51) + (1 × 58) + (1 × 55) + (0 × 22)
= 34 + 58 + 55
= 147
```

Jadi ciphertext adalah `147`.

### Dekripsi

Pertama, program mencari invers modular dari `r` terhadap `q`:

```math
17 \times 18 \bmod 61 = 1
```

Dengan demikian, invers modularnya adalah `18`.

Selanjutnya:

```math
C' = (C \times r^{-1}) \bmod q
```

Untuk ciphertext `147`:

```math
C' = (147 \times 18) \bmod 61 = 23
```

Program kemudian mencari subset dari deret privat `[2, 3, 7, 14, 30]` yang jumlahnya `23`. Karena deret privat bersifat superincreasing, program menggunakan pendekatan Greedy dari elemen terbesar ke terkecil:

```text
23 - 14 = 9
9 - 7   = 2
2 - 2   = 0
```

Elemen yang dipilih adalah `2`, `7`, dan `14`. Jika keputusan tersebut dikembalikan ke urutan deret privat semula, bitnya adalah `10110`.

### Menjalankan program

```powershell
python merkle_hellman.py
```

Saat muncul permintaan input, masukkan:

```text
10110
```

Hasil utama yang diharapkan:

```text
Public Key      : [34, 51, 58, 55, 22]
Ciphertext      : 147
Invers modular  : 18
Hasil modulo    : 23
Pesan hasil     : 10110
Berhasil! Pesan asli berhasil dikembalikan.
```

### Percobaan kedua

Masukkan:

```text
01010
```

Hasil yang diharapkan:

```text
Ciphertext      : 106
Invers modular  : 18
Hasil perkalian : 1908
Hasil modulo    : 17
Pesan hasil     : 01010
```

**Catatan:** nilai ciphertext tidak harus lebih kecil dari `q`. Pada contoh pertama ciphertext `147` lebih besar daripada `61`, dan ini tetap sesuai dengan skema. Proses dekripsi menggunakan hasil perkalian modulo untuk memperoleh kembali jumlah subset pada deret privat.

---

## Perbandingan Ketiga Program

Ketiga program mempunyai hubungan materi, tetapi menyelesaikan masalah yang berbeda.

| Aspek | `knapsack_01.py` | `subset_sum.py` | `merkle_hellman.py` |
|---|---|---|---|
| Masukan utama | Barang, bobot, nilai, kapasitas | Daftar angka dan target | Pesan biner dan parameter kunci |
| Tujuan | Mencari nilai maksimum | Mencari jumlah yang tepat | Menyandikan dan mengembalikan pesan |
| Aturan hasil | Total bobot tidak melebihi kapasitas | Total angka sama dengan target | Penjumlahan elemen kunci publik sesuai bit pesan |
| Representasi pilihan | Bit `0` dan `1` | Bit `0` dan `1` | Bit pesan `0` dan `1` |
| Pendekatan utama | Memeriksa seluruh kombinasi | Memeriksa seluruh kombinasi | Transformasi modular dan Greedy pada deret privat |
| Keluaran | Kombinasi barang terbaik | Semua subset yang cocok | Ciphertext dan pesan hasil dekripsi |
| Hubungan dengan kriptografi | Dasar pemahaman masalah pemilihan | Dasar matematis yang berkaitan dengan Merkle–Hellman | Demonstrasi kriptosistem Knapsack historis |

### Perbedaan yang perlu diingat

- **0/1 Knapsack** mencari kombinasi dengan nilai paling besar, selama bobot tidak melewati kapasitas.
- **Subset Sum** mencari kombinasi angka yang jumlahnya tepat sama dengan target.
- **Merkle–Hellman** menggunakan ide Subset Sum dalam skema enkripsi dan dekripsi dengan kunci publik dan privat.

Jadi, ketiganya saling berkaitan, tetapi bukan algoritma yang mempunyai tujuan identik.

## Analisis Kelemahan

Analisis dibagi menjadi dua kelompok agar tidak mencampur kelemahan kode program dengan kelemahan konsep kriptografinya.

### A. Kelemahan implementasi program buatan sendiri

#### 1. `knapsack_01.py`

| Kelemahan | Dampak atau penjelasan |
|---|---|
| Memeriksa seluruh kombinasi | Jumlah kombinasi bertambah secara eksponensial, yaitu `2^n`. Program akan semakin lambat ketika jumlah barang meningkat. |
| Data ditentukan di dalam kode | Pengguna perlu mengubah bagian `items` dan `capacity` secara manual untuk mengganti soal. |
| Belum ada validasi data barang | Program belum memeriksa secara khusus apakah bobot dan nilai yang dimasukkan valid, misalnya bobot negatif. |
| Hanya mengambil satu solusi terbaik | Jika ada beberapa kombinasi dengan nilai maksimum yang sama, program menyimpan solusi pertama yang ditemukan karena menggunakan perbandingan `>`. |

**Saran pengembangan:** tambahkan input interaktif, validasi bobot dan nilai, serta opsi menampilkan semua solusi optimal. Untuk jumlah barang yang lebih besar, pertimbangkan pendekatan Dynamic Programming.

#### 2. `subset_sum.py`

| Kelemahan | Dampak atau penjelasan |
|---|---|
| Memeriksa seluruh kombinasi | Kompleksitas pencarian bertambah secara eksponensial, yaitu `2^n`. |
| Angka dan target ditentukan di dalam kode | Pengguna harus mengubah variabel `numbers` dan `target` secara manual. |
| Belum ada validasi masukan | Program belum memeriksa secara khusus apakah daftar angka dan target sesuai dengan batasan soal. |
| Menampilkan semua solusi | Jika jumlah solusi sangat banyak, keluaran terminal dapat menjadi panjang. |

**Saran pengembangan:** tambahkan input interaktif, validasi bilangan, batas ukuran masukan, dan opsi hanya menampilkan solusi pertama. Untuk kebutuhan tertentu, pendekatan Dynamic Programming atau algoritma lain dapat dipelajari sebagai perbandingan.

#### 3. `merkle_hellman.py`

| Kelemahan | Dampak atau penjelasan |
|---|---|
| Parameter kunci tetap | Deret privat, modulus, dan pengali sudah ditulis langsung di dalam kode sehingga tidak ada proses pembangkitan kunci baru secara acak. |
| Kunci privat ditampilkan | Program menampilkan deret privat, `q`, dan `r` ke terminal. Ini hanya boleh dilakukan untuk demonstrasi, bukan penggunaan nyata. |
| Pesan dibatasi lima bit | Panjang pesan harus sama dengan jumlah elemen kunci privat, yaitu lima bit. Program belum mengubah teks menjadi bit atau memecah pesan panjang menjadi beberapa blok. |
| Invers modular dicari dengan pencarian sederhana | Fungsi `modular_inverse()` mencoba kandidat satu per satu. Cara ini cukup untuk angka kecil, tetapi tidak efisien untuk modulus besar. |
| Tidak ada autentikasi pesan | Program tidak menyediakan mekanisme untuk memastikan ciphertext berasal dari pengirim yang sah atau belum diubah. |
| Tidak ada pengamanan kunci | Kunci privat ditulis di kode sumber dan tidak dienkripsi atau dilindungi dengan mekanisme penyimpanan kunci. |
| Format pesan sangat sederhana | Program hanya menerima deretan karakter `0` dan `1`, bukan teks umum atau berkas. |

**Saran pengembangan:** pisahkan proses pembangkitan kunci, enkripsi, dan dekripsi; gunakan input yang tervalidasi; jangan mencetak atau menyimpan kunci privat secara terbuka; dan pelajari Extended Euclidean Algorithm untuk mencari invers modular dengan lebih efisien. Perbaikan implementasi tersebut tidak menghilangkan kelemahan dasar algoritma Merkle–Hellman.

### B. Kelemahan algoritma Merkle–Hellman

Kelemahan ini berbeda dari kesalahan pemrograman. Walaupun kode dibuat lebih rapi, input divalidasi, dan invers modular dihitung dengan metode yang lebih cepat, **Merkle–Hellman versi dasar tetap tidak aman**.

Alasan utamanya adalah struktur kunci publiknya masih memiliki hubungan matematis dengan deret superincreasing privat. Struktur tersebut dapat dimanfaatkan dalam serangan kriptanalisis.

Adi Shamir mempublikasikan serangan terhadap varian dasar Merkle–Hellman yang menunjukkan bahwa sistem tersebut dapat dipecahkan dalam waktu polinomial. Hasil konferensinya dipresentasikan pada FOCS 1982 dan versi jurnalnya diterbitkan pada 1984.

Referensi jurnal:

> Shamir, A. (1984). A Polynomial-Time Algorithm for Breaking the Basic Merkle–Hellman Cryptosystem. *IEEE Transactions on Information Theory*, 30(5), 699–704. https://doi.org/10.1109/TIT.1984.1056964

**Penting:** hal tersebut tidak berarti semua persoalan Subset Sum mudah diselesaikan. Serangan tersebut ditujukan pada konstruksi kriptografi Merkle–Hellman dasar, bukan bukti bahwa seluruh variasi Knapsack atau seluruh instance Subset Sum dapat diselesaikan dengan mudah.

### C. Mengapa angka contoh kita tidak aman?

Contoh proyek menggunakan:

```text
Private key : [2, 3, 7, 14, 30]
q           : 61
r           : 17
Public key  : [34, 51, 58, 55, 22]
```

Angkanya sengaja sangat kecil agar semua perhitungan dapat dilakukan secara manual di kelas. Konfigurasi ini tidak ditujukan untuk keamanan. Selain rentan terhadap kelemahan dasar skema, ruang pesan yang hanya lima bit juga sangat kecil.

### D. Ringkasan analisis untuk presentasi

| Jenis kelemahan | Contoh pada proyek | Kesimpulan |
|---|---|---|
| Efisiensi | Brute force pada 0/1 Knapsack dan Subset Sum | Tidak cocok untuk jumlah elemen yang besar. |
| Validasi | Data dan parameter belum seluruhnya divalidasi | Program dapat diperkuat dari sisi rekayasa perangkat lunak. |
| Pengelolaan kunci | Kunci privat ditulis dan ditampilkan | Tidak aman untuk penggunaan nyata. |
| Batas fungsi | Merkle–Hellman hanya memproses lima bit | Belum praktis untuk pesan umum. |
| Keamanan algoritma | Konstruksi Merkle–Hellman dasar dapat diserang | Tidak layak digunakan untuk enkripsi modern. |

## Keterbatasan dan Catatan Keamanan

1. Semua contoh angka dan pesan pada proyek ini dibuat kecil agar mudah dihitung dan dijelaskan saat presentasi.
2. Program Merkle–Hellman hanya merupakan simulasi pendidikan, bukan implementasi kriptografi yang siap digunakan.
3. Jangan menggunakan program ini untuk menyimpan kata sandi, melindungi dokumen, atau mengirim informasi rahasia.
4. Keberhasilan enkripsi dan dekripsi hanya menunjukkan bahwa implementasi mengikuti contoh matematis. Hal tersebut bukan bukti keamanan kriptografi.
5. Untuk aplikasi nyata, gunakan protokol dan pustaka kriptografi modern yang telah ditinjau secara luas, bukan merancang sistem enkripsi sendiri berdasarkan Merkle–Hellman.

## Troubleshooting

### `python` tidak dikenali

Coba gunakan:

```powershell
py knapsack_01.py
py subset_sum.py
py merkle_hellman.py
```

Jika Python belum terpasang atau launcher `py` juga tidak tersedia, pasang Python terlebih dahulu dan pastikan instalasinya terdeteksi oleh terminal.

### `can't open file` atau file tidak ditemukan

Pastikan terminal berada di folder proyek yang berisi file Python. Pada PowerShell, periksa lokasi dan isi folder dengan:

```powershell
Get-Location
Get-ChildItem
```

Jika perlu, buka kembali folder proyek melalui **File → Open Folder** di VS Code.

### Pesan Merkle–Hellman ditolak

Program mengharuskan pesan terdiri dari tepat lima karakter `0` atau `1`. Contoh yang valid:

```text
10110
01010
00000
11111
```

Contoh yang tidak valid:

```text
1011       # hanya empat bit
10210      # terdapat angka selain 0 dan 1
HELLO      # bukan pesan biner
```

### Tidak perlu memasang `click` atau `rich` untuk tiga file buatan sendiri

Ketiga file utama proyek ini tidak menggunakan library tersebut. `click` dan `rich` hanya relevan untuk repository referensi eksternal yang disimpan terpisah.

---

## Referensi

1. Shamir, A. (1984). A Polynomial-Time Algorithm for Breaking the Basic Merkle–Hellman Cryptosystem. *IEEE Transactions on Information Theory*, 30(5), 699–704. https://doi.org/10.1109/TIT.1984.1056964
2. Shamir, A. (1982). A Polynomial Time Algorithm for Breaking the Basic Merkle-Hellman Cryptosystem. *23rd Annual Symposium on Foundations of Computer Science*. https://doi.org/10.1109/SFCS.1982.5
3. Python Software Foundation. *Python Standard Library — itertools*. https://docs.python.org/3/library/itertools.html
4. Python Software Foundation. *Python Standard Library — math*. https://docs.python.org/3/library/math.html

---

**Status proyek:** materi dan program dibuat untuk pembelajaran algoritma Knapsack dan pengantar kriptografi Merkle–Hellman. Program eksternal dari GitHub disimpan terpisah sebagai bahan pembanding dan tidak dimodifikasi oleh README ini.
