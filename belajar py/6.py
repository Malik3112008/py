

hargaproduk = [
    1. (),
    2. (),
    3. (),
    4. (),
    5. (),
    6. (),
    7. (),
    8. (),
    9. (),
    10. ()
]
namaproduk = [
    1. (""),
    2. (""),
    3. (""),
    4. (""),
    5. (""),
    6. (""),
    7. (""),
    8. (""),
    9. (""),
    10. (""),
]
belanjaan = []
totalbelanja = 0
counter = 0
index =  0

print("selamat datang di inomaret")
print("daftar produk hari ini :")
for np in namaproduk:
    counter += 1
    print(f"{counter}. {np} - Rp. {hargaproduk[counter-1]:,}")
    index += 1