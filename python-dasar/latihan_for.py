for i in range(1, 11):
    print(f"angka ke-{i}")

for i in range(1, 21):
    if i % 2 == 0:
        print(f"angka genap-{i}")

for i in range(1, 101):
    print(f"angka ke-{i}")


for i in range(1, 6):
    print(f"*" * i)

for i in range(5, 0, -1):
    print(f"*" * i)


for i in range(1, 11):
    for j in range(1,11):
        hasil = i * j
        print(f"{i} * {j} = {hasil}")

kata = input("Masukan kata : ").lower()
jumlah_huruf_vokal = 0
jumlah_huruf_non_vokal = 0
for vokal in kata:
    match vokal:
        case "a" | "i" | "u" | "e" | "o" :
            print(f"{vokal} adalah huruf vokal")
            jumlah_huruf_vokal += 1
        case _:
            print(f"{vokal} bukan huruf vokal")
            jumlah_huruf_non_vokal += 1

print(f"huruf vokal dari kata {kata} berjumlah = {jumlah_huruf_vokal}")
print(f"huruf non vokal dari kata {kata} berjumlah = {jumlah_huruf_non_vokal}")

    
