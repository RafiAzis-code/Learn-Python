akun = {
    "admin": "12345",
    "user": "abcde"
}

def login():
    while True:
        username = input("Masukan username anda: ")

        if username not in akun:
            print("Akun tidak ditemukan")
            continue
        
        percobaan = 0
        max_percobaan = 3
        while percobaan < max_percobaan:
            
            password = input("Masukan password anda: ")

            percobaan += 1

            if password == akun[username]:
                    print("login berhasil !")
                    print(f"Selamat datang {username}")
                    return
                
            else:
                print(f"Password yang anda masukan salah sisa percobaan {max_percobaan - percobaan}")
        print(f"Anda gagal memasukan password sebanyak {percobaan}, anda telah diblokir")          

login()