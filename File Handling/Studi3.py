data_mahasiswa = []

def tampilkan_menu():
    print("\n=== SISTEM MANAJEMEN DATA MAHASISWA ===")
    print("1. Tambah Data Mahasiswa")
    print("2. Tampilkan Seluruh Data")
    print("3. Cari Mahasiswa Berdasarkan NIM")
    print("4. Ubah Data Mahasiswa")
    print("5. Hapus Data Mahasiswa")
    print("6. Statistik Data")
    print("0. Keluar")

def tambah_data():
    print("\n--- Tambah Data Mahasiswa ---")
    nim = input("NIM: ")
    nama = input("Nama: ")
    prodi = input("Prodi: ")
    nilai = float(input("Nilai: "))
    
    mahasiswa = {
        'nim': nim,
        'nama': nama,
        'prodi': prodi,
        'nilai': nilai
    }
    data_mahasiswa.append(mahasiswa)
    print("Data berhasil ditambahkan!")

def tampilkan_data():
    print("\n--- Seluruh Data Mahasiswa ---")
    if not data_mahasiswa:
        print("Belum ada data mahasiswa.")
        return
    
    print(f"{'NIM':<12} {'NAMA':<20} {'PRODI':<20} {'NILAI':<10}")
    print("-" * 65)
    for mhs in data_mahasiswa:
        print(f"{mhs['nim']:<12} {mhs['nama']:<20} {mhs['prodi']:<20} {mhs['nilai']:<10}")

def cari_mahasiswa():
    print("\n--- Cari Mahasiswa ---")
    if not data_mahasiswa:
        print("Belum ada data mahasiswa.")
        return
    
    nim = input("Masukkan NIM: ")
    
    ditemukan = False
    for mhs in data_mahasiswa:
        if mhs['nim'] == nim:
            print(f"\nNIM    : {mhs['nim']}")
            print(f"Nama   : {mhs['nama']}")
            print(f"Prodi  : {mhs['prodi']}")
            print(f"Nilai  : {mhs['nilai']}")
            ditemukan = True
            break
    
    if not ditemukan:
        print("Data tidak ditemukan!")

def ubah_data():
    print("\n--- Ubah Data Mahasiswa ---")
    if not data_mahasiswa:
        print("Belum ada data mahasiswa.")
        return
    
    nim = input("Masukkan NIM yang ingin diubah: ")
    
    ditemukan = False
    for mhs in data_mahasiswa:
        if mhs['nim'] == nim:
            print("Data ditemukan!")
            nama_baru = input(f"Nama baru ({mhs['nama']}): ")
            if nama_baru:
                mhs['nama'] = nama_baru
            prodi_baru = input(f"Prodi baru ({mhs['prodi']}): ")
            if prodi_baru:
                mhs['prodi'] = prodi_baru
            nilai_input = input(f"Nilai baru ({mhs['nilai']}): ")
            if nilai_input:
                mhs['nilai'] = float(nilai_input)
            print("Data berhasil diubah!")
            ditemukan = True
            break
    
    if not ditemukan:
        print("Data tidak ditemukan!")

def hapus_data():
    print("\n--- Hapus Data Mahasiswa ---")
    if not data_mahasiswa:
        print("Belum ada data mahasiswa.")
        return
    
    nim = input("Masukkan NIM yang ingin dihapus: ")
    
    ditemukan = False
    for i, mhs in enumerate(data_mahasiswa):
        if mhs['nim'] == nim:
            data_mahasiswa.pop(i)
            print("Data berhasil dihapus!")
            ditemukan = True
            break
    
    if not ditemukan:
        print("Data tidak ditemukan!")

def statistik():
    print("\n--- Statistik Data ---")
    if not data_mahasiswa:
        print("Belum ada data mahasiswa.")
        return
    
    print(f"Jumlah mahasiswa: {len(data_mahasiswa)}")
    
    total_nilai = sum(mhs['nilai'] for mhs in data_mahasiswa)
    rata_rata = total_nilai / len(data_mahasiswa)
    nilai_tertinggi = max(mhs['nilai'] for mhs in data_mahasiswa)
    nilai_terendah = min(mhs['nilai'] for mhs in data_mahasiswa)
    
    print(f"Nilai rata-rata: {rata_rata:.2f}")
    print(f"Nilai tertinggi: {nilai_tertinggi}")
    print(f"Nilai terendah: {nilai_terendah}")

while True:
    tampilkan_menu()
    pilihan = input("\nPilih menu (0-6): ")
    
    if pilihan == '1':
        tambah_data()
    elif pilihan == '2':
        tampilkan_data()
    elif pilihan == '3':
        cari_mahasiswa()
    elif pilihan == '4':
        ubah_data()
    elif pilihan == '5':
        hapus_data()
    elif pilihan == '6':
        statistik()
    elif pilihan == '0':
        print("\nTerima kasih! Program selesai.")
        break
    else:
        print("Pilihan tidak valid!")
        
        