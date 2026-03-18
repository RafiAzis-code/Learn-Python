mahasiswa = {
   "Andi" : 100,
   "Farhan" : 80,
}

def menu():
   print("\n\n=== SISTEM NILAI MAHASISWA ===")
   print("1. Tambah Mahasiswa") 
   print("2. Lihat Semua Nilai") 
   print("3. Rata-rata Nilai") 
   print("4. Nilai Tertinggi") 
   print("5. Update Nilai Mahasiswa")
   print("6. Hapus Mahasiswa")
   print("7. Keluar")


def tambah_mahasiswa():
   nama_mahasiswa = input("Masukan nama mahasiswa: ").strip().capitalize()

   if nama_mahasiswa in mahasiswa:
      print(f"Mahasiswa {nama_mahasiswa } sudah terdaftar")
   else:
      try:
         nilai = int(input(f"Masukan nilai mahasiswa {nama_mahasiswa}: "))
         if nilai < 0 or nilai > 100:
            print("inputan salah hanya bisa 0 - 100")
         else:
            mahasiswa[nama_mahasiswa] = nilai
            print(f"Mahasiswa {nama_mahasiswa} berhasil ditambahkan")
      except ValueError:
         print("Input salah !!!, Nilai harus berupa angka")

def daftar_nilai():
   for key, value in mahasiswa.items():
      if value >= 85:
         nilai = "A"
      elif value >= 70:
         nilai = "B"
      elif value >= 60:
         nilai = "C"
      else:
         nilai = "D"
      
      print(f"{key} = {value} {nilai}")      

def rata_rata_nilai():
   jumlah_nilai = sum(mahasiswa.values()) 
   nilai_rata_rata = jumlah_nilai / len(mahasiswa)
   print(f"Rata-rata nilai kelas adalah {nilai_rata_rata:.2f}")

def nilai_tertinggi():
   mahasiswa_nilai_tertinggi = max(mahasiswa, key=mahasiswa.get)
   nilai = mahasiswa[mahasiswa_nilai_tertinggi]

   print(f"Mahasiwa dengan nilai tertinggi\n{mahasiswa_nilai_tertinggi} : {nilai}")

def update_nilai():
   nama_mahasiswa = input("Masukan nama mahasiswa yang nilainya akan diupdate: ").strip().capitalize()
   if nama_mahasiswa in mahasiswa:
      nilai_update = int(input("Masukan nilai baru: "))
      mahasiswa[nama_mahasiswa] = nilai_update
   else:
      print(f"tidak ada mahasiswa bernama: {nama_mahasiswa}")

def hapus_mahasiswa():
   nama_mahasiswa = input("Masukan nama mahasiswa yang akan dihapus: ").strip().capitalize()

   if nama_mahasiswa in mahasiswa:
      del mahasiswa[nama_mahasiswa]
      print(f"Mahasiswa: {nama_mahasiswa} sudah terhapus")
   else:
      print(f"Tidak ada mahasiswa bernama {nama_mahasiswa}")


while True:
   menu()
   pilihan = input("Masukan pilihan anda 1-7: ")

   if pilihan == "1":
      tambah_mahasiswa()
   elif pilihan == "2":
      daftar_nilai()
   elif pilihan == "3":
      rata_rata_nilai()
   elif pilihan == "4":
      nilai_tertinggi()
   elif pilihan == "5":
      update_nilai()
   elif pilihan == "6":
      hapus_mahasiswa()
   elif pilihan == "7":
      print("Terima kasih sudah menggunakan program saya")
      break
   else:
      print("Inputan salah hanya bisa memilih dari 1 - 7")









