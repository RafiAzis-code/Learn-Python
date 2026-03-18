# Variabel adalah nama yang digunakan untuk menyimpan referensi ke suatu nilai di memori. Python bersifat dynamically typed, sehingga tipe data dalam variabel dapat berubah sesuai nilai yang diberikan.

# contoh variabel
a = "Hallo" # tipe data string, berisi karaktek yang diapit oleh petik 2 atau petik 1
b = 12 # tipe data integer, berisi angka bilangan bulat
c = 12.5 # tipe data float, berisi angka desimal
d = True # tipe data boolean, berisi pernyataan (True = benar) dan (False = Salah)
e = False # tipe data boolean, berisi pernyataan (True = benar) dan (False = Salah)

print (a) # mencetak Hallo
print (b) # mencetak 12


# String lebih dari satu baris (menggunakan petik 3)
lagu = """Genggam tanganku sayang
kota ini tak sama tanpamu
masih rasa ingin lagi
habiskan waktu disini
mungkin 3 atau 4 hari lagi"""
# String kosong -> string bisa kosong
string_kosong = ""
print (lagu)

# multiple assignment
a = b = c = 0 # semua variabel bernilai 0
a, b, c = 1, 2, 3 # a = 1, b = 2, c = 3
name, age = "bob", 21 # name = bob, age = 21

# mengubah nilai variabel
nilai = 100 # nilai pertama
print(nilai)
nilai = 200 # mengubah nilai
print(nilai)

# meminta input dari pengguna
# input secara default bertipe data string
nama = input("Masukan nama anda = ")
print("Nama anda adalah", nama)

print("Hasilnya adalah",int(input("Masukan angka pertama = ")) + int(input("Masukan angka kedua = ")))



# CATATAN SINGKAT KONVERSI TIPE DATA PYTHON
# Fungsi konversi utama:
# int() -> ke integer
# float() -> ke desimal
# str() -> ke string
# bool() -> ke boolean
# list() -> ke list
# tuple() -> ke tuple
# set() -> ke set

# Konversi angka:
# int("10") = 10
# float("10.5") = 10.5
# str(10) = "10"

# Aturan penting:
# int("10.5") -> error
# int(10.5) = 10 (dipotong, bukan dibulatkan)

# String ke angka:
# int("123") -> bisa
# int("abc") -> error (ValueError)

# Spasi masih aman:
# int(" 10 ") = 10

# Konversi ke boolean:
# Kosong = False
# Ada isi = True

# bool(0) = False
# bool("") = False
# bool([]) = False
# bool(None) = False

# bool(1) = True
# bool("hi") = True
# bool([1]) = True

# Konversi koleksi:
# list("abc") = ['a', 'b', 'c']
# tuple([1,2]) = (1, 2)
# set([1,1,2]) = {1, 2} (duplikat dihapus)

# Aturan emas:
# Tidak semua tipe bisa dikonversi
# Kalau tidak masuk akal -> error

# Contoh:
# int("halo") -> error

# Tips engineer:
# Selalu validasi input user dengan try/except