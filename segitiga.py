def hitung_luas_segitiga():
    print("Program Menghitung Luas Segitiga")
    try:
        alas = float(input("Masukkan panjang alas segitiga: "))
        tinggi = float(input("Masukkan tinggi segitiga: "))
        luas = 0.5 * alas * tinggi
        print(f"Luas segitiga dengan alas {alas} dan tinggi {tinggi} adalah {luas}")
    except ValueError:
        print("Input tidak valid. Masukkan angka.")

if __name__ == "__main__":
    hitung_luas_segitiga()
