# C. Eksplorasi dan Analisis
daftar_siswa = []

def tambah_siswa(daftar_siswa):
    nama = input("Masukkan nama siswa: ")
    kelas = input("Masukkan kelas siswa: ")
    try:
        nilai = float(input("masukkan nilai siswa: "))
    except ValueError:
        print("input nilai tidak valid. harap masukkan angka.")
        return daftar_siswa 
    
    siswa_baru = {"nama": nama, "kelas": kelas, "nilai": nilai}
    daftar_siswa.append(siswa_baru)
    print(f"siswa {nama} berhasil di tambahkan.")
    return daftar_siswa

def tampilkan_siswa():
    if not daftar_siswa:
        print("belum ada data siswa.")
        return
    print("Data siswa: ")
    print("-" * 30)
    print("{:<10} {:<10} {:<5}". format("nama", "kelas", "nilai")) 
    print("-" * 30)
    for siswa in daftar_siswa:
        print("{:<10} {:<10} {:<5}".format(siswa["nama"], siswa["kelas"], siswa["nilai"]))
    print("-" * 30)

def hapus_siswa(daftar_siswa):
    nama_dihapus = input("masukkan nama siswa yang akan di hapus: ")
    for i in range(len(daftar_siswa)):
        if daftar_siswa[i]["nama"].lower() == nama_dihapus.lower():
            del daftar_siswa[i]
            print(f"siswa dengan nama {nama_dihapus} berhasil di hapus.")
            return daftar_siswa
    print(f"Siswa dengan nama {nama_dihapus} tidak di temukan.")

def cari_siswa(daftar_siswa):    
    nama = input("masukkan nama siswa: ")
    ditemukan = False
    for siswa in daftar_siswa:
        if siswa["nama"].lower() == nama.lower():
            print("Data siswa: ")
            print("-" * 30)
            print("{:<10} {:<10} {:<5}".format("nama", "kelas", "nilai"))
            print("-" * 30)
            print("{:<10} {:<10} {:<5}".format(siswa["nama"], siswa["kelas"], siswa["nilai"]))
            print("-" * 30)
            ditemukan = True
            break
    if not ditemukan:
        print(f"siswa dengan nama {nama} tidak ada di dalam daftar")

def rata_rata_nilai(nilai):
    if not daftar_siswa:
        print("tidak ada data siswa untuk di hitung rata rata")
        return None
    total_nilai = sum(siswa["nilai"] for siswa in daftar_siswa)
    return total_nilai / len(nilai)

while True:
    print("\nMenu Manajemen Data Siswa: ")
    print("1. Tambah Siswa")
    print("2. Tamplikan semua siswa")
    print("3. Hapus Siswa")
    print("4. cari siswa")
    print("5. rata rata nilai")
    print("0. keluar")

    pilihan = input("Masukkan pilihan Anda: ")

    if pilihan == "1":
        tambah_siswa(daftar_siswa)
    elif pilihan == "2":
        tampilkan_siswa()
    elif pilihan == "3":
        hapus_siswa(daftar_siswa)
    elif pilihan == "4":
        cari_siswa(daftar_siswa)
    elif pilihan == "5":
        rata_rata = rata_rata_nilai(daftar_siswa)
        if rata_rata is not None:
            print("rata rata nilai dari seluruh data siswa:")
            print(f"Rata-rata nilai = {rata_rata:.2f}")
    elif pilihan == "0":
        print("thanks")
        break
    else:
        print("Pilihan tidak valid. Silahkan coba lagi.")