# Perulangan atau loop adalah cara menjalankan kode yang sama secara berulang
# dengan perulangan kita bisa membuat kode lebih singkat dan efisien karena tidak perlu membuat kode yang sama berulang ulang

# for loop digunakan untuk mengulangi kode sejumlah tertentu atau mengiterasi melalui sekumpulan data
# for loop biasanya menggunakan function range() untuk membuat urutan angka perulangannya

for i in range(1,11): # mencetak 1-10
    print(f"ini adalah perulangan ke -{i}")

for i in range(11): # mencetak 0-10
    print(f"ini adalah perulangan ke -{i}")

for i in range(5, 0, -1): # mencetak 5 - 1 , karena -1 artinya mundur 1 langkah
    print(f"ini adalah perulangan ke -{i}")

for i in range(0, 21, 5): # mencetak 0 sampai 20 dengan jarak 5, (1,5,10,20)
    print(f"ini adalah indeks ke {i}")


# for loop dengan string -> bisa digunakan untuk mengiterasi setiap karakter string
huruf_a = 0
nama = "Sulthan rafi azis"
for i in nama:
    if i == "a": # menghitung ada berapa banyak huruf a
        huruf_a += 1
        print(f"huruf a sekarang {huruf_a}")


# while loop
# perulangan yang akan selalu berulang selama kondisi masih true

#perulangan 1 - 5
angka = 0
while angka <= 5:
    print(angka)
    angka +=1 

# input sampai benar 
password = ""
while password != 123456:
    password = int(input("Masukan password anda = "))

    if password != 123456:
        print("Password salah silahkan coba lagi")

print("Password Benar")

# tebak angka
angka_rahasia = 7
while True:
    angka = int(input("Masukan angka tebakan anda (1-10) = "))

    if angka < 0 or angka > 10:
        print("inputan anda salah silahkan input ulang")
    elif angka == angka_rahasia:
        break # Break untuk menghentikan perulangan jika suatu kondisi terpenuhi
    else:
        print("tebakan salah silahkan coba lagi")

print("Tebakan anda benar")

for i in range(1,21):
    if i % 2 == 0:
        continue # lewati lanjut ke angka berikutnya, dalam kasus ini jika i habis dibagi 2 maka dilewatin, artinya jika ada angka genap dilewatin dan hanya mencetak angka ganjil

    print(f"angka ke-{i}")

# Loop dengan else, python memiliki fitur unik dimana loop bisa memiliki clause else yang dieksekusi jika loop selesai secara normal (tidak dengan break)

kata = input("Masukan kata = ")
huruf_di_cari = input("masukan huruf yang dicari = ")

for huruf in kata:
    if huruf == huruf_di_cari:
        print(f"huruf {huruf_di_cari} ditemukan dikata {kata} ")
        break

else:
    print(f"huruf {huruf_di_cari} tidak ditemukan dikata {kata}")


# while else, mencari password dengan batas percobaan

password = 123456
percobaan = 0
max_percobaan = 3

while percobaan < max_percobaan:
    kata_sandi = int(input("Masukan password anda "))
    percobaan += 1

    if kata_sandi == password:
        print("Selamat, login berhasil")
        break
    
    else:
        print(f"Password anda salah silahkan coba lagi sisa percobaan {max_percobaan - percobaan}")

else:
    print("terlalu banyak percobaan gagal, akses ditolak")

# Perulangan bersarang (nested loop)
for i in range(1, 11):
    for j in range(1,11):
        hasil = i * j
        print(f"{i} * {j} = {hasil}")

