print("Selamat datang di sistem bunga")
print("1. Bunga Tunggal")
print("2. Bunga Majemuk")

while True:
    try:
        menu = int(input("Masukkan jenis bunga yang anda mau (1/2): "))
        if menu not in [1, 2]:
            print("Pilihan tidak ada, silahkan masukkan kembali (1 atau 2)!")
            continue
        break
    except ValueError:
        print("Input harus berupa angka (1 atau 2)!")

if menu == 1:
    print("\n=== Perhitungan Bunga Tunggal ===")
    try:
        no = float(input("Masukkan uang tabungan: Rp. "))
        p = float(input("Masukkan persentase bunga per bulan (%): "))
        thn = input("Bulan / Tahun: ").lower()

        if thn == "bulan":
            a = int(input("Berapa bulan: "))
            print("\nDiketahui:")
            print(f"M = Rp {no:,.2f}".replace(",", "."))
            print(f"P = {p}% per bulan")
            print(f"t = {a} bulan")

            bunga = no * (p / 100) * a
            total = no + bunga

            print(f"\nBunga: Rp {bunga:,.2f}".replace(",", "."))
            print(f"Total (Modal + Bunga): Rp {total:,.2f}".replace(",", "."))

        elif thn == "tahun":
            b = int(input("Masukkan berapa tahun: "))
            print("\nDiketahui:")
            print(f"M = Rp {no:,.2f}".replace(",", "."))
            print(f"P = {p}% per bulan")
            print(f"t = {b} tahun")

            bunga = no * (p / 100) * (b * 12)
            total = no + bunga

            print(f"\nBunga: Rp {bunga:,.2f}".replace(",", "."))
            print(f"Total (Modal + Bunga): Rp {total:,.2f}".replace(",", "."))
        else:
            print("Pilihan invalid. Harus 'bulan' atau 'tahun'.")
    except ValueError:
        print("Input harus berupa angka yang valid!")

elif menu == 2:
    print("\n=== Perhitungan Bunga Majemuk ===")
    try:
        no = float(input("Masukkan uang tabungan: Rp. "))
        p = float(input("Masukkan persentase bunga per bulan (%): "))
        thn = input("Bulan / Tahun: ").lower()

        if thn == "bulan":
            a = int(input("Berapa bulan: "))
            print("\nDiketahui:")
            print(f"M = Rp {no:,.2f}".replace(",", "."))
            print(f"P = {p}% per bulan")
            print(f"t = {a} bulan")

            total = no * (1 + p / 100) ** a
            bunga = total - no

            print(f"\nBunga: Rp {bunga:,.2f}".replace(",", "."))
            print(f"Total (Modal + Bunga): Rp {total:,.2f}".replace(",", "."))

        elif thn == "tahun":
            b = int(input("Masukkan berapa tahun: "))
            print("\nDiketahui:")
            print(f"M = Rp {no:,.2f}".replace(",", "."))
            print(f"P = {p}% per bulan")
            print(f"t = {b} tahun")

            total = no * (1 + p / 100) ** (b * 12)
            bunga = total - no

            print(f"\nBunga: Rp {bunga:,.2f}".replace(",", "."))
            print(f"Total (Modal + Bunga): Rp {total:,.2f}".replace(",", "."))
        else:
            print("Pilihan invalid. Harus 'bulan' atau 'tahun'.")
    except ValueError:
        print("Input harus berupa angka yang valid!")