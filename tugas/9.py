# D. studi kasus
import time

riwayat_peminjaman = []
daftar_buku = [
    {
        "Kode": "A001",
        "Judul": "Laskar Pelangi",
        "Penulis": "Andrea Hirata",
        "Tersedia": True,
        "Kategori": "Inspiratif",
        "Stok": 8
    },
    {
        "Kode": "A002",
        "Judul": "Bumi",
        "Penulis": "Tere liye",
        "Tersedia": True,
        "Kategori": "Fantasi, Petualangan",
        "Stok": 8
    },
    {
        "Kode": "A003",
        "Judul": "Dilan 1990",
        "Penulis": "Pidi Baiq",
        "Tersedia": True,
        "Kategori": "Romansa, Remaja",
        "Stok": 8
    },
    {
        "Kode": "A004",
        "Judul": "Ranah 3 Warna",
        "Penulis": "A. Fuadi",
        "Tersedia": True,
        "Kategori": "Inspiratif, Pendidikan",
        "Stok": 8
    },
    {
        "Kode": "A005",
        "Judul": "Ayat-Ayat Cinta",
        "Penulis": "Habiburrahman El shirazy",
        "Tersedia": True,
        "Kategori": "Romansa, Religi",
        "Stok": 8
    },
    {
        "Kode": "A006",
        "Judul": "Negeri 5 Menara",
        "Penulis": "A. Fuadi",
        "Tersedia": True,
        "Kategori": "Isnpiratif, Pendidikan",
        "Stok": 8
    },
    {
        "Kode": "A007", 
        "Judul": "Perahu Kertas", 
        "Penulis": "Dee Lestari", 
        "Tersedia": True,
        "Kategori": "Romansa, Remaja", 
        "Stok": 6
    },
    {
        "Kode": "A008", 
        "Judul": "Ronggeng Dukuh Paruk", 
        "Penulis": "Ahmad Tohari", 
        "Tersedia": True,
        "Kategori": "Sejarah, Sosial", 
        "Stok": 5
    },
    {
        "Kode": "A009", 
        "Judul": "Cantik Itu Luka", 
        "Penulis": "Eka Kurniawan", 
        "Tersedia": True,
        "Kategori": "Sastra, Fiksi Historis", 
        "Stok": 6
    },
    {
        "Kode": "A010", 
        "Judul": "Koala Kumal", 
        "Penulis": "Raditya Dika", 
        "Tersedia": True,
        "Kategori": "Komedi, Memoar", 
        "Stok": 5
    },
    {
        "Kode": "A011",
        "Judul": "Hujan Bulan Juni",
        "Penulis": "Sapardi Djoko Damono",
        "Tersedia": False,
        "Kategori": "Puisi, Sastra",
        "Stok": 0
    },
    {
        "Kode": "A012",
        "Judul": "Amba",
        "Penulis": "Laksmi Pamuntjak",
        "Tersedia": True,
        "Kategori": "Sejarah, Romansa",
        "Stok": 8
    },
    {
        "Kode": "A013",
        "Judul": "Anak Semua Bangsa",
        "Penulis": "Pramoedya Ananta Toer",
        "Tersedia": False,
        "Kategori": "Sejarah, Politik",
        "Stok": 0
    },
    {
        "Kode": "A014",
        "Judul": "Burung Kayu",
        "Penulis": "Goenawam Mohamad",
        "Tersedia": True,
        "Kategori": "Puisi, sastra",
        "Stok": 8
    },
    {
        "Kode": "A015",
        "Judul": "Indonesia Etc",
        "Penulis": "Elizabeth Pisani",
        "Tersedia": True,
        "Kategori": "Non-Fiksi",
        "Stok": 1
    },
    {
        "Kode": "A016",
        "Judul": "Pulang",
        "Penulis": "Leila S. Chudori",
        "Tersedia": False,
        "Kategori": "Fiksi",
        "Stok": 0
    },
    {
        "Kode": "A017",
        "Judul": "Bumi manusia",
        "Penulis": "Pramoedya Ananta Toer",
        "Tersedia": True,
        "Kategori": "Romantis",
        "Stok": 15
    }
]

