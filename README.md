# Strukdat-Kelompok1-WarkopWalikota

Proyek Akhir Kelompok Mata Kuliah **Struktur Data (Python)** — Sistem Kasir & Manajemen Antrean Dapur **Warkop Walikota** berbasis CLI yang dibangun manual dari nol (*from scratch*) menggunakan OOP (`class` & `Node`).

## Pembagian Tugas Kelompok 1 (Tim 3 Anggota)

| Urutan | Nama | Peran | Modul & Spesifikasi Wajib Kelompok 1 | Class & Prefix |
| :---: | :--- | :--- | :--- | :--- |
| **1** | **Salman** | Katalog & Undo | **Modul 1:** Singly Linked List katalog menu & stok real-time, wajib method `salman_hapus_menu_habis()` (hapus node jika `stok == 0`).<br>**Modul 3A:** Stack manual (`push`/`pop`, pointer `top`) untuk fitur Undo item pesanan. | `SalmanMenuNode`, `SalmanMenuLinkedList`, `SalmanItemPesananNode`, `SalmanUndoStack` (`salman_`) |
| **2** | **Wahyu** | Dapur & Riwayat Struk | **Modul 2:** Priority Queue antrean dapur (`head` & `tail`) dengan *Priority Enqueue* — pesanan total **≥ 4 porsi** otomatis masuk paling depan.<br>**Modul 3B:** Doubly Linked List (`prev` & `next`) untuk navigasi riwayat struk lunas maju/mundur. | `WahyuAntreanNode`, `WahyuAntreanQueue`, `WahyuStrukNode`, `WahyuRiwayatDLL` (`wahyu_`) |
| **3** | **Sugiati** | Analitik & Laporan | **Modul 4:** **Bubble Sort manual** untuk mengurutkan menu berdasarkan **Harga Termurah (ASC)** dan mengurutkan transaksi berdasarkan **Omzet Terbesar (DESC)** saat opsi `TUTUP KASIR`, lalu menyimpan ke `laporan_warkop_walikota.txt`. | `SugiatiRekapMenu`, `SugiatiLaporanSorter` (`sugiati_`) |

## Kepatuhan Batasan Teknis

- Tidak menggunakan `list.sort()` maupun `sorted()`.
- Tidak menggunakan `dict` (`{}`), `set()`, `collections.deque`, `queue.Queue`, maupun `list.pop(0)`.
- Tidak menggunakan baris `import` apa pun (seluruh kode berada dalam 1 file tunggal `warkop_walikota.py`).
- Setiap `class` dan `method` diawali nama panggilan anggota pembuatnya (`Salman`/`salman_`, `Wahyu`/`wahyu_`, `Sugiati`/`sugiati_`).

## Data Master Menu Awal

| Kode | Nama Menu | Kategori | Harga Satuan | Stok Awal |
| :---: | :--- | :--- | ---: | :---: |
| 104 | Kopi Susu Gula Aren | Minuman | Rp 15.000 | 10 porsi |
| 102 | Es Teh Tarik | Minuman | Rp 12.000 | 8 porsi |
| 107 | Pisang Epe Cokelat Keju | Makanan | Rp 18.000 | 5 porsi |
| 101 | Jalangkote (isi 3) | Makanan | Rp 10.000 | 12 porsi |

## Cara Menjalankan

```bash
python warkop_walikota.py
```

Laporan penutupan kasir otomatis tersimpan ke `laporan_warkop_walikota.txt` saat memilih menu **14. TUTUP KASIR**.

## Panduan Commit Bertahap per Anggota (Minimal 2–3 Commit / Orang)

Gunakan repositori GitHub **Private** bernama **`Strukdat-Kelompok1-WarkopWalikota`** dan undang akun GitHub Dosen sebagai *Collaborator*. Berikut contoh urutan commit bertahap agar riwayat Git rapi sesuai modul masing-masing:

### Anggota 1 — Salman
1. `feat(modul1): buat SalmanMenuNode, tambah, cari, tampilkan katalog Singly Linked List`
2. `feat(modul1): tambah pengurangan stok real-time dan salman_hapus_menu_habis`
3. `feat(modul3a): implementasi SalmanUndoStack push/pop untuk fitur Undo pesanan`

### Anggota 2 — Wahyu
1. `feat(modul2): buat WahyuAntreanQueue dengan pointer head & tail (enqueue/dequeue/peek)`
2. `feat(modul2): tambah aturan Priority Enqueue total >= 4 porsi ke depan antrean`
3. `feat(modul3b): implementasi WahyuRiwayatDLL navigasi riwayat struk maju/mundur`

### Anggota 3 — Sugiati
1. `feat(modul4): implementasi Bubble Sort manual menu Harga Termurah (ASC)`
2. `feat(modul4): implementasi Bubble Sort manual omzet transaksi & rekap menu (DESC)`
3. `feat(modul4): tambah fitur TUTUP KASIR dan export laporan_warkop_walikota.txt`

## Titik Penanda *Live-Edit* Silang (Video Menit 04:30 – 07:00)

Di dalam `warkop_walikota.py`, cari komentar bertanda `[LIVE-EDIT ...]` agar mudah diubah di depan kamera:

- **`[LIVE-EDIT SALMAN]`** — Method `salman_hapus_menu_habis()`: ubah kondisi `curr.stok == 0` (misalnya menjadi `<= 2`).
- **`[LIVE-EDIT WAHYU]`** — Attribute `self.batas_prioritas = 4` di `WahyuAntreanQueue`: ubah syarat porsi Priority Enqueue (misalnya menjadi `3` atau `5`).
- **`[LIVE-EDIT SUGIATI]`** — Method `sugiati_bubble_sort_menu()`, `sugiati_bubble_sort_transaksi()`, dan `sugiati_bubble_sort_rekap_menu()`: balik arah pengurutan (`ascending=True` / `descending=True` atau operator `>` / `<`).

## Alur Singkat Video Presentasi (5 – 7 Menit, On-Cam)

- **00:00 – 04:30 (Bedah Pointer & Langkah Sorting):**
  - **Salman** (menu 1–8): tunjukkan pointer `head -> next -> None`, penghapusan node `stok == 0`, serta `push`/`pop` pointer `top` Stack Undo.
  - **Wahyu** (menu 9–12): masukkan pesanan `< 4` porsi lalu pesanan `>= 4` porsi untuk membedah pergeseran `head` & `tail`, lanjut `dequeue` ke DLL dan navigasi `prev`/`next`.
  - **Sugiati** (menu 13–14): tunjukkan log `[SWAP]` Bubble Sort menu termurah, jalankan `TUTUP KASIR`, lalu buka `laporan_warkop_walikota.txt`.
- **04:30 – 07:00 (Live-Edit Silang):** setiap anggota memodifikasi 1 baris `[LIVE-EDIT]` pada modul milik rekannya, lalu menjalankan ulang `warkop_walikota.py`.
