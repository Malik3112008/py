film = {
    "avatar 2": {"stok": 30, "harga": 25000},
    "spiderman: no way home": {"stok": 35, "harga": 25000},
    "interstellar": {"stok": 25, "harga": 20000},
    "car 2": {"stok": 25, "harga": 30000}
}

print("Selamat datang di XXI")

while True:
    print("\nFilm yang tersedia hari ini:")
    
    # Menampilkan daftar film
    film_list = list(film.keys())
    for i, nama_film in enumerate(film, start=1):
        stok = film[nama_film]["stok"]
        harga = film[nama_film]["harga"]
        print(f"{i}. {nama_film}: {stok} tiket tersedia | Harga: Rp{harga:,}")

    # Memilih film berdasarkan nomor
    pilih = input("Pilih film (1-3): ")
    if not pilih.isdigit() or int(pilih) < 1 or int(pilih) > len(film_list):
        print(f"Film dengan nomor {pilih} tidak ada di dalam daftar.")  
        continue

    nama_film = film_list[int(pilih) - 1]  # Mengambil nama film berdasarkan nomor yang dipilih
    stok_tersedia = film[nama_film]["stok"]
    harga_tiket = film[nama_film]["harga"]

    # Memasukkan jumlah tiket yang ingin dibeli
    while True:
        try:
            pesan = int(input(f"Masukkan jumlah tiket untuk {nama_film} (stok tersedia: {stok_tersedia}): "))
            if pesan > stok_tersedia:
                print("Stok tiket tidak mencukupi!")
            elif pesan <= 0:
                print("Jumlah tiket harus lebih dari 0!")
            else:
                break
        except ValueError:
            print("Masukkan angka yang valid!")

    # Menghitung total harga
    total_harga = pesan * harga_tiket
    print(f"\nAnda memesan {pesan} tiket untuk film {nama_film}.")
    print(f"Total harga: Rp{total_harga:,}")

    # Mengurangi stok tiket
    film[nama_film]["stok"] -= pesan

    # Konfirmasi untuk keluar atau lanjut
    lanjut = input("\nApakah ingin membeli tiket lain? (y/n): ").strip().lower()
    if lanjut != "y":
        print("Terima kasih sudah membeli tiket di XXI!")
        break
