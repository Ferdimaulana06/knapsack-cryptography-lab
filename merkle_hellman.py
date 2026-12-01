
# ============================================================
# MERKLE-HELLMAN KNAPSACK CRYPTOSYSTEM
# Program edukasi untuk demonstrasi enkripsi dan dekripsi.
# ============================================================

from math import gcd


# ------------------------------------------------------------
# 1. MEMBUAT KUNCI PRIVAT
# ------------------------------------------------------------

private_key = [2, 3, 7, 14, 30]

q = 61
r = 17


# ------------------------------------------------------------
# 2. MEMERIKSA APAKAH DERET SUPERINCREASING
# ------------------------------------------------------------

def is_superincreasing(sequence):
    total = 0

    for number in sequence:
        if number <= total:
            return False

        total += number

    return True


# ------------------------------------------------------------
# 3. MEMBUAT KUNCI PUBLIK
# ------------------------------------------------------------

def generate_public_key(private_key, q, r):

    if not is_superincreasing(private_key):
        raise ValueError("Deret privat bukan Superincreasing!")

    if q <= sum(private_key):
        raise ValueError("Modulus harus lebih besar dari jumlah deret privat!")

    if gcd(r, q) != 1:
        raise ValueError("Pengali dan modulus harus memiliki FPB 1!")

    if not 0 < r < q:
        raise ValueError("Pengali harus berada di antara 0 dan q.")

    public_key = [
        (r * number) % q
        for number in private_key
    ]

    return public_key


# ------------------------------------------------------------
# 4. MENCARI INVERS MODULAR
# ------------------------------------------------------------

def modular_inverse(number, modulus):

    for candidate in range(1, modulus):

        if (number * candidate) % modulus == 1:
            return candidate

    raise ValueError("Invers modular tidak ditemukan!")


# ------------------------------------------------------------
# 5. PROSES ENKRIPSI
# ------------------------------------------------------------

def encrypt(message, public_key):

    if len(message) != len(public_key):
        raise ValueError(
            f"Pesan harus terdiri dari {len(public_key)} bit!"
        )

    if any(bit not in "01" for bit in message):
        raise ValueError("Pesan hanya boleh berisi angka 0 dan 1!")

    ciphertext = 0

    for i, bit in enumerate(message):

        if bit == "1":
            ciphertext += public_key[i]

    return ciphertext


# ------------------------------------------------------------
# 6. PROSES DEKRIPSI
# ------------------------------------------------------------

def decrypt(ciphertext, private_key, q, r):

    if ciphertext < 0:
        raise ValueError("Ciphertext tidak boleh negatif!")

    # Mencari invers modular dari r
    inverse = modular_inverse(r, q)

    # Mengembalikan ciphertext ke jumlah deret privat
    transformed = (ciphertext * inverse) % q

    remaining = transformed

    decrypted_bits = [0] * len(private_key)

    # Greedy: memeriksa angka dari terbesar ke terkecil
    for i in range(len(private_key) - 1, -1, -1):

        if private_key[i] <= remaining:

            decrypted_bits[i] = 1
            remaining -= private_key[i]

    # Memastikan ciphertext dapat direpresentasikan
    if remaining != 0:
        raise ValueError("Ciphertext tidak valid untuk kunci ini!")

    message = "".join(map(str, decrypted_bits))

    return message, inverse, transformed


# ------------------------------------------------------------
# 7. PROGRAM UTAMA
# ------------------------------------------------------------

def main():

    print("=" * 60)
    print("       MERKLE-HELLMAN KNAPSACK CRYPTOSYSTEM")
    print("=" * 60)

    # Membuat kunci publik
    public_key = generate_public_key(private_key, q, r)

    print("\n[1] PEMBENTUKAN KUNCI")
    print("-" * 60)

    print("Private Key :", private_key)
    print("Modulus (q) :", q)
    print("Pengali (r) :", r)
    print("Public Key  :", public_key)

    print("\n[2] INPUT PESAN")
    print("-" * 60)

    message = input("Masukkan pesan biner 5-bit (contoh 10110): ").strip()

    try:

        # ENKRIPSI
        print("\n[3] PROSES ENKRIPSI")
        print("-" * 60)

        ciphertext = encrypt(message, public_key)

        print("Pesan asli  :", message)
        print("Public Key  :", public_key)

        for i, bit in enumerate(message):

            if bit == "1":
                action = f"Ambil {public_key[i]}"
            else:
                action = f"Lewati {public_key[i]}"

            print(f"Posisi {i + 1}: Bit {bit} -> {action}")

        print("\nCiphertext  :", ciphertext)

        # DEKRIPSI
        print("\n[4] PROSES DEKRIPSI")
        print("-" * 60)

        decrypted, inverse, transformed = decrypt(
            ciphertext,
            private_key,
            q,
            r
        )

        print("Ciphertext       :", ciphertext)
        print("Invers modular   :", inverse)
        print("Hasil perkalian  :", ciphertext * inverse)
        print("Hasil modulo     :", transformed)
        print("Pesan hasil      :", decrypted)

        # VERIFIKASI
        print("\n[5] VERIFIKASI")
        print("-" * 60)

        if message == decrypted:
            print("Berhasil! Pesan asli berhasil dikembalikan.")
        else:
            print("Pesan tidak cocok!")

    except ValueError as error:

        print("\nTerjadi kesalahan:", error)

    print("\n" + "=" * 60)
    print("              PROGRAM SELESAI")
    print("=" * 60)


# Menjalankan program
if __name__ == "__main__":
    main()
