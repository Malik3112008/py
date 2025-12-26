data_siswa = [
    {
        "Nama": "Ahmad Zaky",
        "Kelas": "10 RPL",
        "Usia": 15,
        "Nilai_Bahasa_Inggris": 82,
        "Nilai_Bahasa_Indonesia": 80,
        "Nilai_Matematika": 85,
        "Nilai_Bahasa_Jawa": 78
    },
    {
        "Nama": "Siti Aminah",
        "Kelas": "10 Animasi",
        "Usia": 16,
        "Nilai_Bahasa_Inggris": 88,
        "Nilai_Bahasa_Indonesia": 85,
        "Nilai_Matematika": 70,
        "Nilai_Bahasa_Jawa": 80
    },
    {
        "Nama": "Budi Santoso",
        "Kelas": "11 TKJ",
        "Usia": 17,
        "Nilai_Bahasa_Inggris": 85,
        "Nilai_Bahasa_Indonesia": 88,
        "Nilai_Matematika": 90,
        "Nilai_Bahasa_Jawa": 82
    },
]

def tampilkan_siswa():
    if not data_siswa:
        print("Daftar siswa tidak ada. Coba jalankan program kembali.")
        return
    
    lebar = 115
    header = "<<====-------====>> Data Siswa <<====-------====>>"
    print("\n" + header.center(lebar))
    print("-" * lebar)
    print("{:<20} {:<15} {:<10} {:<15} {:<15} {:<15} {:<15}"
          .format("Nama", "Kelas", "Usia", "Bhs Inggris", "Bhs Indonesia", "Matematika", "Bhs Jawa"))
    print("=" * lebar)
    
    for siswa in data_siswa:
        print("{:<20} {:<15} {:<10} {:<15} {:<15} {:<15} {:<15}"
              .format(siswa["Nama"], siswa["Kelas"], siswa["Usia"],
                      siswa["Nilai_Bahasa_Inggris"], siswa["Nilai_Bahasa_Indonesia"],
                      siswa["Nilai_Matematika"], siswa["Nilai_Bahasa_Jawa"]))

def tambah_siswa():
    print("\n<==---=> Tambah Siswa Baru <=---==>")
    nama = input("Masukkan nama siswa -=>> ").strip()
    if not nama:
        print("Nama tidak boleh kosong!")
        return
    
    kelas = input("Masukkan kelas -=>> ").strip()
    if not kelas:
        print("Kelas tidak boleh kosong!")
        return
    
    try:
        usia = int(input("Masukkan usia -=>> "))
        if usia <= 0:
            print("Usia harus lebih dari 0!")
            return
        nilai_bahasa_inggris = int(input("Masukkan nilai Bahasa Inggris -=>> "))
        if not (0 <= nilai_bahasa_inggris <= 100):
            print("Nilai Bahasa Inggris harus antara 0 dan 100!")
            return
        nilai_bahasa_indonesia = int(input("Masukkan nilai Bahasa Indonesia -=>> "))
        if not (0 <= nilai_bahasa_indonesia <= 100):
            print("Nilai Bahasa Indonesia harus antara 0 dan 100!")
            return
        nilai_matematika = int(input("Masukkan nilai Matematika -=>> "))
        if not (0 <= nilai_matematika <= 100):
            print("Nilai Matematika harus antara 0 dan 100!")
            return
        nilai_bahasa_jawa = int(input("Masukkan nilai Bahasa Jawa -=>> "))
        if not (0 <= nilai_bahasa_jawa <= 100):
            print("Nilai Bahasa Jawa harus antara 0 dan 100!")
            return
    except ValueError:
        print("Input usia dan nilai harus berupa angka!")
        return

    siswa_baru = {
        "Nama": nama,
        "Kelas": kelas,
        "Usia": usia,
        "Nilai_Bahasa_Inggris": nilai_bahasa_inggris,
        "Nilai_Bahasa_Indonesia": nilai_bahasa_indonesia,
        "Nilai_Matematika": nilai_matematika,
        "Nilai_Bahasa_Jawa": nilai_bahasa_jawa
    }
    
    data_siswa.append(siswa_baru)
    print(f"\nSiswa {nama} berhasil ditambahkan!")

while True:
    print("\n" + "=" * 35)
    print("=== Data Sekolah ===".center(35))
    print("=" * 35)
    print("1. Tambah siswa")
    print("2. Tampilkan siswa")
    print("0. Keluar")
    print("-" * 35)
    
    menu = input("Masukkan pilihan anda: ").strip()
    
    if menu == "1":
        tambah_siswa()
    elif menu == "2":
        tampilkan_siswa()
    elif menu == "0":
        print("Terima kasih!")
        break
    else:
        print(f"Pilihan {menu} tidak valid. Silakan coba lagi.")