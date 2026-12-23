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
    
    def salman_kurangi_stok(self, kode, jumlah):
        """Mengurangi stok node menu secara real-time saat item diinput ke pesanan."""
        node = self.salman_cari_menu(kode)
        if node is None:
            print(f"[GAGAL] Menu dengan kode {kode} tidak ditemukan.")
            return None
        if jumlah <= 0:
            print("[GAGAL] Jumlah porsi harus lebih dari 0.")
            return None
        if node.stok < jumlah:
            print(f"[GAGAL] Stok '{node.nama}' tidak cukup (sisa stok: {node.stok} porsi).")
            return None

        node.stok = node.stok - jumlah
        print(f"[STOK] '{node.nama}' berkurang {jumlah} porsi -> sisa stok: {node.stok} porsi.")
        return node

    def salman_kembalikan_stok(self, kode, nama, kategori, harga, jumlah):
        """Mengembalikan stok node menu saat item dibatalkan (Undo Stack)."""
        node = self.salman_cari_menu(kode)
        if node is not None:
            node.stok = node.stok + jumlah
            print(f"[STOK] Undo berhasil: stok '{node.nama}' kembali +{jumlah} -> {node.stok} porsi.")
        else:
            # Jika node sempat terhapus oleh salman_hapus_menu_habis(), sisipkan kembali
            self.salman_tambah_menu(kode, nama, kategori, harga, jumlah, tampilkan_info=False)
            print(f"[STOK] Node '{nama}' sebelumnya terhapus; dikembalikan ke katalog (stok: {jumlah}).")

    def salman_hapus_menu_habis(self):
        """
        [FITUR WAJIB KELOMPOK 1 — MODUL 1]
        Menghapus seluruh node menu dari Singly Linked List jika stok == 0.
        """
        print("\n--- PROSES HAPUS MENU HABIS (SINGLY LINKED LIST) ---")
        if self.head is None:
            print("[INFO] Katalog menu kosong, tidak ada node yang dihapus.")
            return 0

        jumlah_dihapus = 0
        prev = None
        curr = self.head

        while curr is not None:
            # [LIVE-EDIT SALMAN] Syarat hapus node menu habis.
            # Contoh modifikasi: ubah == 0 menjadi <= 2 untuk menghapus menu hampir habis.
            if curr.stok == 0:
                node_hapus = curr
                if prev is None:
                    # Node yang dihapus berada di posisi head
                    self.head = curr.next
                    tujuan = f"Node({self.head.kode})" if self.head is not None else "None"
                    print(f"[POINTER] Hapus HEAD Node({node_hapus.kode}: {node_hapus.nama}) -> head bergeser ke {tujuan}")
                    curr = self.head
                else:
                    # Node yang dihapus berada di tengah atau tail
                    prev.next = curr.next
                    tujuan = f"Node({prev.next.kode})" if prev.next is not None else "None"
                    print(f"[POINTER] Hapus Node({node_hapus.kode}: {node_hapus.nama}) -> Node({prev.kode}).next diarahkan ke {tujuan}")
                    curr = prev.next

                node_hapus.next = None
                jumlah_dihapus = jumlah_dihapus + 1
            else:
                prev = curr
                curr = curr.next

        if jumlah_dihapus == 0:
            print("[INFO] Tidak ada menu dengan stok == 0.")
        else:
            print(f"[OK] Total {jumlah_dihapus} node menu habis berhasil dihapus dari Linked List.")
        return jumlah_dihapus

    def salman_salin_ke_list(self):
        """Menyalin referensi node ke list biasa agar urutan Linked List asli tetap utuh."""
        hasil = []
        curr = self.head
        while curr is not None:
            hasil.append(curr)
            curr = curr.next
        return hasil

class SalmanItemPesananNode:
    """Node item pesanan yang dipakai oleh Stack Undo dan lampiran item struk."""

    def __init__(self, kode, nama, kategori, harga, jumlah):
        self.kode = kode
        self.nama = nama
        self.kategori = kategori
        self.harga = harga
        self.jumlah = jumlah
        self.subtotal = harga * jumlah
        self.next = None

    def salman_klon_tanpa_pointer(self):
        """Membuat salinan item tanpa tautan pointer Stack agar aman masuk Queue/DLL."""
        return SalmanItemPesananNode(self.kode, self.nama, self.kategori, self.harga, self.jumlah)


