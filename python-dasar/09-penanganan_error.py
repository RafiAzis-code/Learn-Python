# Error handling
# error -> kesalahan yang terjadi saat program berjalan
# ketika error terjadi program akan berhenti dan menampilkan pesan error

# syntax error
# kesalahan penulisan
# print("hello world" # tanda kurung tidak ditutup 

# name error
# variabel tidak didefinisikan
# print(nama) # belum ada variabel nama yang dibuat

# type error
# kesalahan tipe data
# print(10 + "sulthan") # int tidak bisa ditambah dengan string

# value error
# nilai tidak valid
# angka = int("abc") # abc tidak bisa diubah ke int

# index error
#daftar = [1,2,3,4,5]
# print(daftar[8]) # gak ada index ke 8

# key error
# key tidak ditemukan atau key tidak valid
# mahasiswa = {"nama" : "Sulthan rafi azis"} 
# print(mahasiswa["umur"]) # tidak ada key bernama umur

# zero division error
# tidak bisa dibagi 0
# print(10 / 0) # tidak bisa dibagi dengan 0

# bagaimana mengangani program agar tidek berhenti saat error?, penganganan error memungkinkan program untuk menangani error dengan baik tanpa berhenti secara tiba tiba
# menggunakan try except
# try :
#     angka1 = int(input("Angka pertama: "))
#     angka2 = int(input("Angka kedua: "))
#     hasil = angka1 + angka2
#     print(f"Hasil {angka1} + {angka2} = {hasil}")
# except : # ketika program didalam try error maka bagian ini akan dieksekusi 
#     print("Ada error bos")

# menangani error spesifik
# saat manangani error, mungkin kita ingin melakukan hal yang berbeda untuk jenis error yang berbeda
# kita bisa menyebutkan tipe errornya setelah kata kunci except, sehingga jika terjadi error jenis tersebut, maka bagian except tersebut yang akan dieksekusi
# kita bisa menambahkan lebih dari satu except

try :
    angka1 = int(input("Angka pertama: "))
    angka2 = int(input("Angka kedua: "))
    hasil = angka1 / angka2
    print(f"Hasil {angka1} / {angka2} = {hasil}")
except ValueError: # ketika program didalam try error maka bagian ini akan dieksekusi 
    print("Mohon Masukan angka yang valid")
except ZeroDivisionError:
    print("Tidak bisa dibagi dengan 0")
except:
    print("Ada error yang lain")

# try except dengan else
# bagian else dijalankan jika tidak ada error pada try-except
# jika terjadi error, bagian else tidak akan dijalankan 

try:
    angka = int(input("Masukan angka yang anda pilih: "))
except ValueError:
    print("inputan haruslah angka ")
else:
    print(f"angka yang anda masukan {angka}")

    if angka > 0 :
        print(f"angka {angka} merupakan bilangan positif")
    elif angka < 0:
        print(f"angka {angka} merupakan bilangan negatif")
    else:
        print(f"angka {angka} bernilai 0")
    
# try except finally hanya akan dijalankan ketika ada error 
# bagaimana jika kita ingin melakukan sesuatu, baik itu jika terjadi error ataupun tida kita bisa menggunakan finally
# finally selalu dijalankan, baik ada error maupun tidak

try:
    angka = int(input("Masukan angka: "))
    print(f"angka = {angka}")

except ValueError:
    print("inputan haruslah angka")

finally:
    print("program selesai")