stok = {
    "beras": 10,
    "gula": 5,
    "minyak": 8
}
while True:
    print("\n1. lihat stok")
    print("2. tambah stok")
    print("3. kurangi stok")
    print("4. keluar")
    menu = int(input("pilih menu: "))

    if menu == 1:
        print("\nstok hari ini: ") 
        for i, n in stok.items():
            print(f"{i}: {n}")
    elif menu == 2:
        while True:
            tambah_barang = input("masukan nama barang yang ingin anda tambah: ")
            harga_brg = int(input("masukan harga barang: "))
            stok[tambah_barang] = harga_brg

            print("update terbaru: ")
            for i, x in stok.items():
                print(f"{i}: {x}")

            lanjut = input("apakah anda ingin menambah barang belanjaan lagi? (y/n): ")
            if lanjut.lower() == "y":
                continue
            else:
                break
    elif menu == 3:
        for a, b in stok.items():
                print(f"\n{a}: {b}")
        no = input("masukan nama barang yang ingin anda hapus: ")
        if no in stok:
            del stok[no]
            print(f"{no} telah di hapus dari stok")
            for i, x in stok.items():
                print(f"{i}: {x}")
        else:
            print("pilihan tidak ada")
    elif menu == 4:
        print("terimaksih")
        exit()