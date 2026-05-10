# ==================================================
# PRAKTIKUM: PENCARIAN LINEAR & BINER
# Nama  : Hendri Wahyudi
# NIM   : IF2022021
# ==================================================

# --------------------------
# FUNGSI 1: PENCARIAN LINEAR (O(n))
# Cara: Cek satu per satu dari awal sampai ketemu
# --------------------------
def pencarian_linear(data, kunci):
    langkah = 0
    for i in range(len(data)):
        langkah += 1
        if data[i] == kunci:
            return langkah  # Kembalikan jumlah langkah saat ketemu
    return langkah  # Kalau tidak ketemu

# --------------------------
# FUNGSI 2: PENCARIAN BINER (O(log n))
# Syarat: Data HARUS sudah diurutkan
# Cara: Bagi dua data berulang kali sampai ketemu
# --------------------------
def pencarian_biner(data, kunci):
    kiri = 0
    kanan = len(data) - 1
    langkah = 0

    while kiri <= kanan:
        langkah += 1
        tengah = (kiri + kanan) // 2  # Cari titik tengah

        if data[tengah] == kunci:
            return langkah
        elif data[tengah] < kunci:
            kiri = tengah + 1  # Cari di sebelah kanan
        else:
            kanan = tengah - 1 # Cari di sebelah kiri
    return langkah

# ==================================================
# PROGRAM UTAMA & PENGUJIAN
# ==================================================
if __name__ == "__main__":
    # Data uji (sudah diurutkan untuk pencarian biner)
    data = [2, 5, 8, 12, 16, 23, 38, 45, 56, 72, 91]
    kunci = 8 # Angka yang dicari

    print("=== HASIL PENCARIAN ===")
    print(f"Data: {data}")
    print(f"Kunci: {kunci}")
    print("-"*30)

    langkah_linear = pencarian_linear(data, kunci)
    langkah_biner = pencarian_biner(data, kunci)

    print(f"Langkah Linear : {langkah_linear} langkah")
    print(f"Langkah Biner  : {langkah_biner} langkah")
    