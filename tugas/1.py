import datetime

hargaproduk = [32000,13000,15000,11000]
namaproduk = [
    "sunco", 
    "so klin", 
    "sun light", 
    "mie telor"
]
belanjaan = []
totalbelanja = 0 
counter = 0 
index = 0
print("selamat datang di toko makmur jaya")
print("daftar produk hari ini : ")
for np in namaproduk:
    counter += 1
    print(f"{counter}. {np} - Rp. {hargaproduk[counter-1]:,}")
    index += 1
print("5. kirim")
print("6. hapus salah satu barang")
print("7. batalkan pembelian")
while True:
    pilihan = int(input("mau belanja apa hari ini (1/2/3/4/5/6) ? "))
    if pilihan in [1, 2, 3, 4]:
        index = pilihan - 1
        belanjaan.append(index)
        totalbelanja += hargaproduk[index]
        print(f"berhasil menambahkan {namaproduk[index]} ke keranjang belanjaan.")
    elif pilihan == 5:
        break
    elif pilihan == 6:
        if belanjaan:
            print("Barang dalam keranjang:")
            for i, idx in enumerate(belanjaan, start=1):
                print(f"{i}. {namaproduk[idx]} - Rp. {hargaproduk[idx]:,}")
            hapus = int(input("Masukkan nomor barang yang ingin di hapus: "))
            if 1 <= hapus <= len(belanjaan):
                item_dihapus = belanjaan.pop(hapus - 1)
                totalbelanja -= hargaproduk[item_dihapus]
                print(f"{namaproduk[item_dihapus]} telah dihapus dari keranjang.")
                print("Barang dalam keranjang:")
                for i, idx in enumerate(belanjaan, start=1):
                    print(f"{i}. {namaproduk[idx]} - Rp. {hargaproduk[idx]:,}")
            else:
                print("Nomor yang dimasukkan tidak valid.")
        else:
            print("Keranjang belanja kosong.")
    elif pilihan == 7:
        print("\nterimakasih telah berkesempatan untuk memesan produk, jangan lupa datang lagi ya :)")
        exit()
    else:
        print("mohon maaf pilihan tidak tersedia")

if belanjaan:
    print("========================")
    print("detail belanja")
    print("========================")
    print("    STRUK PEMBELIAN")
    print("========================")
    print(f"Tanggal: {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("------------------------")
    nomor = 1
    for idx in belanjaan:
        print(f"{nomor}. {namaproduk[idx]:<15} Rp. {hargaproduk[idx]:,}")
        nomor += 1
    print("------------------------")
    print(f"Total Belanja: Rp. {totalbelanja:,}")
    print("========================")
    print(f"total belanja anda adalah Rp. {totalbelanja:,}\n")
    print("terima kasih sudah berbelanja")
else:
    print("Tidak ada barang yang dibeli mohon beli terlebih dahulu.") 