# eksplorasi
import datetime

hargaproduk = [32000, 13000, 15000, 11000]
namaproduk = ["sunco", "so klin", "sun light", "mie telor"]

keranjang = {}

totalbelanja = 0

print("Selamat datang di toko makmur jaya")
print("Daftar produk hari ini:")
for i, nama in enumerate(namaproduk, start=1):
    print(f"{i}. {nama} - Rp. {hargaproduk[i-1]:,}")

print("5. Kirim")
print("6. Hapus salah satu barang")
print("7. Batalkan pembelian")

while True:
    pilihan = int(input("Mau belanja apa hari ini (1/2/3/4/5/6/7) ? "))
    
    if pilihan in [1, 2, 3, 4]:  
        index = pilihan - 1

        if index in keranjang:
            keranjang[index] += 1
        else:
            keranjang[index] = 1

        totalbelanja += hargaproduk[index]
        print(f"Berhasil menambahkan {namaproduk[index]} ke keranjang belanjaan.")

    elif pilihan == 5:
        break

    elif pilihan == 6:
        if keranjang:
            print("\nBarang dalam keranjang:")
            for i, (idx, jumlah) in enumerate(keranjang.items(), start=1):
                print(f"{i}. {namaproduk[idx]} (x{jumlah}) - Rp. {hargaproduk[idx] * jumlah:,}")

            hapus = int(input("Masukkan nomor barang yang ingin dihapus: "))
            if 1 <= hapus <= len(keranjang):
                index_dihapus = list(keranjang.keys())[hapus - 1]
                jumlah_dihapus = keranjang.pop(index_dihapus)

                totalbelanja -= hargaproduk[index_dihapus] * jumlah_dihapus
                print(f"{namaproduk[index_dihapus]} telah dihapus dari keranjang.")
            else:
                print("Nomor yang dimasukkan tidak valid.")
        else:
            print("Keranjang belanja kosong.")

    elif pilihan == 7:
        print("\nTerima kasih telah berkunjung, jangan lupa datang lagi ya! 😊")
        exit()

    else:
        print("Mohon maaf, pilihan tidak tersedia.")

print("\n========================")
print("      STRUK PEMBELIAN")
print("========================")
print(f"Tanggal: {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
print("------------------------")

if keranjang:
    for idx, jumlah in keranjang.items():
        total_harga_item = hargaproduk[idx] * jumlah
        print(f"{namaproduk[idx]:<15} x{jumlah} Rp. {total_harga_item:,}")

    print("------------------------")
    print(f"Total Belanja: Rp. {totalbelanja:,}")
    print("========================")
else:
    print("Tidak ada barang yang dibeli, mohon beli terlebih dahulu.")

print("\nTerima kasih sudah berbelanja! 😊")