class SalmanUndoStack:
    """Stack manual (LIFO) berbasis Linked List menggunakan pointer top."""

    def __init__(self):
        self.top = None
        self.ukuran = 0

    def salman_is_empty(self):
        return self.top is None

    def salman_push(self, kode, nama, kategori, harga, jumlah):
        """Menambahkan item baru ke puncak Stack (top)."""
        node_baru = SalmanItemPesananNode(kode, nama, kategori, harga, jumlah)
        node_lama = self.top
        node_baru.next = node_lama
        self.top = node_baru
        self.ukuran = self.ukuran + 1

        label_lama = f"Node({node_lama.kode})" if node_lama is not None else "None"
        print(f"[POINTER STACK] Push Node({kode}: {nama} x{jumlah}) | node_baru.next -> {label_lama} | top -> Node({kode})")

    def salman_pop(self):
        """Mengambil dan menghapus item paling atas (top) untuk fitur Undo."""
        if self.salman_is_empty():
            print("[INFO] Stack pesanan kosong, tidak ada item yang bisa di-Undo.")
            return None

        node_keluar = self.top
        self.top = self.top.next
        node_keluar.next = None
        self.ukuran = self.ukuran - 1

        label_baru = f"Node({self.top.kode})" if self.top is not None else "None"
        print(f"[POINTER STACK] Pop Node({node_keluar.kode}: {node_keluar.nama} x{node_keluar.jumlah}) | top bergeser ke {label_baru}")
        return node_keluar

    def salman_peek(self):
        """Melihat item paling atas tanpa menghapusnya."""
        return self.top

    def salman_hitung_total_porsi(self):
        """Menghitung total seluruh porsi item di dalam Stack."""
        total = 0
        curr = self.top
        while curr is not None:
            total = total + curr.jumlah
            curr = curr.next
        return total

    def salman_hitung_total_harga(self):
        """Menghitung total harga seluruh item di dalam Stack."""
        total = 0
        curr = self.top
        while curr is not None:
            total = total + curr.subtotal
            curr = curr.next
        return total

    def salman_tampilkan_stack(self):
        """Menampilkan isi pesanan aktif dari puncak Stack (top) ke bawah."""
        print("\n" + "=" * 68)
        print("PESANAN AKTIF / RIWAYAT INPUT (STACK LIFO - SALMAN)")
        print("=" * 68)

        if self.salman_is_empty():
            print("  (Belum ada item pada pesanan aktif)")
            print("=" * 68)
            return

        curr = self.top
        posisi = 1
        rantai = "top"
        while curr is not None:
            penanda = " <-- TOP (terakhir diinput)" if posisi == 1 else ""
            sub_teks = f"Rp {curr.subtotal:,.0f}".replace(",", ".")
            print(f"  {posisi}. [{curr.kode}] {curr.nama} x{curr.jumlah} = {sub_teks}{penanda}")
            rantai = rantai + f" -> [{curr.kode} x{curr.jumlah}]"
            curr = curr.next
            posisi = posisi + 1

        rantai = rantai + " -> None"
        total_porsi = self.salman_hitung_total_porsi()
        total_harga = f"Rp {self.salman_hitung_total_harga():,.0f}".replace(",", ".")
        print("-" * 68)
        print(f"Total Porsi : {total_porsi} porsi | Total Harga: {total_harga}")
        print(f"Pointer     : {rantai}")
        print("=" * 68)

    def salman_ekstrak_dan_kosongkan(self):
        """Mengeluarkan seluruh item dari Stack ke list item pesanan untuk dikirim ke dapur."""
        daftar_item = []
        while not self.salman_is_empty():
            node_keluar = self.salman_pop()
            daftar_item.append(node_keluar.salman_klon_tanpa_pointer())
        return daftar_item



# ==============================================================================
# MODUL 2 & MODUL 3B — ANGGOTA 2: WAHYU
# Priority Queue Antrean Dapur (head & tail) + Doubly Linked List Riwayat Struk
# ==============================================================================

class WahyuAntreanNode:
    """Node pesanan pada Priority Queue Antrean Dapur (pointer next)."""

    def __init__(self, nomor_struk, nama_pelanggan, daftar_item, total_porsi, total_harga, prioritas):
        self.nomor_struk = nomor_struk
        self.nama_pelanggan = nama_pelanggan
        self.daftar_item = daftar_item
        self.total_porsi = total_porsi
        self.total_harga = total_harga
        self.prioritas = prioritas
        self.next = None


