kelipatan = int(input("Masukkan bilangan kelipatan: "))
simbol = input("Masukkan simbol pengganti: ")[0]

print("Di bawah ini merupakan hasilnya :")
for i in range(1, 51):
    print(simbol if i % kelipatan == 0 else i, end=" ")
