# Program Kasir Sederhana
print("=== PROGRAM KASIR SEDERHANA ===")

# Input
nama_barang = input("Masukkan nama barang     : ")
harga_satuan = float(input("Masukkan harga satuan    : Rp "))
jumlah_beli = int(input("Masukkan jumlah barang   : "))

# Proses
total_harga = harga_satuan * jumlah_beli

# Output
print("\n======= STRUK PEMBELIAN =======")
print(f"Nama Barang     : {nama_barang}")
print(f"Harga Satuan    : Rp {harga_satuan:,.2f}")
print(f"Jumlah Beli     : {jumlah_beli}")
print(f"Total Harga     : Rp {total_harga:,.2f}")
print("================================")
print("Terima kasih telah berbelanja!")
