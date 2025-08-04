import math

def hitung_luas_lingkaran(jari_jari):
    return math.pi * jari_jari ** 2

if __name__ == "__main__":
    try:
        jari_jari = float(input("Masukkan jari-jari lingkaran: "))
        luas = hitung_luas_lingkaran(jari_jari)
        print(f"Luas lingkaran adalah: {luas}")
    except ValueError:
        print("Input harus berupa angka.")