class WahyuAntreanQueue:
    """
    [MODUL 2 — KELOMPOK 1]
    Priority Queue berbasis Linked List dengan pointer head & tail.
    Aturan Kelompok 1: pesanan dengan total >= 4 porsi otomatis masuk paling depan.
    """

    def __init__(self):
        self.head = None
        self.tail = None
        self.jumlah = 0
        # [LIVE-EDIT WAHYU] Batas minimal porsi untuk jalur Priority Enqueue.
        # Contoh modifikasi: ubah angka 4 menjadi 3 atau 5 saat demo live-edit.
        self.batas_prioritas = 4

    def wahyu_is_empty(self):
        return self.head is None

    def wahyu_enqueue(self, nomor_struk, nama_pelanggan, daftar_item, total_porsi, total_harga):
        """Menambahkan pesanan ke antrean dapur (Priority Enqueue di depan / FIFO di belakang)."""
        # [LIVE-EDIT WAHYU] Syarat prioritas antrean dapur (default: >= 4 porsi).
        adalah_prioritas = total_porsi >= self.batas_prioritas
        node_baru = WahyuAntreanNode(
            nomor_struk,
            nama_pelanggan,
            daftar_item,
            total_porsi,
            total_harga,
            adalah_prioritas,
        )

        if self.wahyu_is_empty():
            self.head = node_baru
            self.tail = node_baru
            print(f"[POINTER QUEUE] Antrean kosong -> head & tail menunjuk {nomor_struk} ({nama_pelanggan})")
        elif adalah_prioritas:
            # Priority Enqueue: masuk langsung ke paling depan (geser head, tail tetap)
            head_lama = self.head
            node_baru.next = head_lama
            self.head = node_baru
            print(
                f"[POINTER QUEUE - PRIORITAS] {nomor_struk} ({total_porsi} porsi >= {self.batas_prioritas}) "
                f"masuk DEPAN | node_baru.next -> {head_lama.nomor_struk} | head -> {nomor_struk} | tail tetap -> {self.tail.nomor_struk}"
            )
        else:
            # FIFO normal: masuk ke paling belakang (geser tail, head tetap)
            tail_lama = self.tail
            tail_lama.next = node_baru
            self.tail = node_baru
            print(
                f"[POINTER QUEUE - REGULER] {nomor_struk} ({total_porsi} porsi < {self.batas_prioritas}) "
                f"masuk BELAKANG | {tail_lama.nomor_struk}.next -> {nomor_struk} | tail -> {nomor_struk}"
            )

        self.jumlah = self.jumlah + 1
        label = "PRIORITAS (DEPAN)" if adalah_prioritas else "REGULER (BELAKANG)"
        print(f"[OK] Pesanan {nomor_struk} a.n. {nama_pelanggan} masuk antrean dapur [{label}].")
        return node_baru

    def wahyu_dequeue(self):
        """Memproses dan mengeluarkan pesanan terdepan (head) dari antrean dapur."""
        if self.wahyu_is_empty():
            print("[INFO] Antrean dapur kosong, tidak ada pesanan untuk diproses.")
            return None

        node_keluar = self.head
        self.head = self.head.next
        if self.head is None:
            self.tail = None
            print(f"[POINTER QUEUE] Dequeue {node_keluar.nomor_struk} -> antrean kosong (head = None, tail = None)")
        else:
            print(f"[POINTER QUEUE] Dequeue {node_keluar.nomor_struk} -> head bergeser ke {self.head.nomor_struk} | tail -> {self.tail.nomor_struk}")

        node_keluar.next = None
        self.jumlah = self.jumlah - 1
        return node_keluar

    def wahyu_peek(self):
        """Melihat pesanan paling depan (head) tanpa mengeluarkannya."""
        print("\n--- PESANAN TERDEPAN ANTREAN DAPUR (PEEK) ---")
        if self.wahyu_is_empty():
            print("  (Antrean dapur kosong)")
            return None

        n = self.head
        label = "PRIORITAS" if n.prioritas else "REGULER"
        total_teks = f"Rp {n.total_harga:,.0f}".replace(",", ".")
        print(f"  No. Struk : {n.nomor_struk} [{label}]")
        print(f"  Pelanggan : {n.nama_pelanggan}")
        print(f"  Total     : {n.total_porsi} porsi | {total_teks}")
        for item in n.daftar_item:
            sub_teks = f"Rp {item.subtotal:,.0f}".replace(",", ".")
            print(f"    - {item.nama} x{item.jumlah} ({sub_teks})")
        return n

    def wahyu_tampilkan_antrean(self):
        """Menampilkan seluruh antrean dapur dari head hingga tail."""
        print("\n" + "=" * 72)
        print(f"ANTREAN DAPUR (PRIORITY QUEUE >= {self.batas_prioritas} PORSI - WAHYU)")
        print("=" * 72)

        if self.wahyu_is_empty():
            print("  (Antrean dapur sedang kosong)")
            print("=" * 72)
            return

        curr = self.head
        no = 1
        rantai = "head"
        while curr is not None:
            label = "PRIORITAS" if curr.prioritas else "REGULER"
            total_teks = f"Rp {curr.total_harga:,.0f}".replace(",", ".")
            tanda = ""
            if curr is self.head and curr is self.tail:
                tanda = "  <-- HEAD & TAIL"
            elif curr is self.head:
                tanda = "  <-- HEAD"
            elif curr is self.tail:
                tanda = "  <-- TAIL"

            print(f"  {no}. {curr.nomor_struk} | {curr.nama_pelanggan:<16} | {curr.total_porsi:>2} porsi | {total_teks:>10} | {label}{tanda}")
            rantai = rantai + f" -> [{curr.nomor_struk}|{curr.total_porsi}p]"
            curr = curr.next
            no = no + 1

        rantai = rantai + " -> None"
        print("-" * 72)
        print(f"Pointer Queue : {rantai}")
        print("=" * 72)
        
        
