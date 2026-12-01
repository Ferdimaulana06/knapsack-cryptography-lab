
from itertools import product

# ==========================================
# PROGRAM SUBSET SUM
# Mencari kombinasi angka yang jumlahnya
# sama persis dengan target.
# ==========================================


# 1. DATA ANGKA
numbers = [2, 3, 5, 7]

# 2. TARGET PENJUMLAHAN
target = 10

# 3. MENYIMPAN HASIL YANG DITEMUKAN
solutions = []


print("=" * 65)
print("               PROGRAM SUBSET SUM")
print("=" * 65)

print(f"Daftar angka : {numbers}")
print(f"Target       : {target}")

print("\n" + "=" * 65)
print("PEMERIKSAAN SELURUH KOMBINASI")
print("=" * 65)

print(
    f"{'Kode':<10}"
    f"{'Angka Terpilih':<22}"
    f"{'Jumlah':<12}"
    f"{'Status'}"
)

print("-" * 65)


# 4. MEMBUAT SELURUH KOMBINASI 0 DAN 1
for choices in product([0, 1], repeat=len(numbers)):

    selected_numbers = []

    # 5. MENGAMBIL ANGKA YANG DIPILIH
    for i, choice in enumerate(choices):

        if choice == 1:
            selected_numbers.append(numbers[i])

    # 6. MENGHITUNG TOTAL PENJUMLAHAN
    total = sum(selected_numbers)

    # Mengubah pilihan menjadi kode biner
    combination = "".join(map(str, choices))

    # 7. MEMERIKSA APAKAH HASILNYA SAMA DENGAN TARGET
    if total == target:

        status = "DITEMUKAN"
        solutions.append(selected_numbers.copy())

    else:

        status = "-"

    # Menampilkan setiap kemungkinan
    print(
        f"{combination:<10}"
        f"{str(selected_numbers):<22}"
        f"{total:<12}"
        f"{status}"
    )


# 8. MENAMPILKAN HASIL AKHIR
print("\n" + "=" * 65)
print("HASIL PENCARIAN")
print("=" * 65)

if solutions:

    print(f"Jumlah solusi ditemukan: {len(solutions)}")

    for i, solution in enumerate(solutions, start=1):

        print(
            f"Solusi {i}: "
            f"{' + '.join(map(str, solution))} = {sum(solution)}"
        )

else:

    print("Tidak ditemukan kombinasi yang sesuai.")

print("=" * 65)
