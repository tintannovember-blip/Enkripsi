import urllib.parse
def rot13_rot5_custom(text):
    result = "" # untuk menyimpan hasil
    for char in text:
        if char.islower(): #mengecek huruf kecil
            # ROT13 untuk huruf kecil
            result += chr((ord(char) - ord('a') + 13) % 26 + ord('a')) 
        elif char.isupper(): # mengecek huruf besar
            # ROT13 untuk huruf besar
            result += chr((ord(char) - ord('A') + 13) % 26 + ord('A')) # logika menggeser huruf
        elif char.isdigit():
            # Substitusi 0-4 ↔ 5-9
            num = int(char)
            if num <= 4:
                num += 5
            else:
                num -= 5
            result += str(num)
        else:
            result += char
    return result

def generate_wa_link(number, message):
    # Hapus karakter selain angka dari nomor
    number = ''.join(filter(str.isdigit, number))
    # Encode pesan agar bisa masuk ke URL
    encoded_message = urllib.parse.quote(message)
    return f"https://wa.me/{number}?text={encoded_message}"

def main():
    print("=== ROT13 + Substitusi Angka + WA Link Generator ===")
    while True:
        print("\nPilih opsi:")
        print("1. Enkripsi dan kirim ke WA")
        print("2. Dekripsi dan kirim ke WA")
        print("3. Keluar")
        choice = input("Masukkan pilihan (1/2/3): ")

        if choice == '1' or choice == '2':
            text = input("Masukkan teks: ")
            number = input("Masukkan nomor WA (contoh: 628123456789): ")
            processed_text = rot13_rot5_custom(text)
            if choice == '1':
                print("Hasil Enkripsi:", processed_text)
            else:
                print("Hasil Dekripsi:", processed_text)
            wa_link = generate_wa_link(number, processed_text)
            print("Klik link ini untuk WA:", wa_link)
        elif choice == '3':
            print("Keluar dari program.")
            break
        else:
            print("Pilihan tidak valid. Coba lagi.")

main()