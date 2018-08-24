# Program Kasir Sederhana (Multibarang)
print("=== PROGRAM KASIR MULTIBARANG ===")

# Input: Jumlah jenis barang
jumlah_barang = int(input("Masukkan jumlah jenis barang yang dibeli: "))

# List untuk menyimpan data barang
daftar_barang = []

# Input data barang per item
for i in range(jumlah_barang):
    print(f"\nBarang ke-{i+1}")
    nama = input("Nama barang     : ")
    harga = float(input("Harga satuan    : Rp "))
    jumlah = int(input("Jumlah beli     : "))
    total = harga * jumlah

    # Simpan sebagai dictionary
    barang = {
        "nama": nama,
        "harga": harga,
        "jumlah": jumlah,
        "total": total
    }

    daftar_barang.append(barang)

# Output: Struk pembelian
print("\n========== STRUK PEMBELIAN ==========")
grand_total = 0
for i, barang in enumerate(daftar_barang):
    print(f"\nBarang ke-{i+1}")
    print(f"Nama Barang     : {barang['nama']}")
    print(f"Harga Satuan    : Rp {barang['harga']:,.2f}")
    print(f"Jumlah Beli     : {barang['jumlah']}")
    print(f"Total Harga     : Rp {barang['total']:,.2f}")
    grand_total += barang["total"]

print("\n======================================")
print(f"GRAND TOTAL      : Rp {grand_total:,.2f}")
print("======================================")
print("Terima kasih telah berbelanja!\n")
