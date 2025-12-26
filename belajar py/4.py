# menampilkan angka ganjil genap
print("menampilkan angka ganjil genap")
ang = int(input("masukan angka anda: "))
if ang % 2 == 0:
    print(f"{ang} adalah genap")
else:
    print(f"{ang} adalah ganjil")

# menentukan angka positif atau negatif
print("\nmenentukan angka positif atau negatif")
cc = int(input("masukan angka: "))

if cc >= 0:
    print(f"angka {cc} adalah angka positif")
elif cc <= 0:
    print(f"angka {cc} adalah angka negatif")
else :
    print("tidak ada positif atau negatif")