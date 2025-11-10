print('Welcome to program Kalkulator Sederhana')
print('========================================')
while True:
    print("Pilih program :")
    print("1. Penjumlahan\n2. Pengurangan\n3. Perkalian\n4. Pembagian\n5. Exit")
    operasi = int(input("Masukkan pilihanmu : "))
    print('===================================\n')
    nama_saya = ("Muhammad Devin Yuwono")

    if operasi == 1:
        nilai1 = float(input("Masukkan nilai pertama : "))
        nilai2 = float(input("Masukkan nilai kedua : "))
        print(f'Hasil Penjumlahan antara {nilai1:.2f} dengan {nilai2:.2f} adalah {nilai1+nilai2:.2f}')
        
    elif operasi == 2:
        nilai1 = float(input("Masukkan nilai pertama : "))
        nilai2 = float(input("Masukkan nilai kedua : "))
        print(f'Hasil Pengurangan antara {nilai1:.2f} dengan {nilai2:.2f} adalah {nilai1-nilai2:.2f}')
        
    elif operasi == 3:
        nilai1 = float(input("Masukkan nilai pertama : "))
        nilai2 = float(input("Masukkan nilai kedua : "))
        print(f'Hasil Perkalian antara {nilai1:.2f} dengan {nilai2:.2f} adalah {nilai1*nilai2:.2f}')
       
    elif operasi == 4:
        nilai1 = float(input("Masukkan nilai pertama : "))
        nilai2 = float(input("Masukkan nilai kedua : "))
        if nilai2 == 0:
            print("\n Pembagian dengan nol tidak diperbolehkan. Silakan masukkan nilai selain nol.\n")
        else:
            print(f'Hasil Pembagian antara {nilai1:.2f} dengan {nilai2:.2f} adalah {nilai1/nilai2:.2f}')
          
    elif operasi == 5:
        print(f"Terimakasih, telah menggunakan kalkulator {nama_saya} 😊🙏")
        break
    else:
        print(' Input anda salah, silahkan coba lagi\n')
