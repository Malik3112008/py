# Program menghitung jumlah kata
kalimat = int(input("Masukkan kalimat: ")) # Prompt untuk input pengguna
kata = kalimat.split()  # Memisahkan kalimat menjadi daftar kata
jumlahKata = 0
for tiapKata in kata:
    jumlahKata += 1  # Menambah jumlah kata
    print(tiapKata, "adalah kata ke-", jumlahKata)  # Menampilkan setiap kata dengan nomor urut
print("jumlahKata=", jumlahKata)  # Menampilkan total jumlah kata