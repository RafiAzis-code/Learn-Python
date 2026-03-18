# Fungsi atau function adalah blok kode yang dapat digunakan berulang kali.
# function membantu kita menulis kode yang lebih teroganisir, mudah dibaca, dan mudah dipelihara
# dengan function, kita tidak perlu menulis kode yang sama berulang ulang kali

# membuat function
# function dibuat menggunakan kata kunci def 
# lalu diikuti dengan nama function dan diakhiri dengan kurung buka dan kurung tutup
# biasanya nama fungsi seperti nama variabel, snake_case dan huruf kecil semua 
# isi function harus ada indentasi untuk menandakann bahwa bagian kode tersebut merupakan isi dari fuction
# untuk memanggil function, bisa kita panggil menggunakan nama_function diikuti dengan kurung buka tutup

def fungsi_print(): # membuat fungsi
    # kode yang akan dijalankan 
    print("hello world")

# memanggil fungsi
fungsi_print()

# function dengan parameter, parameter memungkinkan kita menggirimkan  data ke function
# caranya kita bisa tambahkan nama parameter diantara kurung buka dan kurung tutup di function
# jika kita ingin menambahkan lebih dari satu parameter, kita bisa gunakan karakter , sebagai pemisah parameter 
# saat memanggil fungsi kita wajib mengisi, parameternya

def sapa_nama(nama):
    print(f"Hallo {nama}")

sapa_nama("Sulthan rafi azis")

def hitung_luas_persegi(panjang, lebar):
    hasil_luas = panjang * lebar
    print(f"Hasil luas dari panjang {panjang} dengan lebar {lebar} adalah {hasil_luas} ")

hitung_luas_persegi(10, 5)

# function dengan return value, 
# saat memmbuat function, mungkin kita ingin fucntion tersebut melakukan suatu kegiatan dan kita mendapatkan hasil dari kegiatan tersebut
# function bisa mengembalikan nilai dari dari kegiatan yang dilakukan didalam fuction 
# fuction bisa mengembalikan nilai menggunakan kata kunci return
# setelah kata kunci return, diikuti dengan nilay yang akan dikembalikan di function tersebut

def hitung_luas_lingkaran(radius):
    pi = 3.14
    luas = pi * radius * radius
    return luas

luas1 = hitung_luas_lingkaran(10)
luas2 = hitung_luas_lingkaran(5)

print("luas lingkaran 1", luas1)
print("luas lingkaran 2", luas2)
print(f"luas gabungan {luas1 + luas2}")


# default parameter 
# saat kita membuat parameter kita wajib memasukan nilai pada parameter tersebut,
# namun kita juga bisa menentukan default parameter, yaitu nilai awal untuk parameter tersebut 
# hal ini menjadikan kita tidak mengisi nilai pada parameter tersebut, maka parameter tersebut akan menggunakan nilai awal
# posisi default parameter, cukup tambahkan =(sama dengan)

def sapaan(nama, sapaan="hello"):
    print(sapaan ,nama)

sapaan("gilbert") # menggunakan default
sapaan("frieren", "haii") # menggunakan hai

# keyword argument
# argument adalah nilai yang kita isi untuk mengisi nilai parameter
# saat memanggil function, posisi argument harus sama dengan posisi parameter di function
# namun jik kita ingin mengubah posisi argument, sehingga posisinya tidak harus sama dengan parameter, maka kita harus menyebutkan nama parameternya saat memenggil function
# fitur ini disebut keyword argument 
# saat menggunakan keyword argument kita bisa mengkombinasikannya dengan argument biasa

def perkenalan(nama, umur, kota):
    print(f"hallo nama saya {nama}, umur saya {umur}, saya berasal dari {kota}")

# mengikuti posisi parameter
perkenalan("sulthan rafi azis", 21, "samarinda")

# acak dengan menuliskan nama parameter terlebih dahulu
perkenalan(umur=21, nama="gibran", kota="sukomuluy0")

# local variable
# saat kita membuat function, maka variable tersebut bersifat local di function, artinya tidak bisa digunakan diluar function
def fungsi_test():
    x = 10 # local variable
    print("ini adalah nilai x ",x)
    return x

fungsi_test()
# print(x) # tidak bisa diakses karena cuman ada di def tersebut

# global variable
# variable global bisa digunakan didala, function tetapi tidak bisa dirubah jika ingin dirubah tambahkan keyword global

pokemon = "charizard" # global
def global_variabel():
    global pokemon # membuat agar variable didalam function diterapkan diglobal
    pokemon = "turtle" # mengubah variable global
    print(pokemon)

global_variabel()
print(pokemon)


# parameter dinamis 
# kita bisa menambahkan tanda * sebelum nama parameter untuk memberi tahu bahwa itu adalah parameter dinamis berupa list
# atau kita bisa gunakan tanda ** sebelum nama parameter untuk memberi tahu bahwa itu adalah parameter berupa dictionary 
def dinamis_list(*list):
    for i in list:
        print(i)

dinamis_list(1, 4, 5, 7, 8, 9, 10,)

def dinamis_dict(**dict):
    for key, value in dict.items():
        print(f"{key} = {value}")

dinamis_dict(nama="Sulthan rafi azis", umur=21, tinggi=180)