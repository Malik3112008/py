# menampilkan angka 1 sampai 5
print("menampilkan angka sesuai yang di inginkan")
for i in range(1,6):
    print(i)

# mencetak hanya angka genap saja
print("mencetak angka genap saja")
op = int(input("A. masukan angka awal (lebih kecil): "))
mn = int(input("B. masukan angka akhir (lebih besar): "))
if op > mn:
    print("ERROR!: a harus lebih kecil dari b!")
else:
    print(f"Angka genap dari {op} hingga {mn} adalah:")

for i in range(op, mn + 1):
    if i % 2 == 0:
        print(i)
