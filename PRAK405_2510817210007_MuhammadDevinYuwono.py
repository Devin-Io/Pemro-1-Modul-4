# Program menghitung jumlah kelipatan tiap baris

# Input dari pengguna
n = int(input("Masukkan banyaknya baris : "))
kelipatan = int(input("Masukkan nilai kelipatan : "))

print("_________________________________________\n")
print("Dibawah ini adalah hasilnya :")

total = 0

for i in range(1, n + 1):
    jumlah_baris = 0
    bagian = []
    for j in range(i, 0, -1):
        hasil = j * kelipatan
        jumlah_baris += hasil
        bagian.append(f"({j} * {kelipatan})")
    print(" + ".join(bagian), f"= {jumlah_baris}")
    total += jumlah_baris

print(f"Totalnya adalah {total}")
