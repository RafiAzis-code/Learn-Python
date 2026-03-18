# String menyimpan kumpulan karakter

# untuk menggabungkan string kita bisa menggunakan tanda +
# tipe data string tiba bisa digabungkan dengan tipe data lain, kalau mau digabung tipe datanya harus sama
# contoh :
nama_pertama = "Sulthan"
spasi = " "
nama_akhir = "Azis"
nama_lengkap = nama_pertama + spasi + nama_akhir
print(nama_lengkap)

# atau bisa begini, tergantung kreativitas, gunakan otak 
print ("Sulthan" + " " + "Azis")

# gunakan len untuk mengetahui panjang katarakter, spasi termasuk keladam karakter pokoknya yang ada didalam tanda kutip termasuk karakter
panjang_nama = len(nama_lengkap)
print(f"nama lengkap : {nama_lengkap}")
print(f"panjang karakter : {len(nama_lengkap)}")

# mengakses karakter menggunakan indexing
# kita bisa mengakses karakter menggunakan kurung kotak [] yang dimulai dari 0 / dari paling kiri, atau dari kanan menggunakan -
# contoh 
nama_benda = "kasur"
# nama_benda[start:stop:step], secara default step +1, artinya kekanan, kalau dirubah -1, dia akan jalan kekiri, yang artinya, jika start dan stop nilanya kosong maka, +1 akan memulai dari kiri ke kaknan, dan -1 akan memulai dari kanan ke kiri
print(nama_benda[0]) # k
print(nama_benda[0:2]) # ka, berhenti sebelum masuk index ke-2
print(nama_benda[:2]) # ka, berhenti sebelum masuk index ke-2
print(nama_benda[2]) # s, kalau begini bener ngambil yang index ke 2, kalau range dia berhenti disebelum, aneh emang python
print(nama_benda[2:]) # sur
print(nama_benda[-1:-6:-1]) # rusak

# string method, fungsi yang menempel pada tipe data string
# upper() -> mengubah karakter menjadi huruf besar
# lower() -> mengubah karakter menjadi huruf kecil
# title() -> mengubah setiap awal kata menjadi huruf besar
# capitalize() -> mengubah awal karakter menjadi huruf besar
# strip() -> untuk menghilangkan space kosong diawal dan diakhir
# replace(dari,menjadi) -> untuk mengganti huruf atau kata
# count(text) -> untuk menghitung berapa kali text muncul
# find(text) -> untuk mencari text muncul

print(nama_benda[::2].upper())
print(nama_benda.lower())

nama = "sulthan rafi azis"
print(nama.title().split())

judul = "kimetsu no yaiba"
print(judul.capitalize())

handphone = "  iphone   "
print(handphone.strip())

print(judul.replace("kimetsu", "One Piece"))

print(handphone.count("e"))

print(judul.find("i"))

latihan = " heLLo WoRLD "
print(latihan.strip().lower().capitalize())

# escape character , merupakan karakter karakter khusus dalam string, untuk menggunakan karakter khusus tersebut kita perlu menggunakan aturan tertentu,
# \n (newline)
# \t (tab)
# \ (blackslash)
# " dan ' (tanda kutip) perlu blackslash diawal

# intinya diawali dengan tanda \ untuk mengcancel escape karakter

# contoh
# \n
print("folder \\n\documents\\belajar-python") # perlu ditambahkan blackslash agar tidak terbaca sebagai escape karakter

print("\\t\\file\\hai") 

print('god day isn\'t')

# String interpolation, cara modern menggabungkan variabel dengan teks
# menggunakan f string, menambahkan huruf f diawal ketika membuat string
# gunakan kurung kurawal untuk mengakses variabel contoh
# f string bisa digunakan untuk mengekspresksikan langsung

# contoh
nama = "sulthan rafi azis"
umur = 21
berat = 66.5

print(f"Nama saya adalah {nama}, umur saya {umur} tahun, dengan berat badan {berat}".title())

harga = 10000
total = 6

print(f"Total belanja saya adalah Rp.{harga*total:,.2f}".replace(",","."))
# format angka di f-string menggunakan format specifier

# {nilai:,}
# contoh: {1000000:,} → 1,000,000
# -> menambahkan pemisah ribuan
# contoh: 1000000 → 1,000,000

# {nilai:.2f}
# -> menampilkan angka float dengan 2 desimal
# contoh: 12 → 12.00

# {nilai:,.2f}
# -> gabungan: pemisah ribuan + 2 desimal
# contoh: 12345.6 → 12,345.60

# Python default pakai koma sebagai pemisah ribuan
# jika ingin gaya Indonesia (titik):
# f"{angka:,}".replace(",", ".")

# aturan praktis:
# integer → pakai :,
# float uang/desimal → pakai :,.2f
