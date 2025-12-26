mobil = 5000
motor = 2000
while True:
    jenis = input("jenis kendaraan (motor/mobil): ")
    parkir = int(input("lama parikir (jam): "))
    if jenis == "motor":
        bayar = int(motor * parkir)
        break
    elif jenis == "mobil":
        bayar = int(mobil * parkir)
        break
    else:
        print("yang anda masukan tidak falid, masukan kembali")
        continue

print(f"total biaya: Rp.{bayar:,}")