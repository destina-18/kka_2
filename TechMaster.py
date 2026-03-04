from abc import ABC, abstractmethod

# ======================================================
# 1. ABSTRACTION
# ======================================================
class BarangElektronik(ABC):
    def __init__(self, nama, harga):
        self.nama = nama
        self.__stok = 0
        self.__harga = harga

    def get_stok(self):
        return self.__stok

    def get_harga(self):
        return self.__harga

    def tambah_stok(self, jumlah):
        while jumlah < 0:
            print("❌ Stok tidak boleh negatif!")
            jumlah = int(input("Masukkan stok ulang: "))
        self.__stok += jumlah
        print(f"Berhasil menambahkan stok {self.nama}: {jumlah} unit.")

    def kurangi_stok(self, jumlah):
        if jumlah <= self.__stok:
            self.__stok -= jumlah
            return True
        return False

    @abstractmethod
    def detail(self):
        pass

    @abstractmethod
    def hitung_total(self, qty):
        pass


# ======================================================
# 2. INHERITANCE
# ======================================================
class Laptop(BarangElektronik):
    def __init__(self, nama, harga, processor):
        super().__init__(nama, harga)
        self.processor = processor
        self.pajak = 0.10

    def detail(self):
        return f"[LAPTOP] {self.nama} | Proc: {self.processor}"

    def hitung_total(self, qty):
        pajak = self.get_harga() * self.pajak
        return (self.get_harga() + pajak) * qty, pajak


class Smartphone(BarangElektronik):
    def __init__(self, nama, harga, kamera):
        super().__init__(nama, harga)
        self.kamera = kamera
        self.pajak = 0.05

    def detail(self):
        return f"[SMARTPHONE] {self.nama} | Cam: {self.kamera}"

    def hitung_total(self, qty):
        pajak = self.get_harga() * self.pajak
        return (self.get_harga() + pajak) * qty, pajak


# ======================================================
# 3. SETUP DATA AWAL (WAJIB)
# ======================================================
print("--- SETUP DATA AWAL ---")

# Laptop awal
nama_laptop = input("Nama Laptop: ")
harga_laptop = int(input("Harga Laptop: "))
processor = input("Processor: ")
laptop = Laptop(nama_laptop, harga_laptop, processor)

stok = int(input("Tambah stok Laptop: "))
laptop.tambah_stok(stok)

# Smartphone awal
print()
nama_hp = input("Nama Smartphone: ")
harga_hp = int(input("Harga Smartphone: "))
kamera = input("Kamera: ")
hp = Smartphone(nama_hp, harga_hp, kamera)

stok = int(input("Tambah stok Smartphone: "))
hp.tambah_stok(stok)

produk_laptop = [laptop]
produk_hp = [hp]
keranjang = []


def cari_produk(data, nama):
    for p in data:
        if p.nama.lower() == nama.lower():
            return p
    return None


# ======================================================
# 4. MENU SETELAH SETUP
# ======================================================
while True:
    print("\n=== MENU ===")
    print("1. Tambah Stok")
    print("2. Beli Produk")
    print("3. Keluar")

    menu = input("Pilih menu: ")

    # ---------- TAMBAH STOK ----------
    if menu == "1":
        print("\n1. Laptop")
        print("2. Smartphone")
        jenis = input("Pilih jenis: ")

        if jenis == "1":
            nama = input("Nama Laptop: ")
            produk = cari_produk(produk_laptop, nama)

            if produk:
                stok = int(input("Tambah stok: "))
                produk.tambah_stok(stok)
            else:
                harga = int(input("Harga Laptop: "))
                proc = input("Processor: ")
                stok = int(input("Tambah stok: "))
                baru = Laptop(nama, harga, proc)
                baru.tambah_stok(stok)
                produk_laptop.append(baru)

        elif jenis == "2":
            nama = input("Nama Smartphone: ")
            produk = cari_produk(produk_hp, nama)

            if produk:
                stok = int(input("Tambah stok: "))
                produk.tambah_stok(stok)
            else:
                harga = int(input("Harga Smartphone: "))
                kamera = input("Kamera: ")
                stok = int(input("Tambah stok: "))
                baru = Smartphone(nama, harga, kamera)
                baru.tambah_stok(stok)
                produk_hp.append(baru)

    # ---------- BELI PRODUK ----------
    elif menu == "2":
        print("\n1. Laptop")
        print("2. Smartphone")
        jenis = input("Pilih produk: ")

        if jenis == "1":
            nama = input("Nama Laptop: ")
            produk = cari_produk(produk_laptop, nama)
            if produk:
                qty = int(input("Jumlah beli: "))
                if produk.kurangi_stok(qty):
                    keranjang.append((produk, qty))
                else:
                    print("❌ Stok tidak cukup!")
            else:
                print("❌ Laptop tidak ditemukan!")

        elif jenis == "2":
            nama = input("Nama Smartphone: ")
            produk = cari_produk(produk_hp, nama)
            if produk:
                qty = int(input("Jumlah beli: "))
                if produk.kurangi_stok(qty):
                    keranjang.append((produk, qty))
                else:
                    print("❌ Stok tidak cukup!")
            else:
                print("❌ Smartphone tidak ditemukan!")

    elif menu == "3":
        break

    else:
        print("❌ Menu tidak valid!")


# ======================================================
# 5. STRUK
# ======================================================
if keranjang:
    print("\n--- STRUK TRANSAKSI ---")
    total = 0
    for i, (p, qty) in enumerate(keranjang, 1):
        subtotal, pajak = p.hitung_total(qty)
        total += subtotal
        print(f"{i}. {p.detail()}")
        print(f"   Beli: {qty} unit | Pajak: Rp {pajak:,.0f}")
        print(f"   Subtotal: Rp {subtotal:,.0f}\n")

    print("-" * 30)
    print(f"TOTAL TAGIHAN: Rp {total:,.0f}")
else:
    print("\nTidak ada transaksi.")
