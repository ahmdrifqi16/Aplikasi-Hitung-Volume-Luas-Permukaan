import os
import tabung
import kerucut
import balok
import bola
import limas

def clear_screen():
    # Membersihkan layar terminal agar terlihat rapi
    os.system('cls' if os.name == 'nt' else 'clear')

def header(judul):
    clear_screen()
    print("=" * 50)
    print(f"{judul.center(50)}")
    print("=" * 50)

def main():
    while True:
        header("APLIKASI KALKULATOR BANGUN RUANG")
        print(" Silakan pilih bangun ruang:")
        print(" 1. Tabung")
        print(" 2. Kerucut")
        print(" 3. Balok")
        print(" 4. Bola")
        print(" 5. Limas Segiempat")
        print(" 0. Keluar Program")
        print("-" * 50)
        
        pilihan = input(" Masukkan pilihan Anda (0-5): ")
        
        if pilihan == '0':
            header("TERIMA KASIH")
            print(" Sampai jumpa lagi!\n")
            break
            
        elif pilihan == '1':
            header("KALKULATOR TABUNG")
            r = float(input(" Masukkan jari-jari (r): "))
            t = float(input(" Masukkan tinggi (t)   : "))
            print("-" * 50)
            print(f" Volume         = {tabung.volume(r, t):.2f}")
            print(f" Luas Permukaan = {tabung.luas_permukaan(r, t):.2f}")
            
        elif pilihan == '2':
            header("KALKULATOR KERUCUT")
            r = float(input(" Masukkan jari-jari alas (r): "))
            t = float(input(" Masukkan tinggi (t)        : "))
            print("-" * 50)
            print(f" Volume         = {kerucut.volume(r, t):.2f}")
            print(f" Luas Permukaan = {kerucut.luas_permukaan(r, t):.2f}")
            
        elif pilihan == '3':
            header("KALKULATOR BALOK")
            p = float(input(" Masukkan panjang (p): "))
            l = float(input(" Masukkan lebar (l)  : "))
            t = float(input(" Masukkan tinggi (t) : "))
            print("-" * 50)
            print(f" Volume         = {balok.volume(p, l, t):.2f}")
            print(f" Luas Permukaan = {balok.luas_permukaan(p, l, t):.2f}")
            
        elif pilihan == '4':
            header("KALKULATOR BOLA")
            r = float(input(" Masukkan jari-jari (r): "))
            print("-" * 50)
            print(f" Volume         = {bola.volume(r):.2f}")
            print(f" Luas Permukaan = {bola.luas_permukaan(r):.2f}")
            
        elif pilihan == '5':
            header("KALKULATOR LIMAS SEGIEMPAT (ALAS PERSEGI)")
            s = float(input(" Masukkan panjang sisi alas (s): "))
            t = float(input(" Masukkan tinggi limas (t)     : "))
            print("-" * 50)
            print(f" Volume         = {limas.volume(s, t):.2f}")
            print(f" Luas Permukaan = {limas.luas_permukaan(s, t):.2f}")
            
        else:
            print("\n Pilihan tidak valid, silakan coba lagi.")
            
        print("-" * 50)
        input(" Tekan Enter untuk kembali ke menu utama...")

if __name__ == "__main__":
    main()