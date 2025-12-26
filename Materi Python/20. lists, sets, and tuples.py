# collection = single "variable" used to store multiple values
# List       = [] ordered and changeable. duplicates OK
# Set        = {} unordered and immutable, but add/remove OK. NO duplicates
# Tuple      = () ordered and unchangeable. Duplicates OK. FASTER
# dictionary = {} 

# creat list
data = [17, "Perempuan", "Malang"]
print(data)

# read list
# A
namabuah = ["jeruk", "melon", "semangka", "mangga"]
print (namabuah)
# B
namabuah = ["jeruk", "melon", "semangka", "mangga"]
print (namabuah[1])
# C
namabuah = ["jeruk", "melon", "semangka", "mangga"]
print (namabuah[0:2])

# insert list 
# A
namabuah = ["jeruk", "melon", "semangka", "mangga"]
print (namabuah)
namabuah.append ("mangga")
namabuah.insert (2, "leci")
# C
namabuah = ["jeruk", "melon", "semangka", "mangga"]
namasayur = ["wortel", "tomat"]
print (f"ini buah {namabuah}")
print (f"ini sayur {namasayur}")
namabuah.extend (namasayur)
print (f"ini buah setelah di ubah {namabuah}")
print (f"ini sayur setelah di ubah {namasayur}")
print(namabuah.count("jeruk"))
# update list
# A
namabuah = ["jeruk", "melon", "semangka", "mangga"]
print (f"daftar buah lama {namabuah}")
namabuah [3] = "kelengkeng"
print (f"ini buah yang baru {namabuah}")
# B
namabuah = ["jeruk", "melon", "semangka", "mangga"]
print (f"daftar buah lama {namabuah}")
namabuah [1:3] = ["kelengkeng", "leci"]
print (f"ini buah yang baru {namabuah}")

# delete list
# A
namabuah = ["jeruk", "melon", "semangka", "mangga"]
namabuah.remove ("mangga")
print (namabuah)
# B
namabuah = ["jeruk", "melon", "semangka", "mangga"]
namabuah.pop (1)
print (namabuah)
# C
namabuah = ["jeruk", "melon", "semangka", "mangga"]
namabuah.pop ()
print (namabuah)
# D
namabuah = ["jeruk", "melon", "semangka", "mangga"]
del namabuah [0]
print (namabuah)
# E
namabuah = ["jeruk", "melon", "semangka", "mangga"]
del namabuah 

# F
namabuah = ["jeruk", "melon", "semangka", "mangga"]
namabuah.clear ()
print (namabuah)


