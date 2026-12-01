
from itertools import product

# ==========================================
# PROGRAM 0/1 KNAPSACK
# Mencari kombinasi barang dengan nilai tertinggi
# tanpa melebihi kapasitas tas.
# ==========================================


# 1. DATA BARANG
items = [
    {"name": "Apel", "weight": 2, "value": 3},
    {"name": "Buku", "weight": 3, "value": 5},
    {"name": "Bola", "weight": 4, "value": 6}
]

# 2. KAPASITAS MAKSIMAL TAS
capacity = 5

# 3. MENYIAPKAN HASIL TERBAIK
best_value = 0
best_weight = 0
best_combination = []


print("=" * 65)
print("             PROGRAM 0/1 KNAPSACK")
print("=" * 65)

print(f"Kapasitas tas: {capacity} kg\n")

print("Daftar barang:")
for item in items:
    print(
        f"- {item['name']}: "
        f"Berat {item['weight']} kg, "
        f"Nilai {item['value']} poin"
    )

print("\n" + "=" * 65)
print("PEMERIKSAAN SELURUH KOMBINASI")
print("=" * 65)

print(
    f"{'Kode':<8} "
    f"{'Barang Dipilih':<20} "
    f"{'Berat':<10} "
    f"{'Nilai':<10} "
    f"{'Status'}"
)

print("-" * 65)

# 4. MEMBUAT SELURUH KOMBINASI 0 DAN 1
for choices in product([0, 1], repeat=len(items)):

    total_weight = 0
    total_value = 0
    selected_items = []

    # 5. MENGHITUNG BERAT DAN NILAI
    for i, choice in enumerate(choices):

        if choice == 1:
            total_weight += items[i]["weight"]
            total_value += items[i]["value"]
            selected_items.append(items[i]["name"])

    # Mengubah pilihan menjadi teks
    combination = "".join(map(str, choices))

    selected_text = (
        ", ".join(selected_items)
        if selected_items
        else "-"
    )

    # 6. MEMERIKSA KAPASITAS TAS
    if total_weight <= capacity:

        status = "MEMENUHI"

        # 7. MEMPERBARUI HASIL TERBAIK
        if total_value > best_value:
            best_value = total_value
            best_weight = total_weight
            best_combination = selected_items.copy()

    else:
        status = "MELEBIHI"

    # Menampilkan hasil setiap kombinasi
    print(
        f"{combination:<8} "
        f"{selected_text:<20} "
        f"{total_weight:<10} "
        f"{total_value:<10} "
        f"{status}"
    )


# 8. MENAMPILKAN HASIL AKHIR
print("\n" + "=" * 65)
print("HASIL TERBAIK")
print("=" * 65)

print(
    "Barang terpilih:",
    ", ".join(best_combination) if best_combination else "-"
)

print(f"Total berat   : {best_weight} kg")
print(f"Total nilai   : {best_value} poin")

print("=" * 65)
