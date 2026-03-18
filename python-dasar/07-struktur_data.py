# struktru data adalah cara menyimpan dan mengorganisir data dalam program.

# sejauh ini kita sudah belajar menyimpan satu nilai dalam satu variabel.
# sekarang kita akan belajar cara menyimpan banyak data sekaligus.

# List 
# list adalah kumpulan data yang bisa menyimpann banyak nilai dalam satu variabel. list ditulis menggunakan kurung siku []

daftar_kosong = []

daftar_angka = [1, 2, 3, 4, 5]
print(f"ini adalah daftar angka {daftar_angka}")

daftar_string = ["saya", "anak", "hebat"]
print(f"ini adalah daftar string {daftar_string}")

daftar_campuran = ["nama", 21, "sehat", 17]
print(f"ini adalah daftar campuran {daftar_campuran}")

# manipulasi list 
# mengkases list, sama seperti string, list menggunakan index yang dimulai dari 0
print(f"daftar angka index ke 2 adalah {daftar_angka[2]}")

# mengubah element list, menggunakan index dan ubah seperti mengubah variabel
daftar_campuran[2] = "sakit"
print(f"daftar campuran index ke 2 {daftar_campuran[2]}")
print(f"ini adalah daftar campuran {daftar_campuran}")

# menambah element ke list, bisa menggunakan method append(data) untuk menambah diakhir
daftar_campuran.append("sehat") 
print(daftar_campuran)

# menambah element ke list juga bisa menggunakan insert untuk menentukan posisi nya dimana insert(index,data) untuk menambah setelah index
daftar_campuran.insert(2, "batuk") # -> index ke 2 tambahkan batuk
print(daftar_campuran) 

# menghapus elemen dari list bisa menggunakan remove, remove(yang ingin dihapus)
daftar_campuran.remove("batuk")
print(daftar_campuran)

# menghapus elemen terakhir dari list menggunakan pop, pop()
daftar_campuran.pop()
print(daftar_campuran)

# List bisa digabungkan menggunakan operator + (tambah)
daftar_baru =  daftar_string + daftar_angka
print(daftar_baru)

# list juga bisa diiterasi menggunakan for loop
for i in daftar_string:
    print(i)

# Menghapus menggunakan index
del daftar_angka[1]
print(daftar_angka)

# menghitung panjang list 
print(f"daftar angka memiliki isi list sebanyak {len(daftar_angka)}")

# fitur pengecekan in, ada juga not in
if 1 in daftar_angka: 
    print("yapp ada angka 1 di daftar angka")
else:
    print("gak ada kocak")


# Tuple mirip dengan list, tapi tidak bisa dibuat setelah dibuat, tuple ditulis dengan kurung biasa ().
# untuk mengakses tupple sama seperti dengan list dan string, kita bisa gunakan index dengan kurung kotak
# tuple tidak bisa diubah, jadi gk bisa dioperasikan, gk bisa nambah, apus.
# untuk mengetahui panjang tuple kita bisa menggunakan function len()
# sama seperti list kita juga bisa mengiterasi tuple 

point = (5, 1)
print(point[0])
print(point[1])

tanggal_lahir = (15, 9, 2004)
print(tanggal_lahir)

for i in range(len(tanggal_lahir)):
    print(tanggal_lahir[i])

#Soal 1
buah = "apel", "mangga", "jeruk", "pisang", "anggur"
print(f"buah pertama adalah {buah[0]}")
print(f"buah terakhir adalah {buah[-1]}")
print(f"buah ketiga adalah {buah[2]}")

# soal 2
angka = [10, 20, 30, 40]
angka.append(50)
angka.remove(20)
print(angka)

#soal 3
nilai = [80, 75, 90, 60, 85]
total_nilai = 0
print("Daftar nilai")
for i in nilai:
    print(i)
    total_nilai += i
rata_rata = total_nilai / len(nilai)  
print(f"total nilai : {total_nilai}")
print(f"rata rata = {rata_rata}")
angka = [3, 7, 2, 9, 4, 6]

# soal 4
print("angka genap")
for i in angka:
    if i % 2 == 0:
        print(i)


# soal 5
data = [12, 5, 8, 20, 3, 15]
hasil = sorted(data)
terbesar = data[0]
terkecil = data[0]

for i in data:
    if i > terbesar:
        terbesar = i
    if i < terkecil:
        terkecil = i

print(f"angka terbesar adalah : {terbesar}")
print(f"angka terkecil adalah : {terkecil}")
print(hasil)

# dictionary menyimpan data dalam pasangan key value (kunci-nilai). dictionary ditulis dengan kurung kurawal {}
# untuk membuat dictionary kita memerlukan menentukan key dan juga valuenya.
# key di dictionary bisa tipe data seperti string, integer, float, boolean, namun, biasanya kebanyakan orang menggunakan string untuk keynya
# untuk mengakses dan mengubah value dictionary, kita bisa gunakan key dengan kurung kotak, seperti di list.
# untuk menghapus value di dictionary, kita bisa gunakan kata kunci delete
# untuk mengetahui panjang dictionary, kita bisa gunakan len(dictionary)
# dictionary juga bisa diterasi menggunakan perulangan for sama seperti mengembalikan keynya

biodata = {
    "nama" : "sulthan rafi azis",
    "umur" : 21,
    "tinggi" : 180,
}

print(biodata["nama"])
print(biodata["umur"])
print(biodata["tinggi"])

# mengganti value
biodata["tinggi"] = 200
print(biodata["tinggi"])

# menghapus key-value
del biodata["umur"]
print(biodata)

# mengiterasi keys
for i in biodata:
    print(i, ":", biodata[i] ) # i adalah keys

# mengiterasi key-value pairs:
for key, value in biodata.items():
    print(f"{key} = {value}")

# set adalah kumpulan data yang tidak berurutan dan tidak memiliki elelemen duplikat
# set ditulis menggunakan kurung kurawal{} atau fungsi set().
# untuk menambah data ke set, kita bisa menggunakan method add(value)
# untuk menghapus data ke set, kita bisa menggunakan method remove(value)
# karena data diset tidak duplicate dan tidak berurutan, maka tidak bisa diakses menggunakan index
# untuk mengakses dataset, biasanya menggunakan perulangan for

buah = {"mangga", "apel", "jeruk"}
buah.add("kelengkeng")
buah.add("kelengkeng")
print(buah)

buah_busuk = "apel"
buah.remove(buah_busuk)
print(buah)

for i in buah:
    print(i)

