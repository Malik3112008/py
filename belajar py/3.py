# penjumlahan angka
print("penjumlahan angka")
angka = int(input("masukkan angka pertama: "))
pp = int(input("masukan angka kedua: "))
oo = angka + pp 
print("hasilnya adalah: ", oo)

# menghitung jari jari lingkaran
print("\nmenghitung jari jari lingkaran")
pi = 3.14159
r = float(input("Masukkan jari-jari lingkaran: "))
luas = pi * (r ** 2)  # Sama saja dengan pi x r^2
print(f"Luas lingkaran dengan jari-jari {r} adalah {luas:.2f}")

# kalkulator sederhana
print("\nkalkulator sederhana")
ab = int(input("masukkan angka pertama: "))
cd = int(input("masukan angka kedua: "))
de = input("pilih opresai (+, -, *, /): ")

if de == "+":
    print(f"{ab} + {cd} Hasilnya: {ab + cd}")
elif de == "-":
    print(f"{ab} - {cd} Hasilnya: {ab - cd}")
elif de == "*":
    print(f"{ab} * {cd} Hasilnya: {ab * cd}")
elif de == "/":
    print(f"{ab} / {cd} Hasilnya: {ab / cd}")
else:
    print("operasi tidak di temukan mohon ulang kembali")

