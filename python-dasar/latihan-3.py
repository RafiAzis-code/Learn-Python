# lengkapi
# Inisialisasi data (Struktur Data)
inventaris = {
    "Laptop": 10,
    "Mouse": 25
}

def tampilkan_menu():
    print("\n--- Menu Inventaris ---")
    print("1. Lihat Stok")
    print("2. Tambah Barang Baru")
    print("3. Keluar")

def tampilkan_stok():
    print("\nStok Saat Ini:")
    for key, value in inventaris.items():
        print(f"{key} = {value}")
    pass

def tambah_barang():
    nama_barang = input("Masukkan nama barang: ").strip().capitalize()

    if nama_barang in inventaris:
        print("Barang sudah ada")

    else:
        jumlah = int(input("Masukan jumlah barang: "))
        inventaris.update({nama_barang :  jumlah})
    

# Main Program Loop
while True:
    tampilkan_menu()
    pilihan = input("Pilih menu (1-3): ")
    
    if pilihan == '1':
        tampilkan_stok()
    elif pilihan == '2':
        tambah_barang()
    elif pilihan == '3':
        print("Terima kasih!")
        break
    else:
        print("Pilihan tidak valid.")