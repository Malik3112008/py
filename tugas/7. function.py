# B. praktikum 
#   1. Struktur Function
def namaFungsi():
    print("Hai")
namaFungsi()
print()

#   2. Macam Function : Function Dasar
def pembukaan():
    print("=======================================")
    print("Selamat datang di PT SIDO MAKMUR SELALU")
    print("=======================================\n")
    print("Hai, Admin..")
pembukaan()
print()

#   3. Macam Function : Fungsi Dengan Parameter
# soal 
def pembukaan (namaAdmin, namaPT):
    print("==================================")
    print(f"selamat datang di {namaPT}")
    print("==================================\n")
    print(f"Hai, Admin {namaAdmin}")
admin = int(input("masukkan kode pegawai = "))  
daftar_admin = { "1345" : "Nadia", "3212" : "Tonny"}
pembukaan("SIDO MAKMUR SELALU", admin)

# jawaban
def pembukaan(namaPT,namaAdmin):
    print("==================================")
    print(f"selamat datang di {namaPT}")
    print("==================================\n")
    print(f"Hai, Admin {namaAdmin}")
    
admin = int(input("masukan kode pegawai = "))
daftar_admin = { 1345 : "Nadia", 3212 : "Tonny"}
pembukaan("SIDO MAKMUR SELALU", daftar_admin[admin])

#   4. MACAM FUNCTION : FUNGSI DENGAN NILAI BALIK
pendapatan = 1500000
saldo = 2000000

def tambah_saldo(dt):
    global saldo
    return saldo + dt

def pembukaan(namaAdmin, namaPT):
    print("==================================")
    print(f"selamat datang di {namaPT}")
    print("==================================\n")
    print(f"Hai, Admin {namaAdmin}")
    pilih = input(f"pendapatan kemarin adalah Rp.{pendapatan} , apakah anda ingin menambahkan pendapatan ke saldo ? (y/n): ")
    if pilih == "y":
        print(f"saldo sekarang adalah Rp.{tambah_saldo(pendapatan)}")
    else:
        print("peringatan : pendapatan kemarin belum direkap")
daftar_admin = { 1345 : "Nadia", 3212 : "Tonny"}
admin = int(input("Masukkan kode pegawai = "))
pembukaan(daftar_admin[admin], "SIDO MAKMUR SELALU")