def tampilkan_buku():
    if not daftar_buku:
        print("Daftar buku tidak ada. Coba jalankan program kembali.")
        return
    
    lebar = 125
    header = "<<====-------====>> Buku Yang Tersedia <<====-------====>>"
    print("\n" + header.center(lebar))
    print("-" * lebar)
    print("{:<10} {:<30} {:<29} {:<11} {:<26} {:<10}"
            .format("Kode", 
                    "Judul", 
                    "Penulis", 
                    "Stok", 
                    "Kategori", 
                    "Tersedia"
                    ))
    print("=" * lebar)
    for buku in daftar_buku:
        if buku ['Tersedia']:
            print("{:<10} {:<30} {:<30} {:<10} {:<29} {:<10}"
                .format(buku["Kode"], 
                        buku["Judul"], 
                        buku["Penulis"], 
                        buku["Stok"], 
                        buku["Kategori"], 
                        'Ya'))
    print()
    head = "<<====-------====>> Buku yang tidak tersedia <<====-------====>>"
    print(f"\n" + head.center(lebar))
    print("-" * lebar)
    print("{:<10} {:<30} {:<29} {:<11} {:<26} {:<10}"
            .format("Kode", 
                    "Judul", 
                    "Penulis", 
                    "Stok", 
                    "Kategori", 
                    "Tersedia"
                    ))
    print("=" * lebar)        
    buku_tidak_tersedia = [buku for buku in daftar_buku if not buku['Tersedia']]
    if buku_tidak_tersedia:
        for buku in buku_tidak_tersedia:
            print("{:<10} {:<30} {:<30} {:<10} {:<28} {:<10}"
                .format(buku["Kode"], 
                        buku["Judul"], 
                        buku["Penulis"], 
                        buku["Stok"], 
                        buku["Kategori"], 
                        'Tidak'))
    else:
        print("{:<10} {:<30} {:<29} {:<11} {:<26} {:<10}".format("-", "-", "-", "-", "-", "-"))

def buat_kode_buku():
    kode_buku = [buku["Kode"] for buku in daftar_buku if buku["Kode"].startswith("A")]
    if not kode_buku:
        return "B001" 
    kode_terakhir = max(int(kode[1:]) for kode in kode_buku)
    kode_baru = f"A{kode_terakhir + 1:03d}"
    return kode_baru

def tambah_buku():
    print("\n<==---=> Tambah Buku Baru <=---==>")
    judul = input("Masukkan judul buku -=>> ")
    penulis = input("Masukkan penulis -=>> ")
    kategori = input("Masukkan kategori -=>> ")
    stok = int(input("Masukkan jumlah stok -=>> "))

    kode_baru = buat_kode_buku()
    buku_baru = {
        "Kode": kode_baru,
        "Judul": judul,
        "Penulis": penulis,
        "Tersedia": True,
        "Kategori": kategori,
        "Stok": stok
    }
    
    daftar_buku.append(buku_baru)
    print(f"\nBuku berhasil ditambahkan dengan Kode: {kode_baru} ")

def cari_buku():
    print("\n<==---=> Mencari buku <=---==>")
    keyword = input("Masukkan Kode, judul, penulis, atau kategori buku ->  ").lower()
    hasil = [buku for buku in daftar_buku 
                if keyword in buku["Kode"].lower()
                or keyword in buku["Judul"].lower() 
                or keyword in buku["Penulis"].lower() 
                or keyword in buku["Kategori"].lower()]
                
    if hasil:
        print("\nHasil pencarian:")
        print("-" * 125)
        print("{:<10} {:<30} {:<29} {:<11} {:<26} {:<10}"
                .format("Kode", 
                        "Judul", 
                        "Penulis", 
                        "Stok", 
                        "Kategori", 
                        "Tersedia"
                        ))
        print("="*125)
        for buku in hasil:
            print("{:<10} {:<30} {:<30} {:<10} {:<28} {:<10}"
                    .format(buku["Kode"], 
                            buku["Judul"], 
                            buku["Penulis"], 
                            buku["Stok"], 
                            buku["Kategori"], 
                            'Ya' if buku['Tersedia'] else 'Tidak'))
            
    else:
        print("Buku tidak ditemukan.")
    
def edit_buku():
    print("\n<==---=> Edit Buku <=---==>")
    kode = input("Masukkan kode buku yang ingin di edit: ")
    buku_ditemukan = None

    for buku in daftar_buku:
        if buku["Kode"] == kode:
            buku_ditemukan = buku
            break

    if buku_ditemukan:

        judul_baru = input(f"Judul ({buku_ditemukan['Judul']}): ") or buku_ditemukan['Judul']
        penulis_baru = input(f"Penulis ({buku_ditemukan['Penulis']}): ") or buku_ditemukan['Penulis']
        kategori_baru = input(f"Kategori ({buku_ditemukan['Kategori']}): ") or buku_ditemukan['Kategori']
        stok_baru = input(f"Stok ({buku_ditemukan['Stok']}): ")
        stok_baru = int(stok_baru) if stok_baru.isdigit() else buku_ditemukan['Stok']
        tersedia_baru = input(f"Tersedia (ya/tidak) ({'ya' if buku_ditemukan['Tersedia'] else 'tidak'}): ")
        tersedia_baru = True if tersedia_baru.lower() == 'ya' else False

        buku_ditemukan['Judul'] = judul_baru
        buku_ditemukan['Penulis'] = penulis_baru
        buku_ditemukan['Kategori'] = kategori_baru
        buku_ditemukan['Stok'] = stok_baru
        buku_ditemukan['Tersedia'] = tersedia_baru

        print("\nBuku berhasil diperbarui!")
    else:
        print(f"Buku dengan kode {kode} tidak ditemukan di dalam daftar")

