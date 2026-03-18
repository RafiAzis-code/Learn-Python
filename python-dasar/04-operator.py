# Operator adalah simbol yang digunakan untuk melakukan operasi antar nila atau antar variabel.

# Operator aritmatika -> untuk melakukan operasi matematika

# Operator dasar
# + -> tambah
# - -> kurang
# * -> kali
# / -> bagi akan selalu menghasilkan float

# // -> pembagian bulat -> dibulatkan kebawah
# % -> modulo -> sisa bagi
# ** -> pangkat

a = 10
b = 3

print (a + b) # 13
print (a - b) # 7
print (a * b) # 30
print (a / 3) # 3.333

print (a // b) # 3
print (a % b) # 1
print (a ** b) #1000

# Operator Assignment -> penugasan
x = 10

x += 1 # 10 + 1 = 11
print (x)

# x = 11
x -= 5 # 11 - 5 = 6
print (x)

# x = 6
x *= 9 # 6 * 9 = 54
print (x)

# X = 54
x /= 3 # 54 / 3 = 18.0
print (f"{x:.0f}") # 18

# Operator perbandingan, digunakan untuk membandingkan dua nilai, hasil dari dari operasi ini adalah True (benar) atau False (Salah)

angka_1 = 5
angka_2 = 3

print (angka_1 > angka_2) # Lebih besar >
print (angka_1 < angka_2) # Lebih kecil <
print (angka_1 >= angka_2) # Lebih besar sama dengan >=
print (angka_1 <= angka_2) # Lebih kecil sama dengan <=
print (angka_1 == angka_2) # sama dangan ==
print (angka_1 != angka_2) # tidak sama dengan !=

nama_1 = "bob"
nama_2 = "alice"
nama_3 = "bob"

print(nama_1 == nama_2)
print(nama_1 == nama_3)
print(nama_1 != nama_3)

# Operator logika, menggabungkan atau memodifikasi nilai boolean
# and -> menghasilkan true jika kedua nilai true, selain itu   
# or -> menghasilkan true asal salah satu kondisi ada truenya
# not -> membalikkan nilai boolean

umur = 20
print(umur > 15 and umur < 40) # True

hari = "minggu"
print(hari == "minggu" or hari == "jum'at") # True

aktif = True
print(not aktif) # Fasle

# Operator string, operator khusus string
print ("Aku" + "Hebat") # concatenation, + menggabungkan string
print ("=" * 20)# repetition, * mengulang string sejumlah angkax
print ("Hebat" in "hallo")# membership, in mengecek apakah text ada dalam string
print ("Hebat" not in "hallo")# membership, not in mengecek apakah text tidak ada dalam string

# Prioritas Operator
# Operator memiliki prioritas (precedence), operatir dengan prioritas lebih tinggi akan dieksekusi terlebih dahulu

# urutan prioritas
# () tanda kurung 
# ** Pangkat
# *,/,//,% (perkalian pembagian)
# +, - (perjumlahan, pengurangan)
# ==, !=. <, >, ,<=, >= (perbandingan)
# not
# and
# or