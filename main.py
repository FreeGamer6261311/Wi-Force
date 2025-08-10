#!/usr/bin/env python3
import os
import time

USER_NAME = "Mustafa Yazıcı"

def banner():
    os.system("clear")
    print("\033[1;33m")
    print("==============================================")
    print("      Kali Wi-Fi & Wordlist Toolkit")
    print(f"          Geliştiren: {USER_NAME}")
    print("==============================================\033[0m")

def main_menu():
    while True:
        banner()
        print("1) Wi-Fi BruteForce Aracı")
        print("2) Wordlist Oluşturucu")
        print("3) Çıkış")

        choice = input("\nSeçim yap: ").strip()

        if choice == "1":
            os.system("python3 wi-force.py")
            input("\nDevam etmek için Enter'a bas...")
        elif choice == "2":
            os.system("python3 wordlist.py")
            input("\nDevam etmek için Enter'a bas...")
        elif choice == "3":
            print("Çıkılıyor...")
            time.sleep(1)
            break
        else:
            print("[!] Geçersiz seçim!")
            time.sleep(1)

if __name__ == "__main__":
    main_menu()
