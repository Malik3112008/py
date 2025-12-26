data = []
print("masukkan identitas anda")
def input_identitas():
    i_nama = input("nama:")
    i_umur = input("umur: ")
    i_sekolah = input("asal sekolah: ")
    i_kelas = input("kelas: ")
    i_alamat = input("alamat")
    identitas_baru = {"nama": i_nama, "kelas": i_kelas, "umur": i_umur, "sekolah": i_sekolah, "alamat": i_alamat}
    data.append(identitas_baru)

def tampil():
    if not data:
        print("belum ada identitas")
    for siswa in data:
        print("".format(siswa["nama"], siswa["umur"], siswa["sekolah"], siswa["kelas"]))

while True:
    print("1. tambah")
    print("2. tampilkan")

    menu = input("masukkan pilihan anda: ")

    if menu == "1":
        input_identitas()
    elif menu == "2":
        tampil()
    else:
        print("pilihan tidak ada")