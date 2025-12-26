import random
import string
import datetime

def code_random(length = 5):
    karakter = string.ascii_uppercase.lower() + string.digits  
    kode = ''.join(random.choice(karakter) for _ in range(length))
    return kode

harga_barang = [1500,7000,60500,1500]
nama_barang = ["sunco","so clin","mama lemon","susu"]

belanjaan = {}
counter = 0
total = 0
index = 0

print("selamat di datan di toko BELERICK")
print("daftar produk hari ini:")
for i in nama_barang:
    counter += 1
    print(f"{counter}. {i:13} - Rp.{harga_barang[counter-1]:,}")
print("5. kirim")
print("6. cek keranjang anda sekarang")
print("7. hapus salah satu belanjaan")
print("8. batal kan pembelanjaan")
while True:
    pilih = int(input("mau belanja apa hari ini (1/2/3/4): "))
    if pilih in (1,2,3,4):
        index = pilih - 1
        if index in belanjaan:
            belanjaan[index] += 1
        else:
            belanjaan[index] = 1
        total += harga_barang[index]
        print(f"berhasill menambahkan {nama_barang[index]}")
    elif pilih == 5:
        yon = input("Masih ingin nambah tau tidak (y/n): ")
        if len(belanjaan) == 0:
            print("anda belum membeli barang, silahkan membeli terlebih dahulu")
        elif yon.lower() == "y":
            continue
        elif yon.lower() == "n":
            break
        else:
            break
    elif pilih == 6:
        if len(belanjaan) == 0:
            print("anda belum membeli barang, silahkan membeli terlebih dahulu")
        else:
            print("barang belanjaan anda:")
            for i, idx in enumerate(belanjaan, start = 1):
                print(f"{i}. {nama_barang[idx]} - Rp.{harga_barang[idx]}")
            nambah = input("apakah anda masih ingin menambah barang belanjaan? (y/n): ")
            if nambah.lower() == "y":
                continue
            else:
                break
    elif pilih == 7:
        if len(belanjaan) == 0:
            print("anda belum membeli barang, silahkan membeli terlebih dahulu")
        else:       
            print("pilihan dalam keranjang:")
            for x, idx in enumerate(belanjaan, start = 1):
                print(f"{x}. {nama_barang[idx]} - Rp.{harga_barang[idx]}")
            hapus = int(input("pilih nomor mana yang ingin di hapus: "))
            if 1 <= hapus <= len(belanjaan):
                itemdihapus = belanjaan.pop(hapus - 1)
                total -= harga_barang[itemdihapus]
                print(f"{nama_barang[itemdihapus]} telah di hapus dari keranjang")
                print("barang belanjaan anda sekarang")
                for i, idx in enumerate(belanjaan, start = 1):
                    print(f"{i}. {nama_barang[idx]} - Rp.{harga_barang[idx]}")
    elif pilih == 8:
        print("terimaksih telah datang walau ngga jadi beli, jangan lupa datang lagi yawwww :)")
        exit()
    else:
        print("pilihan tidak tersedia di toko belerick ")

totalitem = sum(belanjaan.values())
print("\n           TOKO BELERICK")
print("=======================================")
print("Kode pembelian:", code_random(6),"    kasir: MALIK")
print("=======================================")
nomor = 1
for idx,jumlah in belanjaan.items():
    print(f"{nomor}. {nama_barang[idx]:20} x{jumlah:<3} Rp. {harga_barang[idx]:,}")
    nomor += 1

diskon = 0
if total >= 50000:
    diskon = int(total * 10) / 100
    print(f"Disc.                         Rp. {int(diskon):,}")

print("--------------------------------------")
print("--------------------------------------")
print(f"Total item               x{totalitem:<3} Rp. {total:,}")
print(f"Total Disc.                   Rp. {int(diskon):,}")
totalsetelahdiskon = int(total - diskon)
print(f"Total belanja.                Rp. {totalsetelahdiskon:,}")
print("=======================================")
print("Tanggal:",datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"))