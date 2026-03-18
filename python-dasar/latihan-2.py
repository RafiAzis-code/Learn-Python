# Studi kasus 2
# versi aku

password = input("Masukan password anda = ")
panjang_password = len(password)

jumlah_huruf_besar = 0
jumlah_huruf_kecil = 0
jumlah_angka = 0

if panjang_password < 8:
    print("Panjang minimal password minimal 8 karakter")

for i in password:

    cek_huruf_besar = i.isupper()
    cek_huruf_kecil = i.islower()
    cek_angka = i.isdigit()

    if i == " ":
        print("Tidak boleh ada spasi")
        break

    if cek_huruf_besar == True:
        jumlah_huruf_besar += 1

    elif cek_huruf_kecil == True:
        jumlah_huruf_kecil += 1

    elif cek_angka == True:
        jumlah_angka += 1

    else:
        print("Tidak sesuai standar password")


if jumlah_huruf_besar < 1 and jumlah_huruf_kecil < 1 and jumlah_angka < 1:
    print("Minimal ada 1 huruf besar, 1 huruf kecil dan, 1 karakter angka")

elif jumlah_huruf_besar < 1 and jumlah_huruf_kecil < 1:
    print("Minimal ada 1 huruf besar dan 1 huruf kecil")

elif jumlah_huruf_besar < 1 and jumlah_angka < 1:
    print("Minimal ada 1 huruf besar dan 1 karakter angka")

elif jumlah_huruf_kecil < 1 and jumlah_angka < i:
    print("Minimal ada 1 huruf besar dan 1 karakter angka")

else:
    print("Password berhasil dibuat")
        


# studi kasus 2
# versi chat gpt
password = input("Masukan password anda = ")

if len(password) < 8:
    print("Password minimal 8 karakter")

elif " " in password:
    print("Password tidak boleh mengandung spasi")

else:
    ada_huruf_besar = False
    ada_huruf_kecil = False
    ada_angka = False

    for karakter in password:
        if karakter.isupper():
            ada_huruf_besar = True
        elif karakter.islower():
            ada_huruf_kecil = True
        elif karakter.isdigit():
            ada_angka = True

    if not ada_huruf_besar:
        print("Harus ada minimal 1 huruf besar")
    elif not ada_huruf_kecil:
        print("Harus ada minimal 1 huruf kecil")
    elif not ada_angka:
        print("Harus ada minimal 1 angka")
    else:
        print("Password berhasil dibuat")