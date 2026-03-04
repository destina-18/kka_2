# ANALISIS 1
# Mengubah Attribute Object

print("=== ANALISIS 1 ===")

class HeroA1:
    def _init_(self, name, hp, attack_power):
        self.name = name
        self.hp = hp
        self.attack_power = attack_power

hero1 = HeroA1("Layla", 100, 15)
hero1.hp = 500  
print(hero1.hp)

# ANALISIS 2
# Object sebagai Parameter
print("\n=== ANALISIS 2 ===")

class HeroA2:
    def _init_(self, name, hp, attack_power):
        self.name = name
        self.hp = hp
        self.attack_power = attack_power

    def serang(self, lawan):
        print(f"{self.name} menyerang {lawan.name}")
        lawan.hp -= self.attack_power
        print(f"HP {lawan.name}: {lawan.hp}")

hero1 = HeroA2("Layla", 100, 15)
hero2 = HeroA2("Zilong", 120, 20)
hero1.serang(hero2)

# ANALISIS 3
# Menghapus super()
print("\n=== ANALISIS 3 ===")

class HeroA3:
    def _init_(self, name, hp):
        self.name = name
        self.hp = hp

class MageA3(HeroA3):
    def _init_(self, name, hp, mana):
        # super()._init_(name, hp)  # sengaja dihapus
        self.mana = mana

    def info(self):
        print(self.name)

try:
    eudora = MageA3("Eudora", 80, 100)
    eudora.info()
except Exception as e:
    print("ERROR:", e)


# ANALISIS 4
# Encapsulation & Name Mangling

print("\n=== ANALISIS 4 ===")

class HeroA4:
    def _init_(self, name, hp):
        self.name = name
        self.__hp = hp

hero1 = HeroA4("Layla", 100)

# Akses paksa private attribute
print("Akses paksa HP:", hero1.HeroA4_hp)


# ANALISIS 5
# Abstract Class & Interface

print("\n=== ANALISIS 5 ===")

from abc import ABC, abstractmethod

class GameUnit(ABC):
    @abstractmethod
    def serang(self):
        pass

class HeroA5(GameUnit):
    pass  # tidak mengimplementasikan serang()

try:
    hero = HeroA5()
except Exception as e:
    print("ERROR:", e)


# ANALISIS 6
# Polymorphism

print("\n=== ANALISIS 6 ===")

class HeroA6:
    def _init_(self, name):
        self.name = name

    def serang(self):
        print("Hero menyerang")

class MageA6(HeroA6):
    def serang(self):
        print(f"{self.name} (Mage) melempar bola api")

class ArcherA6(HeroA6):
    def serang(self):
        print(f"{self.name} (Archer) menembak panah")

class HealerA6(HeroA6):
    def serang(self):
        print(f"{self.name} menyembuhkan teman")

pasukan = [
    MageA6("Eudora"),
    ArcherA6("Miya"),
    HealerA6("Estes")
]

for pahlawan in pasukan:
    pahlawan.serang()
    
    
# Analisis 1: Modifikasi Atribut
# Hasil: Nilai hero1.hp akan berubah dari 100 menjadi 500. Penjelasan: Secara default, atribut dalam Python bersifat public. Artinya, kita bisa langsung mengakses dan mengubah nilai variabel tersebut dari luar class menggunakan operator titik (.). Ini sangat fleksibel, namun memiliki risiko keamanan data.

# Analisis 2: Objek sebagai Parameter
# Mengapa penting? Karena dengan mengirimkan objek utuh, method serang memiliki akses ke seluruh data dan fungsi milik lawan.
# Jika hanya mengirim string nama, kita tidak bisa mengurangi HP lawan secara langsung.
# Dengan objek utuh, kita bisa melakukan lawan.hp -= self.attack_power. Ini memungkinkan interaksi yang kompleks antar objek (seperti sistem combat yang dinamis).

# Analisis 3: Eksperimen Fungsi super()
# Error yang muncul: AttributeError: 'MageA3' object has no attribute 'name' Mengapa? Meskipun kita mengirim "Eudora" ke constructor MageA3, variabel name sebenarnya diproses di dalam __init__ milik HeroA3 (Parent). Jika super()._init_ dihapus, constructor Parent tidak pernah dijalankan, sehingga atribut name dan hp tidak pernah dibuat/disimpan di dalam memori untuk objek tersebut.
# Peran super(): Sebagai "jembatan" yang memanggil constructor atau method dari class induk. Ia memastikan bahwa semua logika dasar yang ada di class induk (seperti pemberian nama dan HP) tetap dijalankan sebelum class anak menambahkan fiturnya sendiri (seperti mana).

# Analisis 4: Encapsulation & Name Mangling
# Hacking (Name Mangling):
# Hasil: Nilai HP akan muncul.
# Diskusi: python tidak benar-benar menyembunyikan data secara total. Ia hanya mengubah nama atribut __hp menjadi _HeroA4__hp secara internal agar tidak sengaja tertimpa. Kita dilarang mengaksesnya secara langsung karena melanggar prinsip Abstraksi; jika struktur internal class berubah, kode luar yang "memaksa" masuk akan rusak (error).
# Uji Validasi (Setter):
# Hasil: HP akan menjadi -100.
# Pentingnya Setter: Tanpa validasi di Setter, data bisa menjadi tidak masuk akal (seperti HP negatif). Setter berfungsi sebagai satpam atau filter untuk memastikan data yang masuk tetap valid dan menjaga integritas logika game.

# Analisis 5: Abstract Class & Interface
# Melanggar Kontrak:
# Error: TypeError: Can't instantiate abstract class HeroA5 with abstract method serang
# Artinya: Kamu sudah "berjanji" bahwa setiap GameUnit pasti bisa serang, tapi pada HeroA5 kamu tidak mendefinisikan caranya.
# Konsekuensi: Program akan menolak membuat objek dari class tersebut (proteksi agar tidak ada unit yang "cacat" atau tidak punya fungsi wajib).
# Mencetak Cetakan (GameUnit):
# Mengapa dilarang? Karena GameUnit adalah konsep abstrak (blueprint), bukan makhluk nyata. Tidak masuk akal menciptakan "Unit" tanpa tahu apakah dia Hero, Monster, atau NPC.
# Kegunaan: Sebagai standar atau kontrak. Ia memastikan semua class turunannya memiliki metode yang seragam, sehingga programmer lain tahu apa yang harus ada di class baru nantinya.

# Analisis 6: Polymorphism
# Uji Skalabilitas:
# Hasil: Program berjalan lancar.
# Keuntungan: Programmer tidak perlu mengubah logika utama (looping) setiap kali ada hero baru. Cukup buat class baru dengan method yang sama, dan sistem akan otomatis mengenalnya. Ini membuat kode sangat mudah dikembangkan (scalable).
# Konsistensi Penamaan:
# Hasil: Error atau perilaku tidak sesuai (objek Archer tidak akan menjalankan fungsi serang yang lama atau menggunakan fungsi milik Parent).
# Mengapa harus sama? Agar kode pemanggil (seperti for pahlawan in pasukan:) bisa memanggil satu instruksi (.serang()) yang dipahami oleh semua objek, apa pun jenisnya. Jika namanya berbeda, "bahasa" komunikasi antar objek akan terputus.