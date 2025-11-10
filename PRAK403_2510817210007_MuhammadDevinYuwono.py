a = int(input("Masukkan angka pertama : "))
b = int(input("Masukkan angka kedua : "))

print("Dibawah ini adalah hasilnya :")

if a < b:
    for i in range(a, b + 1):
        print(i, a + b - i, end="")
        if i < b:
            print(" - ", end="")
else:
    for i in range(a, b - 1, -1):
        print(i, a + b - i, end="")
        if i > b:
            print(" - ", end="")
