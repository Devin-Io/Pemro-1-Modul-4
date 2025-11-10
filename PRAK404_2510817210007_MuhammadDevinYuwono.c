#include <stdio.h>

int main() {
    int operasi;
    float nilai1, nilai2;
    char nama_saya[] = "Muhammad Devin Yuwono";

    printf("Welcome to program Kalkulator Sederhana\n");
    printf("========================================\n");

    while (1) {
        printf("Pilih program :\n");
        printf("1. Penjumlahan\n");
        printf("2. Pengurangan\n");
        printf("3. Perkalian\n");
        printf("4. Pembagian\n");
        printf("5. Exit\n");
        printf("Masukkan pilihanmu : ");
        scanf("%d", &operasi);
        printf("===================================\n\n");

        if (operasi == 1) {
            printf("Masukkan nilai pertama : ");
            scanf("%f", &nilai1);
            printf("Masukkan nilai kedua : ");
            scanf("%f", &nilai2);
            printf("Hasil Penjumlahan antara %.2f dengan %.2f adalah %.2f\n\n", nilai1, nilai2, nilai1 + nilai2);

        } else if (operasi == 2) {
            printf("Masukkan nilai pertama : ");
            scanf("%f", &nilai1);
            printf("Masukkan nilai kedua : ");
            scanf("%f", &nilai2);
            printf("Hasil Pengurangan antara %.2f dengan %.2f adalah %.2f\n\n", nilai1, nilai2, nilai1 - nilai2);

        } else if (operasi == 3) {
            printf("Masukkan nilai pertama : ");
            scanf("%f", &nilai1);
            printf("Masukkan nilai kedua : ");
            scanf("%f", &nilai2);
            printf("Hasil Perkalian antara %.2f dengan %.2f adalah %.2f\n\n", nilai1, nilai2, nilai1 * nilai2);

        } else if (operasi == 4) {
            printf("Masukkan nilai pertama : ");
            scanf("%f", &nilai1);
            printf("Masukkan nilai kedua : ");
            scanf("%f", &nilai2);
            if (nilai2 == 0) {
                printf("\nPembagian dengan nol tidak diperbolehkan. Silakan masukkan nilai selain nol.\n\n");
            } else {
                printf("Hasil Pembagian antara %.2f dengan %.2f adalah %.2f\n\n", nilai1, nilai2, nilai1 / nilai2);
            }

        } else if (operasi == 5) {
            printf("Terimakasih, telah menggunakan kalkulator %s \n", nama_saya);
            break;

        } else {
            printf("Input anda salah, silahkan coba lagi\n\n");
        }
    }

    return 0;
}
