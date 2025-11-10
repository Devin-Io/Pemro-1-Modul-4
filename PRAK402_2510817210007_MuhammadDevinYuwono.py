batas = int(input("Masukkan batas maksimal bilangan: "))

print("Di bawah ini merupakan hasilnya :")
for i in range(1, batas + 1, 2):
    print(i, end=" ")
print()


start = batas if batas % 2 == 0 else batas - 1
for i in range(start, 1, -2):
    print(i, end=" ")
