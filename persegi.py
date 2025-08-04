def hitung_luas_persegi():
    print("Program Menghitung Luas Persegi")
    try:
        sisi = float(input("Masukkan panjang sisi persegi: "))
        luas = sisi * sisi
        print(f"Luas persegi dengan sisi {sisi} adalah {luas}")
    except ValueError:
        print("Input tidak valid. Masukkan angka.")

if __name__ == "__main__":
    hitung_luas_persegi()