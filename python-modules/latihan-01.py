def informasi_barang():
    while True:
        nama_barang = input("Masukan nama barang: ").strip()

        if not nama_barang:
            print("Nama barang tidak boleh kosong")
            continue

        while True:
            try:
                harga_barang = input("Masukan harga barang: ").strip()
                if not harga_barang:
                    print("inputan tidak boleh kosong")
                    continue
                harga_barang = int(harga_barang)

                jumlah_barang = input("Masukan jumlah barang: ").strip()
                if not jumlah_barang:
                    print("inputan tidak boleh kosong")
                    continue
                jumlah_barang = int(jumlah_barang)

                hasil = harga_barang * jumlah_barang
                print(f"total belanja adalah {hasil}")

                return hasil

            except ValueError:
                print("harus angka")


def diskon(hasil):
    if hasil > 100000:
        potongan = hasil * 0.10
        total = hasil - potongan

        print(f"diskon {potongan}")
        print(f"total bayar adalah {total}")
    else:
        print("anda tidak mendapatkan diskon")
        print(f"total bayar adalah {hasil}")


def main():
    hasil = informasi_barang()
    diskon(hasil)


if __name__ == "__main__":
    main()