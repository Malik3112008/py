import datetime

# Daftar produk dan harga
produk = {
    '001': {'nama': 'Beras 5kg', 'harga': 65000},
    '002': {'nama': 'Minyak Goreng 2L', 'harga': 30000},
    '003': {'nama': 'Gula Pasir 1kg', 'harga': 15000},
    '004': {'nama': 'Kopi Sachet', 'harga': 5000},
    '005': {'nama': 'Susu UHT 1L', 'harga': 18000}
}

belanjaan = []
while True:
    print("\nDaftar Produk")
    print("Kode\tNama Produk\t\tHarga")
    for kode, info in produk.items():
        print(f"{kode}\t{info['nama']}\tRp{info['harga']}")

    kode = input("Masukkan kode produk (atau 'selesai' untuk selesai): ")
    if kode.lower() == 'selesai':
        break
    if kode in produk:
        jumlah = int(input("Masukkan jumlah: "))
        belanjaan.append({'kode': kode, 'jumlah': jumlah})
    else:
        print("Kode produk tidak ditemukan!")

if belanjaan:
    print("\n========================")
    print("    STRUK PEMBELIAN")
    print("========================")
    print(f"Tanggal: {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("------------------------")
    total = 0
    for item in belanjaan:
        nama = produk[item['kode']]['nama']
        harga = produk[item['kode']]['harga']
        jumlah = item['jumlah']
        subtotal = harga * jumlah
        total += subtotal
        print(f"{nama:<18} {jumlah}x	Rp. {subtotal}")
    print("------------------------")
    print(f"{'Total Belanja:':<22} Rp. {total}")
    print("========================")
else:
    print("Tidak ada barang yang dibeli.")