class WahyuStrukNode:
    """Node untuk Doubly Linked List Riwayat Struk Lunas (pointer prev & next)."""

    def __init__(self, nomor_struk, nama_pelanggan, daftar_item, total_porsi, total_harga, prioritas):
        self.nomor_struk = nomor_struk
        self.nama_pelanggan = nama_pelanggan
        self.daftar_item = daftar_item
        self.total_porsi = total_porsi
        self.total_harga = total_harga
        self.prioritas = prioritas
        self.prev = None
        self.next = None


class WahyuRiwayatDLL:
    """Doubly Linked List untuk menyimpan dan menavigasi riwayat struk lunas maju/mundur."""

    def __init__(self):
        self.head = None
        self.tail = None
        self.current = None
        self.jumlah = 0

    def wahyu_tambah_struk(self, nomor_struk, nama_pelanggan, daftar_item, total_porsi, total_harga, prioritas):
        """Menyisipkan struk lunas baru di akhir Doubly Linked List (mengatur prev & next)."""
        node_baru = WahyuStrukNode(
            nomor_struk,
            nama_pelanggan,
            daftar_item,
            total_porsi,
            total_harga,
            prioritas,
        )

        if self.head is None:
            self.head = node_baru
            self.tail = node_baru
            print(f"[POINTER DLL] Struk pertama: head & tail -> {nomor_struk} (prev=None, next=None)")
        else:
            tail_lama = self.tail
            tail_lama.next = node_baru
            node_baru.prev = tail_lama
            self.tail = node_baru
            print(
                f"[POINTER DLL] {tail_lama.nomor_struk}.next -> {nomor_struk} | "
                f"{nomor_struk}.prev -> {tail_lama.nomor_struk} | tail -> {nomor_struk}"
            )

        self.current = node_baru
        self.jumlah = self.jumlah + 1
        return node_baru

    def wahyu_tampilkan_struk_detail(self, node):
        """Menampilkan detail 1 node struk beserta tautan prev dan next."""
        prev_label = node.prev.nomor_struk if node.prev is not None else "None"
        next_label = node.next.nomor_struk if node.next is not None else "None"
        status_prio = "PRIORITAS" if node.prioritas else "REGULER"
        total_teks = f"Rp {node.total_harga:,.0f}".replace(",", ".")

        print("\n" + "-" * 58)
        print(f"STRUK LUNAS : {node.nomor_struk} [{status_prio}]")
        print(f"Pelanggan   : {node.nama_pelanggan}")
        print(f"Pointer DLL : prev <- {prev_label} | [{node.nomor_struk}] | {next_label} -> next")
        print("-" * 58)
        for item in node.daftar_item:
            sub_teks = f"Rp {item.subtotal:,.0f}".replace(",", ".")
            print(f"  - [{item.kode}] {item.nama:<24} x{item.jumlah:<2} = {sub_teks:>10}")
        print("-" * 58)
        print(f"Total Porsi : {node.total_porsi} porsi | Total Bayar: {total_teks}")
        print("-" * 58)

    def wahyu_navigasi_riwayat(self):
        """Navigasi interaktif maju (next) dan mundur (prev) pada Doubly Linked List."""
        if self.head is None:
            print("\n[INFO] Belum ada riwayat struk lunas.")
            return

        if self.current is None:
            self.current = self.tail

        while True:
            self.wahyu_tampilkan_struk_detail(self.current)
            print("Navigasi DLL: [P] Mundur (prev) | [N] Maju (next) | [H] Pertama | [T] Terakhir | [K] Kembali")
            pilih = input("Pilih navigasi: ").strip().lower()

            if pilih == "p":
                if self.current.prev is not None:
                    self.current = self.current.prev
                    print(f"[POINTER DLL] Geser mundur -> current = {self.current.nomor_struk}")
                else:
                    print("[INFO] Sudah berada di struk paling awal (prev == None).")
            elif pilih == "n":
                if self.current.next is not None:
                    self.current = self.current.next
                    print(f"[POINTER DLL] Geser maju -> current = {self.current.nomor_struk}")
                else:
                    print("[INFO] Sudah berada di struk paling akhir (next == None).")
            elif pilih == "h":
                self.current = self.head
                print(f"[POINTER DLL] Lompat ke head -> current = {self.current.nomor_struk}")
            elif pilih == "t":
                self.current = self.tail
                print(f"[POINTER DLL] Lompat ke tail -> current = {self.current.nomor_struk}")
            elif pilih == "k":
                break
            else:
                print("[PERINGATAN] Pilihan navigasi tidak valid.")

    def wahyu_salin_ke_list(self):
        """Menyalin referensi node struk ke list biasa untuk keperluan laporan Sorting."""
        hasil = []
        curr = self.head
        while curr is not None:
            hasil.append(curr)
            curr = curr.next
        return hasil


