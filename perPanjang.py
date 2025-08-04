# Program menghitung luas persegi panjang

def hitung_luas_persegi_panjang(panjang, lebar):
    return panjang * lebar

if __name__ == "__main__":
    try:
        panjang = float(input("Masukkan panjang: "))
        lebar = float(input("Masukkan lebar: "))
        luas = hitung_luas_persegi_panjang(panjang, lebar)
        print(f"Luas persegi panjang adalah: {luas}")
    except ValueError:
        print("Input tidak valid, mohon masukkan angka.")