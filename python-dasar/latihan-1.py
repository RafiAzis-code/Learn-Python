# Studi Kasus 1
# Versi aku
nama_pembeli = input("Masukan nama anda = ")
jumlah_barang_di_beli = int(input("Masukan jumlah barang yang anda beli = "))
banyak_barang = 0
total_belanja = 0
harga_diskon = 0

while True: # lebih bersih -> for banyak_barang in range(1, jumlah_barang_di_beli + 1):
        banyak_barang +=1  

        nama_barang = input(f"\nMasukan nama barang ke {banyak_barang} = ")
        harga_barang = int(input("Masukan harga barang = "))
        jumlah_barang = int(input("Masukan jumlah barang yang anda beli = "))
        print(f"{"*" * 10} Barang ke {banyak_barang} {"*" * 10} \n")

        total_belanja = harga_barang * jumlah_barang # <- salah, yang benar -> total_belanja += harga_barang * jumlah_barang

        if banyak_barang == jumlah_barang_di_beli: 
            break

print(f"Nama pembeli = {nama_pembeli.upper()}")
print(f"total belanja = Rp,{total_belanja:,}")

if total_belanja >= 500000:
    harga_diskon = 0.10 * total_belanja
    print(f"Besar diskon 10%")


elif total_belanja >= 300000:
    harga_diskon = 0.5 * total_belanja # <- salah, yang benar harga_diskon = 0.05 * total_belanja
    print(f"Besar diskon 5%")


else:
    print("Anda tidak mendapatkan diskon")


total_akhir = total_belanja - harga_diskon 

print(f"Total setelah diskon = Rp,{total_akhir:,}")

pembayaran = int(input("Masukan jumlah pembayaran anda = "))

if pembayaran < total_akhir:
     print("Uang tidak cukup")
else:
     print(f"Kembalian anda = Rp,{pembayaran - total_akhir:,}")

        
# Versi chat gpt
nama_pembeli = input("Masukan nama anda = ")
jumlah_barang_di_beli = int(input("Masukan jumlah barang yang anda beli = "))

total_belanja = 0
harga_diskon = 0

for banyak_barang in range(1, jumlah_barang_di_beli + 1):

    nama_barang = input(f"\nMasukan nama barang ke {banyak_barang} = ")
    harga_barang = int(input("Masukan harga barang = "))
    jumlah_barang = int(input("Masukan jumlah barang yang anda beli = "))

    print(f"{'*' * 10} Barang ke {banyak_barang} {'*' * 10}\n")

    total_belanja += harga_barang * jumlah_barang


print(f"\nNama pembeli = {nama_pembeli.upper()}")
print(f"Total belanja = Rp,{total_belanja:,}")

if total_belanja >= 500000:
    harga_diskon = 0.10 * total_belanja
    print("Besar diskon 10%")
elif total_belanja >= 300000:
    harga_diskon = 0.05 * total_belanja
    print("Besar diskon 5%")
else:
    print("Anda tidak mendapatkan diskon")

total_akhir = total_belanja - harga_diskon
print(f"Total setelah diskon = Rp,{total_akhir:,}")

pembayaran = int(input("Masukan jumlah pembayaran anda = "))

if pembayaran < total_akhir:
    print("Uang tidak cukup")
else:
    print(f"Kembalian anda = Rp,{pembayaran - total_akhir:,}")



