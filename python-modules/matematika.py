# Modules matematika
def tambah(a, b):
    return a + b

def kurang(a, b):
    return a - b

def kali(a, b):
    return a * b

def bagi(a, b):
    if b != 0:
        return a / b
    else:
        print("Pembagi tidak boleh 0")
    
PI = 3.14
NAMA_PEMBUAT = "Sulthan Rafi Azis"

# Pattern_name == "main"
# saat kita membuat kode didalam file.py, kadang kita ingin kode hanya dijalankan jika file tersebut dijalankan sebagai program utama, bukan saat di-import sebagai module
# untuk memberitahu bagaimana kode yang akan dijalankan sebagai program utama (main), maka kita perlu mengecek variabel bawaan python bernama __name__, jika nilainya string __main__, maka artinya file tersebut sedang dijalankan sebagai program utama 

# Pattern name
if __name__ == "__main__":
    print("====== Sedang melakukan testing =======")

    