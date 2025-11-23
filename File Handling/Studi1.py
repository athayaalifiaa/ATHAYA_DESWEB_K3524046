
barang = [
    {"kode": "BRG001", "nama": "Beras", "harga": 15000, "stok": 50},
    {"kode": "BRG002", "nama": "Gula", "harga": 14000, "stok": 30},
    {"kode": "BRG003", "nama": "Minyak", "harga": 18000, "stok": 20}
]

transaksi_list = []

def tampilkan_barang():
    print("\n=== DAFTAR BARANG ===")
    for b in barang:
        print(f"{b['kode']}, {b['nama']}, {b['harga']}, {b['stok']}")

def transaksi_pembelian():
    print("\n=== TRANSAKSI PEMBELIAN ===")
    tampilkan_barang()
    
    kode = input("\nMasukkan kode barang: ").upper()
    
    item = None
    for b in barang:
        if b['kode'] == kode:
            item = b
            break
    
    if item is None:
        print("Barang tidak ditemukan!")
        return
    
    jumlah = int(input("Masukkan jumlah: "))
    
    if jumlah > item['stok']:
        print(f"Stok tidak cukup! Stok tersedia: {item['stok']}")
        return
    
    total = item['harga'] * jumlah
    
    item['stok'] -= jumlah
    
    import datetime
    tanggal = datetime.date.today()
    transaksi_list.append({
        "tanggal": tanggal,
        "kode": kode,
        "nama": item['nama'],
        "jumlah": jumlah,
        "total": total
    })
    
    print(f"\nTransaksi berhasil!")
    print(f"{tanggal},{kode},{item['nama']},{jumlah},{total}")

def lihat_riwayat():
    print("\n=== RIWAYAT TRANSAKSI ===")
    if len(transaksi_list) == 0:
        print("Belum ada transaksi")
        return
    
    for t in transaksi_list:
        print(f"{t['tanggal']},{t['kode']},{t['nama']},{t['jumlah']},{t['total']}")
    
    print(f"\nTotal Transaksi: {len(transaksi_list)}")

def update_barang():
    print("\n=== UPDATE DATA BARANG ===")
    kode = input("Masukkan kode barang: ").upper()
    
    item = None
    for b in barang:
        if b['kode'] == kode:
            item = b
            break
    
    if item is None:
        print("Barang tidak ditemukan!")
        return
    
    print(f"Data saat ini: {item['nama']}, Harga: {item['harga']}, Stok: {item['stok']}")
    
    harga_baru = input("Harga baru (Enter jika tidak diubah): ")
    if harga_baru:
        item['harga'] = int(harga_baru)
    
    stok_baru = input("Stok baru (Enter jika tidak diubah): ")
    if stok_baru:
        item['stok'] = int(stok_baru)
    
    print("Data barang berhasil diupdate!")

def laporan():
    print("\n=== LAPORAN HARIAN ===")
    
    total_transaksi = len(transaksi_list)
    total_pendapatan = sum(t['total'] for t in transaksi_list)
    
    print(f"Total Transaksi: {total_transaksi}")
    print(f"Total Pendapatan: Rp {total_pendapatan}")
    
    print("\nDetail Transaksi:")
    for i, t in enumerate(transaksi_list, 1):
        print(f"{i}. {t['tanggal']} - {t['nama']} x{t['jumlah']} = Rp {t['total']}")
    
    simpan = input("\nSimpan laporan ke file? (y/n): ")
    if simpan.lower() == 'y':
        with open("laporan_penjualan.txt", "w") as f:
            f.write("=== LAPORAN PENJUALAN ===\n\n")
            f.write(f"Total Transaksi: {total_transaksi}\n")
            f.write(f"Total Pendapatan: Rp {total_pendapatan}\n\n")
            f.write("Detail Transaksi:\n")
            for i, t in enumerate(transaksi_list, 1):
                f.write(f"{i}. {t['tanggal']} - {t['nama']} x{t['jumlah']} = Rp {t['total']}\n")
        print("Laporan berhasil disimpan ke laporan_penjualan.txt")

def main():
    while True:
        print("\n" + "="*40)
        print("APLIKASI KASIR")
        print("="*40)
        print("1. Tampilkan Daftar Barang")
        print("2. Transaksi Pembelian")
        print("3. Lihat Riwayat Transaksi")
        print("4. Update Data Barang (Harga/Stok)")
        print("5. Laporan Harian")
        print("0. Keluar")
        print("="*40)
        
        pilihan = input("Pilih menu: ")
        
        if pilihan == "1":
            tampilkan_barang()
        elif pilihan == "2":
            transaksi_pembelian()
        elif pilihan == "3":
            lihat_riwayat()
        elif pilihan == "4":
            update_barang()
        elif pilihan == "5":
            laporan()
        elif pilihan == "0":
            print("Terima kasih!")
            break
        else:
            print("Pilihan tidak valid!")

if __name__ == "__main__":
    main()