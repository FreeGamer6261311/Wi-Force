#!/usr/bin/env python3
import itertools
import string
import os
import time

USER_NAME = "Mustafa Yazıcı"

def banner():
    os.system("clear")
    print("\033[1;36m")
    print("==============================================")
    print("        Wordlist Oluşturucu - Kali Edition")
    print(f"           Geliştiren: {USER_NAME}")
    print("==============================================\033[0m")

def wordlist_generator():
    banner()
    try:
        length = int(input("Kaç karakterli kombinasyonlar üretilecek? "))
        include_letters = input("Harfler dahil edilsin mi? (e/h): ").lower() == "e"
        include_digits = input("Rakamlar dahil edilsin mi? (e/h): ").lower() == "e"
        include_symbols = input("Özel karakterler dahil edilsin mi? (e/h): ").lower() == "e"
        batch_size = int(input("Kaç satırda bir dosya kaydedilsin? "))
    except ValueError:
        print("[!] Geçersiz giriş!")
        return

    chars = ""
    if include_letters:
        chars += string.ascii_letters
    if include_digits:
        chars += string.digits
    if include_symbols:
        chars += string.punctuation

    if not chars:
        print("[!] Hiçbir karakter türü seçilmedi, çıkılıyor...")
        return

    batch_count = 1
    line_count = 0
    filename = f"wordlist_{batch_count}.txt"
    f = open(filename, "w")

    print(f"[*] Kombinasyonlar oluşturuluyor... Karakter seti: {chars}")
    time.sleep(1)

    for combo in itertools.product(chars, repeat=length):
        f.write("".join(combo) + "\n")
        line_count += 1
        if line_count >= batch_size:
            f.close()
            print(f"[+] {filename} kaydedildi.")
            batch_count += 1
            line_count = 0
            filename = f"wordlist_{batch_count}.txt"
            f = open(filename, "w")

    f.close()
    print(f"[+] Wordlist {batch_count} dosya halinde kaydedildi.")

if __name__ == "__main__":
    wordlist_generator()
