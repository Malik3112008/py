print("==== KALKULATOR SEDERHANA ====")
print("pilih operasi")
print("1. Penjumlahan (+)")
print("2. Pengurangan (-)")
print("3. Perkalian (x)")
print("4. Pembagian (/)")
print("5. Modulus (%)")

pilihan = input("Masukkan pilihan (1/2/3/4/5) : ")
angka1 = float(input("masukkan angka pertama : "))
angka2 = float(input("masukkan angka pertama : "))

if pilihan == "1" :
    hasil = angka1 + angka2
    print(f"Hasil : {angka1} + {angka2} = {hasil}")
elif pilihan == "2" :
    hasil = angka1 - angka2
    print(f"Hasil : {angka1} + {angka2} = {hasil}")
elif pilihan == "3":
    hasil = angka1 * angka2
    print(f"Hasil : {angka1} + {angka2} = {hasil}")
elif pilihan == "4" :
    if angka2 != 0:
        hasil = angka1 / angka2
        print(f"Hasil : {angka1} / {angka2} = {hasil}")
    else:
        print("Error: Tidak bisa membagi dengan nol!")
        hasil = None
elif pilihan == "5" :
    hasil = angka1 % angka2
    print(f"Hasil : {angka1} + {angka2} = {hasil}")
else:
    print("pilihan tidak valid!")
    hasil = None

if hasil is not None :
    if (hasil > 0) and (pilihan in ["1","2","3","4","5"]):
        print("Hasil operasi adalah BILANGAN POSITIF")
    elif (hasil < 0) and (pilihan in ["1","2","3","4","5"]):
        print("Hasil operasi adalah BILANGAN NEGATIF")
