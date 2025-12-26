antrian = [] 

while True:
    print("\nMenu:")
    print("1. Tambah pelanggan")
    print("2. Layani pelanggan")
    print("3. Lihat antrian")
    print("4. Keluar")

    try:
        p = int(input("Pilih menu: "))

        if p == 1: 
            pelanggan = input("Masukkan nama Anda: ")
            antrian.append(pelanggan)
            print(f"Pelanggan {pelanggan} mendapat nomor antrian {len(antrian)}.")

        elif p == 2: 
            if antrian:
                pelanggan_dilayani = antrian.pop(0)
                print(f"Pelanggan {pelanggan_dilayani} telah dilayani.")
            else:
                print("Tidak ada pelanggan dalam antrian.")

        elif p == 3: 
            if antrian:
                print("\nDaftar antrian saat ini:")
                for i, nama in enumerate(antrian, start=1):
                    print(f"{i}. {nama}")
            else:
                print("Antrian kosong.")

        elif p == 4:
            print("Terima kasih! Program selesai.")
            break

        else:
            print("Pilihan tidak valid, silakan pilih 1-4.")

    except ValueError:
        print("Masukkan angka yang valid!")