def pinjam_buku():
    print("\n<==---=> Pinjam Buku <=---==>")
    kode = input("Masukkan kode buku yang ingin dipinjam: ")
    buku_ditemukan = None

    for buku in daftar_buku:
        if buku["Kode"] == kode:
            buku_ditemukan = buku
            break

    if buku_ditemukan['Stok'] == 0:
        buku_ditemukan['Tersedia'] = False

    if buku_ditemukan:
        if buku_ditemukan['Tersedia'] and buku_ditemukan['Stok'] > 0:
            buku_ditemukan['Stok'] -= 1
            if buku_ditemukan['Stok'] == 0:
                buku_ditemukan['Tersedia'] = False
            print(f"Buku '{buku_ditemukan['Judul']}' berhasil dipinjam!")

            peminjaman = {
                "Kode": buku_ditemukan["Kode"],
                "Judul": buku_ditemukan["Judul"],
                "Penulis": buku_ditemukan["Penulis"],
                "Kategori": buku_ditemukan["Kategori"],
                "Peminjaman": time.strftime("%d-%m-%Y %H:%M:%S")
            }
            riwayat_peminjaman.append(peminjaman)
        else:
            print("Buku tidak tersedia untuk dipinjam.")
    else:
        print(f"Buku dengan kode {kode} tidak ditemukan.")

def riwayat_peminjaman_buku():
    header = "<<====-------====>> Riwayat Peminjaman Buku <<====-------====>>"
    lebar = 130
    if riwayat_peminjaman:
        print("\n" + header.center(lebar))
        print("-" * lebar)
        print("{:<10} {:<30} {:<29} {:30} {:<26}"
                .format("Kode", 
                        "Judul", 
                        "Penulis", 
                        "Kategori", 
                        "Tanggal Peminjaman"
        ))
        print("=" * lebar)

        for peminjaman in riwayat_peminjaman:
            print("{:<10} {:<30} {:<29} {:30} {:<26}"
                    .format(peminjaman["Kode"], 
                            peminjaman["Judul"], 
                            peminjaman["Penulis"],
                            peminjaman["Kategori"],
                            peminjaman["Peminjaman"]
            ))

    else:
        print("\n" + header.center(lebar))
        print("-" * lebar)
        print("{:<10} {:<30} {:<29} {:30} {:<26}"
                .format("Kode", 
                        "Judul", 
                        "Penulis", 
                        "Kategori", 
                        "Tanggal Peminjaman"
        ))
        print("=" * lebar)
        print("{:<10} {:<30} {:<29} {:30} {:<26}"
                    .format("-",
                            "-",
                            "-",
                            "-",
                            "-"
        ))

def loading(teks="Memproses"):
    print(teks, end="", flush=True)
    for _ in range(8):  
        print(" -", end="", flush=True)
        time.sleep(1)
    print("\n Selesai!")

while True:
    kode_admin = input("masukkan kode akses -=>> ")
    print("\nmemeriksa kode akses")
    loading()

    if kode_admin == "3112008":
        print("Selamat datang admin")
        while True:
            print()
            lebar = 35
            print("-" * lebar)
            header = "<==--=>> Menu Perpustakaan <=--==>>"
            print(header.center(lebar))
            print("=" * lebar)
            print("1. Tampilkan buku")
            print("2. Tambahkan buku")
            print("3. Cari buku")
            print("4. Edit buku")
            print("5. Riwayat peminjaman buku")
            print("0. Keluar kode admin")
            print("-" * lebar)

            pilihan_admin = input("masukkan pilihan anda -=>> ")

            if pilihan_admin == "1":
                tampilkan_buku()
            elif pilihan_admin == "2":
                tambah_buku()
            elif pilihan_admin == "3":
                cari_buku()
            elif pilihan_admin == "4":
                edit_buku()
            elif pilihan_admin == "5":
                riwayat_peminjaman_buku()
            elif pilihan_admin == "0":
                print("thanks")
                break
            else:
                print(f"Pilihan {pilihan_admin} tidak terdaftar ke dalam menu, silahkan coba kembali") 
        
    elif kode_admin == "29102009":
        print("Selamat datang Pengguna")

        while True:
            print()
            lebar = 35
            print("-" * lebar)
            header = "<==--=>> Menu Perpustakaan <=--==>>"
            print(header.center(lebar))
            print("=" * lebar)
            print("1. Tampilkan buku")
            print("2. Cari buku")
            print("3. Pinjam buku")
            print("0. Keluar kode pengguna")
            print("_" * lebar)
            
            pilihan_pengguna = input("masukkan pilihan anda -=>> ")

            if pilihan_pengguna == "1":
                tampilkan_buku()
            elif pilihan_pengguna == "2":
                cari_buku()
            elif pilihan_pengguna == "3":
                pinjam_buku()
            elif pilihan_pengguna == "0":
                print("thanks")
                break
            else:
                print(f"Pilihan {pilihan_pengguna} tidak terdaftar ke dalam menu, silahkan coba kembali")
    else:
        print(f"kode {kode_admin} tidak cocok. masukkan kode kembali") 