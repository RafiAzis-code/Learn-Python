daftar_tugas = {
    "1" : "Belajar",
    "2" : "Menyapu",
}

def menu():
    print("\n\nProgram Todo list")
    print("1. Lihat tugas")
    print("2. Tambah tugas")
    print("3. Tandai selesai")
    print("4. Hapus tugas")
    print("5. Keluar")

def lihat_tugas():
    for key, value in daftar_tugas.items():
        print(f"Tugas-{key} : {value}")


def tambah_tugas():
    tugas = input("Masukan Tugas: ").strip().capitalize()

    if tugas in daftar_tugas.values():
        print("Tugas ini sudah ada")
        return
    
    no_tugas = 1 + len(daftar_tugas)
    no_tugas = str(no_tugas)

    daftar_tugas[no_tugas] = tugas

    print(f"Tugas {tugas} berhasil ditambahkan")


def tandai_selesai():
    tugas = input("Masukan tugas yang ingin ditandai selesai dalam bentuk no: ")
    daftar_tugas[tugas] += "[done !]" 

def hapus_tugas():
    tugas = input("Masukan tugas yang ingin dihapus dalam bentuk no: ")
    del daftar_tugas[tugas]

while True:
    menu()

    pilihan = input("Masukan pilihan 1 - 5: ")

    if pilihan == "1":
        lihat_tugas()
    elif pilihan == "2":
        tambah_tugas()
    elif pilihan == "3":
        tandai_selesai()
    elif pilihan == "4":
        hapus_tugas()
    elif pilihan == "5":
        print("Terima kasih sudah menggunakan program ini")
        break
    else:
        print("inputan hanya bisa 1 - 5")