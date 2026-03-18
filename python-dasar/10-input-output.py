# apa itu file input/output
# file I/O adalah kemampuan program untuk membaca data dari file dan menulis data ke file.
# dengan file I/O kita bisa :
# - menyimpan data secaara permanen
# - membaca data yang sudah tersimpan 
# - membuat laporan dalam bentuk file
# - memproses data dari file ke eksternal
# - backup dan restore aplikasi

# Membuka dan menutup file 
# untuk membuka file, kita bisa menggunakan function open(file, mode)
# setelah selesai membuka file, jangan lupa tutup menggunakan function close() pada variabelnya
# saat membuka file kita harus tentukan modenya 

# Mode file
# read / baca -> membaca file yang sudah ada
# write / tulis -> menulis file baru atau menimpa file lama
# append / tambah -> menambah file diakhir file
# create / buat -> membuat file baru error jika sudah ada

# Menulis ke file, kita bisa gunakan function write(string)
# perlu diperhatikan file yang sudah diclose() tidak bisa ditulis lagi  

print("==== Simpan data mahasiswa =====")

file = open("nilai_murid.txt", "w")

while True:
    nama = input("Masukan nama siswa: (enter untuk berhenti) ")

    if nama == "":
        break

    try:
        nilai = int(input(f"Masukan nilai siswa {nama}: "))
    except ValueError:
        print("inputan harus berupa angka")
        continue

    file.write(f"{nama} , {nilai}\n")
    print(f"Data {nama} berhasil disimpan")

file.close()

# print("Program berhasil disimpan")

# membaca dari file, kita bisa menggunakan function read(), function ini akan mengembalikan seluruh isi file
# namun mungkin kadang kita hanya ingin membaca file per-baris, maka kita bisa menggunakan iterasi for untuk membaca perbaris

# with statement
# saat membaca atau menulis file, kita harus berhati hati karena jika terjadi error, dan kita lupa melakukan close, maka aplikasi kita akan terjadi memory leak, yaitu kondisi dimana informasi file masih ada dimemori aplikasi, padahal kita sudah tidak menggunakan file tersebut
# hal ini sangat berbahaya karena penggunaan memori aplikasi kita akan semakin besar tanpa kita sadari
# with statement memastikan file otomatis tertutup bahkan jika terjadi error
# dengan menggunakan with statement kita tidak perlu khawatir lupa menutup file mengguneken close()

try :
    print("===== Membaca data ====")
    with open("nilai_murid2.txt", "r") as file:
        for line in file:
            data = line.strip().split(",")
            print(data[0], ":", data[1])
except FileNotFoundError:
    print("File tidak ditemukan")
    

print("Program selesai")

# error handling untuk file, walaupun selalu menutup file menggunakan with statement, tapi jika terjadi error, maka tetap aplikasi akan terhenti
# oleh karena itu, kita tetap perlu menggunakan try-except
# misal, bagaimana jika file yang kita baca itu tidak ada, maka akan terjadi error filenotfound error misalnya