# ==============================================================================
# MODUL 4 — ANGGOTA 3: SUGIATI
# Algoritma Bubble Sort Manual (Menu & Omzet) + Simpan Laporan TXT
# ==============================================================================

class SugiatiRekapMenu:
    """Objek rekap omzet per menu (menggantikan dictionary agar taat aturan tanpa dict)."""

    def __init__(self, kode, nama, kategori, harga, qty_terjual, omzet):
        self.kode = kode
        self.nama = nama
        self.kategori = kategori
        self.harga = harga
        self.qty_terjual = qty_terjual
        self.omzet = omzet


class SugiatiLaporanSorter:
    """Bubble Sort manual & File I/O laporan Warkop Walikota (Sugiati)."""

    def sugiati_bubble_sort_menu(self, daftar_menu, ascending=True, tampilkan_langkah=True):
        """
        [FITUR WAJIB KELOMPOK 1 — MODUL 4]
        Bubble Sort manual untuk mengurutkan menu berdasarkan Harga Termurah (Ascending).
        """
        n = len(daftar_menu)
        if n <= 1:
            return daftar_menu

        jumlah_swap = 0
        for i in range(n - 1):
            ada_tukar = False
            for j in range(n - 1 - i):
                # [LIVE-EDIT SUGIATI] Arah Bubble Sort menu berdasarkan harga.
                # Ubah ascending=True menjadi False (atau balik > menjadi <) untuk Termahal.
                if ascending:
                    perlu_tukar = daftar_menu[j].harga > daftar_menu[j + 1].harga
                else:
                    perlu_tukar = daftar_menu[j].harga < daftar_menu[j + 1].harga

                if perlu_tukar:
                    kiri = daftar_menu[j]
                    kanan = daftar_menu[j + 1]
                    daftar_menu[j] = kanan
                    daftar_menu[j + 1] = kiri
                    ada_tukar = True
                    jumlah_swap = jumlah_swap + 1
                    if tampilkan_langkah:
                        print(
                            f"  [SWAP #{jumlah_swap}] Pass {i + 1}: tukar '{kiri.nama}' (Rp {kiri.harga}) "
                            f"<-> '{kanan.nama}' (Rp {kanan.harga})"
                        )
            if not ada_tukar:
                break

        if tampilkan_langkah:
            print(f"[BUBBLE SORT] Selesai dengan total {jumlah_swap} pertukaran (swap).")
        return daftar_menu

    def sugiati_tampilkan_menu_terurut(self, menu_ll, ascending=True):
        """Menampilkan katalog menu terurut dengan Bubble Sort tanpa mengubah Linked List asli."""
        arah = "Harga Termurah -> Termahal (ASC)" if ascending else "Harga Termahal -> Termurah (DESC)"
        print("\n" + "=" * 72)
        print(f"MENU TERURUT — BUBBLE SORT [{arah}] (SUGIATI)")
        print("=" * 72)

        salinan = menu_ll.salman_salin_ke_list()
        if len(salinan) == 0:
            print("  (Katalog menu kosong)")
            print("=" * 72)
            return

        print("Proses Bubble Sort:")
        self.sugiati_bubble_sort_menu(salinan, ascending=ascending, tampilkan_langkah=True)

        print("-" * 72)
        print(f"{'No':<4} | {'Kode':<6} | {'Nama Menu':<26} | {'Kategori':<10} | {'Harga':>10} | {'Stok':>5}")
        print("-" * 72)
        for idx in range(len(salinan)):
            m = salinan[idx]
            harga_teks = f"Rp {m.harga:,.0f}".replace(",", ".")
            print(f"{idx + 1:<4} | {m.kode:<6} | {m.nama:<26} | {m.kategori:<10} | {harga_teks:>10} | {m.stok:>5}")
        print("=" * 72)

    def sugiati_bubble_sort_transaksi(self, daftar_struk, descending=True, tampilkan_langkah=True):
        """
        [FITUR WAJIB KELOMPOK 1 — MODUL 4]
        Bubble Sort manual untuk mengurutkan transaksi berdasarkan Omzet Terbesar (Descending).
        """
        n = len(daftar_struk)
        if n <= 1:
            return daftar_struk

        jumlah_swap = 0
        for i in range(n - 1):
            ada_tukar = False
            for j in range(n - 1 - i):
                # [LIVE-EDIT SUGIATI] Arah Bubble Sort transaksi berdasarkan Omzet.
                # Ubah descending=True menjadi False (atau balik < menjadi >) untuk Omzet Terkecil.
                if descending:
                    perlu_tukar = daftar_struk[j].total_harga < daftar_struk[j + 1].total_harga
                else:
                    perlu_tukar = daftar_struk[j].total_harga > daftar_struk[j + 1].total_harga

                if perlu_tukar:
                    kiri = daftar_struk[j]
                    kanan = daftar_struk[j + 1]
                    daftar_struk[j] = kanan
                    daftar_struk[j + 1] = kiri
                    ada_tukar = True
                    jumlah_swap = jumlah_swap + 1
                    if tampilkan_langkah:
                        print(
                            f"  [SWAP #{jumlah_swap}] Pass {i + 1}: tukar {kiri.nomor_struk} (Rp {kiri.total_harga}) "
                            f"<-> {kanan.nomor_struk} (Rp {kanan.total_harga})"
                        )
            if not ada_tukar:
                break

        if tampilkan_langkah:
            print(f"[BUBBLE SORT OMZET] Selesai dengan total {jumlah_swap} pertukaran (swap).")
        return daftar_struk

    def sugiati_agregasi_omzet_per_menu(self, daftar_struk):
        """Menghitung rekap qty terjual dan omzet per menu menggunakan list objek (tanpa dict)."""
        daftar_rekap = []
        for struk in daftar_struk:
            for item in struk.daftar_item:
                ditemukan = None
                for rekap in daftar_rekap:
                    if rekap.kode == item.kode:
                        ditemukan = rekap
                        break
                if ditemukan is not None:
                    ditemukan.qty_terjual = ditemukan.qty_terjual + item.jumlah
                    ditemukan.omzet = ditemukan.omzet + item.subtotal
                else:
                    daftar_rekap.append(
                        SugiatiRekapMenu(
                            item.kode,
                            item.nama,
                            item.kategori,
                            item.harga,
                            item.jumlah,
                            item.subtotal,
                        )
                    )
        return daftar_rekap

    def sugiati_bubble_sort_rekap_menu(self, daftar_rekap, descending=True):
        """Bubble Sort manual untuk mengurutkan rekap omzet per menu (Omzet Terbesar)."""
        n = len(daftar_rekap)
        if n <= 1:
            return daftar_rekap

        for i in range(n - 1):
            ada_tukar = False
            for j in range(n - 1 - i):
                # [LIVE-EDIT SUGIATI] Ubah < menjadi > jika ingin Omzet Terkecil ke Terbesar.
                if descending:
                    perlu_tukar = daftar_rekap[j].omzet < daftar_rekap[j + 1].omzet
                else:
                    perlu_tukar = daftar_rekap[j].omzet > daftar_rekap[j + 1].omzet

                if perlu_tukar:
                    temp = daftar_rekap[j]
                    daftar_rekap[j] = daftar_rekap[j + 1]
                    daftar_rekap[j + 1] = temp
                    ada_tukar = True
            if not ada_tukar:
                break
        return daftar_rekap