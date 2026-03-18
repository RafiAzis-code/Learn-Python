# Kontrol alur program
# konrol alur progam adalah cara mengatur program berdasarkan kondisi atau situasti tertentu, kontorl alur program dapat melakukan aksi atau keputusan tertentu tergantung situasi

# Pernyataan if, kode akan dijalankan jika kondisi bernilai true
# contoh
umur = 21
if umur > 18: # Mengecek apakah umur(21) > 18
    print("Anda sudah dewasa") # jika true mencetak ini, jika false tidak terjadi apa apa

# Peryataan if else, jika kondisi if tidak terpenuhi otomatis menjalankan kondisi else
# contoh
uang = int(input(f"Berapa uang anda ? :Rp."))
if uang > 2000000: #kondisi utama
    print(f"Uang anda banyak Rp.{uang:,}".replace(",","."))
else: # jika kondisi utama tidak terpenuhi jalankan ini
    print(f"Uang andaa sedikit cuman Rp.{uang:,}".replace(",","."))

# pernyataan if elif else, untuk mengecek beberapa kondisi secara berurutan

nilai = int(input("Masukan nilai ujian anda 1 - 100: "))

if nilai < 0 or nilai > 100: #if dengan operator logika
    print("Inputan anda salah")
elif nilai >= 90:
    print("Selamat anda mendapatkan nilai A")
elif nilai >= 70:
    print("Selamat anda mendapatkan nilai B")
else:
    print("Anda tidak lolos ujian")


# Nested if, if bersarang atau if didalam if
# contoh 

umur = int(input("Masukan umur anda : "))
nilai = int(input("Masukan nilai anda : "))

if umur < 20:
    print("Anda masih muda")
    if nilai > 90:
        print("Anda adalah orang jenius")
    else:
        print("anda adalah orang yang biasa biasa saja")
else:
    print("Anda sudah tua")


# Pernyataan match case
hari = input("Ini hari apa ?").lower()

match hari:
    case "senin" | "selasa" | "rabu" | "kamis" | "jum'at":
        print("Ini adalah hari kerja")
    case "sabtu" | "minggu":
        print("Ini adalah hari libur")
    case _:
        print("inputan anda salah")

# conditional expression (ternary operator)
angka = int(input("Masukan angka ? "))
hasil = "positif" if angka > 0 else "negative" # satu baris supaya lebih singkat

print(f"angka tersebut merupakan bilangan {hasil}")

