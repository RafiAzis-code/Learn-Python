# soal 1
data = [10, 20, 30, 40, 50]
data.append(60)
data.remove(20)
print(data)
print(f"panjang list : {len(data)}\n")

#soal2
angka = [4, 7, 1, 9, 2, 8]
print("\nGenap")
for i in angka:
    if i % 2 == 0:
        print(i)

print("\nGanjil")
for i in angka:
    if i % 2 == 1:
        print(i)

# soal3
hari = ("senin", "selasa", "rabu", "kamis", "jum'at")

print(f"\n\nhari pertama : {hari[0]}")
print(f"hari terakhir : {hari[-1]}")
print(f"panjang tuple : {len(hari)}\n\n")

#soal 4
mahasiswa = {
    "nama" : "budi",
    "umur" : 20,
    "jurusan" : "informatika"
}

for key, value in mahasiswa.items():
    print(f"{key} : {value}")

# soal 5
nilai = {
    "andi": 80,
    "budi": 65,
    "citra": 90,
    "dedi": 55
}

print("\n\nmahasiswa lulus")
for key, value in nilai.items():
    if value >= 70:
        print(key)

# soal 6
A = {1,2,3,4}
B = {3,4,5,6}

gabungan = A.union(B)
print(f"\n\n{gabungan}")

irisan = A.intersection(B)
print(irisan)

perbedaan = A.difference(B)
print(f"{perbedaan}\n\n")

# soal 7
data = [5, 2, 8, 1, 9, 3]
terbesar = data[0]
terkecil = data[0]

for i in data:
    if i > terbesar:
        terbesar = i
    if i < terkecil:
        terkecil = i

print(terbesar)
print(terkecil)