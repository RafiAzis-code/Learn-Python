import matematika

def main(): 
    # gunakan fungsi dari modules matematika
    hasil1 = matematika.tambah(10, 10)
    hasil2 = matematika.bagi(10, 0)

    print(f"Hasil 10 + 10 adalah {hasil1}")
    print(f"Hasil 10 / 0 adalah hasil {hasil2}")

    print(f"Nilai pi adalah {matematika.PI}")
    print(f"Pembuat modules matematika adalah {matematika.NAMA_PEMBUAT}")

if __name__ == "__main__": # hanya dijalankan ketika program ini dijalankan langsung
    main()


