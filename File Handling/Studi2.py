import os

def registrasi():
    print("\n=== REGISTRASI AKUN BARU ===")
    username = input("Masukkan username: ")
    
    if cek_username_ada(username):
        print("Username sudah ada!")
        return
    
    password = input("Masukkan password: ")
    
    with open("users.txt", "a") as f:
        f.write(f"{username},{password}\n")
    
    print("Registrasi berhasil!")

def cek_username_ada(username):
    if not os.path.exists("users.txt"):
        return False
    
    with open("users.txt", "r") as f:
        for line in f:
            data = line.strip().split(",")
            if data[0] == username:
                return True
    return False

def login():
    print("\n=== LOGIN ===")
    username = input("Masukkan username: ")
    password = input("Masukkan password: ")
    
    if not os.path.exists("users.txt"):
        print("Login berhasil!")
        return False
    
    with open("users.txt", "r") as f:
        for line in f:
            data = line.strip().split(",")
            if data[0] == username and data[1] == password:
                print("Login berhasil!")
                return True
    
    print("Login gagal! Username atau password salah.")
    return False

def ganti_password():
    print("\n=== GANTI PASSWORD ===")
    username = input("Masukkan username: ")
    password_lama = input("Masukkan password lama: ")
    
    if not os.path.exists("users.txt"):
        print("User tidak ditemukan!")
        return
    
    users = []
    found = False
    
    with open("users.txt", "r") as f:
        for line in f:
            data = line.strip().split(",")
            if data[0] == username and data[1] == password_lama:
                password_baru = input("Masukkan password baru: ")
                users.append(f"{username},{password_baru}\n")
                found = True
                print("Password berhasil diganti!")
            else:
                users.append(line)
    
    if found:
        with open("users.txt", "w") as f:
            f.writelines(users)
    else:
        print("Username atau password salah!")

def daftar_pengguna():
    print("\n=== DAFTAR PENGGUNA ===")
    
    if not os.path.exists("users.txt"):
        print("Belum ada pengguna terdaftar.")
        return
    
    with open("users.txt", "r") as f:
        no = 1
        for line in f:
            data = line.strip().split(",")
            print(f"{no}. Username: {data[0]}")
            no += 1

def main():
    print("Contoh isi users.txt:")
    print("admin,admin123")
    print("budi,rahasia")
    
    while True:
        print("\n" + "="*40)
        print("SISTEM LOGIN DAN REGISTRASI")
        print("="*40)
        print("1. Registrasi Akun Baru")
        print("2. Login")
        print("3. Ganti Password")
        print("4. Daftar Pengguna")
        print("0. Keluar")
        print("="*40)
        
        pilihan = input("Pilih menu: ")
        
        if pilihan == "1":
            registrasi()
        elif pilihan == "2":
            login()
        elif pilihan == "3":
            ganti_password()
        elif pilihan == "4":
            daftar_pengguna()
        elif pilihan == "0":
            print("Terima kasih!")
            break
        else:
            print("Pilihan tidak valid!")

if __name__ == "__main__":
    main()