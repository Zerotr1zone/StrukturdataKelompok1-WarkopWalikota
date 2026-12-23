# ==============================================================================
# PROYEK AKHIR KELOMPOK — MATA KULIAH STRUKTUR DATA (PYTHON)
# Studi Kasus : Sistem Kasir & Manajemen Antrean Dapur "Warkop Walikota"
# Kelompok    : Kelompok 1 (Tim 3 Anggota)
# Nama File   : warkop_walikota.py
# ==============================================================================
# PEMBAGIAN MODUL ANGGOTA:
#   1. Anggota 1 — Salman (Katalog & Undo)
#      - Modul 1  : Singly Linked List Katalog Menu & Stok
#                   (Wajib Kelompok 1: method salman_hapus_menu_habis())
#      - Modul 3A : Stack Manual Fitur Undo Item (push / pop)
#      - Prefix   : Salman / salman_
#
#   2. Anggota 2 — Wahyu (Dapur & Riwayat Struk)
#      - Modul 2  : Priority Queue Antrean Dapur (pointer head & tail)
#                   (Wajib Kelompok 1: Priority Enqueue total >= 4 porsi ke depan)
#      - Modul 3B : Doubly Linked List Riwayat Struk Lunas (prev & next)
#      - Prefix   : Wahyu / wahyu_
#
#   3. Anggota 3 — Sugiati (Analitik & Laporan)
#      - Modul 4  : Bubble Sort Manual (Menu Harga Termurah & Omzet Terbesar)
#                   + File I/O laporan_warkop_walikota.txt saat TUTUP KASIR
#      - Prefix   : Sugiati / sugiati_
#
# KEPATUHAN BATASAN SINTAKS:
#   - Tanpa baris pustaka eksternal maupun bawaan (NOL baris impor)
#   - Tanpa fungsi pengurutan instan Python
#   - Tanpa dict, set, deque, queue, maupun pop(0)
#   - Seluruh ADT dibangun manual menggunakan class & pointer antar-Node
# ==============================================================================


# ==============================================================================
# MODUL 1 & MODUL 3A — ANGGOTA 1: SALMAN
# Singly Linked List Katalog Menu + Stack Manual Fitur Undo
# ==============================================================================

class SalmanMenuNode:
    """Node untuk Singly Linked List Katalog Menu (pointer next)."""

    def __init__(self, kode, nama, kategori, harga, stok):
        self.kode = kode
        self.nama = nama
        self.kategori = kategori
        self.harga = harga
        self.stok = stok
        self.next = None


class SalmanMenuLinkedList:
    """Singly Linked List katalog menu & manajemen stok real-time (Salman)."""

    def __init__(self):
        self.head = None

    def salman_inisialisasi_menu_awal(self):
        """Memuat 4 data master menu awal sesuai instruksi tugas."""
        self.salman_tambah_menu(104, "Kopi Susu Gula Aren", "Minuman", 15000, 10, tampilkan_info=False)
        self.salman_tambah_menu(102, "Es Teh Tarik", "Minuman", 12000, 8, tampilkan_info=False)
        self.salman_tambah_menu(107, "Pisang Epe Cokelat Keju", "Makanan", 18000, 5, tampilkan_info=False)
        self.salman_tambah_menu(101, "Jalangkote (isi 3)", "Makanan", 10000, 12, tampilkan_info=False)

    def salman_cari_menu(self, kode):
        """Mencari node menu berdasarkan kode dengan traversal head -> next."""
        curr = self.head
        while curr is not None:
            if curr.kode == kode:
                return curr
            curr = curr.next
        return None

    def salman_tambah_menu(self, kode, nama, kategori, harga, stok, tampilkan_info=True):
        """Menambahkan node menu baru ke akhir Singly Linked List."""
        if self.salman_cari_menu(kode) is not None:
            if tampilkan_info:
                print(f"[GAGAL] Kode menu {kode} sudah ada di katalog.")
            return False

        node_baru = SalmanMenuNode(kode, nama, kategori, harga, stok)

        if self.head is None:
            self.head = node_baru
            if tampilkan_info:
                print(f"[POINTER] head -> Node({kode}: {nama})")
        else:
            curr = self.head
            while curr.next is not None:
                curr = curr.next
            curr.next = node_baru
            if tampilkan_info:
                print(f"[POINTER] Node({curr.kode}).next -> Node({kode}: {nama}) -> None")

        if tampilkan_info:
            print(f"[OK] Menu '{nama}' berhasil ditambahkan ke katalog.")
        return True

    def salman_tampilkan_katalog(self):
        """Menampilkan seluruh node katalog menu dan rantai pointer next."""
        print("\n" + "=" * 72)
        print("KATALOG MENU WARKOP WALIKOTA (SINGLY LINKED LIST - SALMAN)")
        print("=" * 72)

        if self.head is None:
            print("  (Katalog menu kosong)")
            print("=" * 72)
            return

        print(f"{'Kode':<6} | {'Nama Menu':<26} | {'Kategori':<10} | {'Harga':>10} | {'Stok':>6}")
        print("-" * 72)

        curr = self.head
        rantai = "head"
        while curr is not None:
            harga_teks = f"Rp {curr.harga:,.0f}".replace(",", ".")
            print(f"{curr.kode:<6} | {curr.nama:<26} | {curr.kategori:<10} | {harga_teks:>10} | {curr.stok:>6}")
            rantai = rantai + f" -> [{curr.kode}|stok:{curr.stok}]"
            curr = curr.next

        rantai = rantai + " -> None"
        print("-" * 72)
        print(f"Rantai Pointer: {rantai}")
        print("=" * 72)