saldo = 1000000

def menu():
    print("\n\n=== ATM SEDERHANA ===")    
    print("1. Cek Saldo ") 
    print("2. Tarik Uang") 
    print("3. Setor Uang") 
    print("4. Keluar ") 

def cek_saldo():
    print(f"Saldo sebanyak Rp.{saldo:,}".replace(",","."))

def tarik_uang():
    global saldo

    input_user = input("Berapa yang ingin anda tarik: ").strip()

    if not input_user:
        print("Input tidak boleh kosong")
        return

    try:
        jumlah = int(input_user)
    except ValueError:
        print("Input harus berupa angka")
        return

    if jumlah < 1:
        print("Jumlah harus lebih dari 0")
        return

    if jumlah > saldo:
        print("Saldo tidak mencukupi")
        return

    saldo -= jumlah

    print(f"Penarikan tunai sebanyak Rp.{jumlah:,} berhasil".replace(",","."))
    print(f"Sisa saldo anda Rp.{saldo:,}".replace(",","."))

def setor_uang():
    global saldo

    input_user = input("Berapa yang yang ingin anda setor: ").strip()

    if not input_user:
        print("inputan tidak boleh kosong")
        return

    try:
        jumlah = int(input_user)
    except ValueError:
        print("inputan haruslah angka")
        return

    if jumlah < 1:
        print(f"inputan haruslah lebih dari 0")
        return

    saldo += jumlah
    print(f"Setor uang sebanyak Rp.{jumlah:,} berhasil".replace(",","."))
    print(f"Sisa saldo anda Rp.{saldo:,}".replace(",","."))

while True:
    menu()
    pilihan = input("Masukan pilihan anda 1 - 4: ")

    if pilihan == "1":
        cek_saldo()
    elif pilihan == "2":
        tarik_uang()
    elif pilihan == "3":
        setor_uang()
    elif pilihan == "4":
        print("Terima kasih sudah menggunakan layanan kami")
        break
    else:
        print("Pilihan yang anda masukan salah, haruslah angka dari 1 - 4")



    

