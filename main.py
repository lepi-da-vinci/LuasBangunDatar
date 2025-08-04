import math

def hitung_luas_persegi_panjang(panjang, lebar):
    return panjang * lebar

def hitung_luas_lingkaran(jari_jari):
    return math.pi * jari_jari ** 2

def hitung_luas_segitiga(alas, tinggi):
    return 0.5 * alas * tinggi

def hitung_luas_persegi(sisi):
    return sisi * sisi

def main():
    print("=== Program Menghitung Luas Bangun Datar ===")
    print("1. Persegi Panjang")
    print("2. Lingkaran")
    print("3. Segitiga")
    print("4. Persegi")
    print("5. Keluar")
    pilihan = input("Pilih bangun datar (1/2/3/4/5): ")

    if pilihan == "1":
        try:
            panjang = float(input("Masukkan panjang: "))
            lebar = float(input("Masukkan lebar: "))
            luas = hitung_luas_persegi_panjang(panjang, lebar)
            print(f"Luas persegi panjang adalah: {luas}")
        except ValueError:
            print("Input harus berupa angka.")
    elif pilihan == "2":
        try:
            jari_jari = float(input("Masukkan jari-jari lingkaran: "))
            luas = hitung_luas_lingkaran(jari_jari)
            print(f"Luas lingkaran adalah: {luas}")
        except ValueError:
            print("Input harus berupa angka.")
    elif pilihan == "3":
        print("Program Menghitung Luas Segitiga")
        try:
            alas = float(input("Masukkan panjang alas segitiga: "))
            tinggi = float(input("Masukkan tinggi segitiga: "))
            print(f"Luas segitiga dengan alas {alas} dan tinggi {tinggi} adalah {luas}")
        except ValueError:
            print("Input tidak valid. Masukkan angka.")
    elif pilihan == "4":
        print("Program Menghitung Luas Persegi")
        try:
            sisi = float(input("Masukkan panjang sisi persegi: "))
            print(f"Luas persegi dengan sisi {sisi} adalah {luas}")
        except ValueError:
            print("Input tidak valid. Masukkan angka.")
    elif pilihan == "5":
        print("Terima kasih telah menggunakan program ini. Sampai jumpa!")
    else:
        print("Pilihan tidak valid.")

if __name__ == "__main__":
    main()
    