import math

def gcd(a, b):
    while b:
        a, b = b, a % b
    return a


def cari_e(phi):
    for e in range(2, phi):
        if gcd(e, phi) == 1:
            return e


def cari_d(e, phi):
    d = 1
    while (d * e) % phi != 1:
        d += 1
    return d


def encrypt(pesan, e, n):
    cipher = []
    for huruf in pesan:
        m = ord(huruf)
        c = pow(m, e, n)
        cipher.append(c)
    return cipher


def decrypt(cipher, d, n):
    pesan = ""
    for c in cipher:
        m = pow(c, d, n)
        pesan += chr(m)
    return pesan


# key milik kita
my_public_key = None
my_private_key = None

# simpan info pesan
pengirim_public = None
ciphertext = None


while True:

    print("\n=== RSA SECURE CHAT ===")
    print("1. Generate Key Saya")
    print("2. Encrypt Pesan")
    print("3. Decrypt Pesan")
    print("4. Keluar")

    menu = input("Pilih menu: ")

    # ==========================
    # GENERATE KEY
    # ==========================
    if menu == "1":

        p = int(input("Masukkan bilangan prima p: "))
        q = int(input("Masukkan bilangan prima q: "))

        n = p * q
        phi = (p - 1) * (q - 1)

        e = cari_e(phi)
        d = cari_d(e, phi)

        my_public_key = (e, n)
        my_private_key = (d, n)

        print("\nPublic Key Saya :", my_public_key)
        print("Private Key Saya:", my_private_key)

    # ==========================
    # ENCRYPT
    # ==========================
    elif menu == "2":

        print("\nMasukkan Public Key Pengirim")
        e_sender = int(input("Masukkan e: "))
        n_sender = int(input("Masukkan n: "))

        print("\nMasukkan Public Key Penerima")
        e_receiver = int(input("Masukkan e: "))
        n_receiver = int(input("Masukkan n: "))

        pesan = input("Pesan: ")

        cipher = encrypt(pesan, e_receiver, n_receiver)

        pengirim_public = (e_sender, n_sender)
        ciphertext = cipher

        print("\n=== PESAN TERKIRIM ===")
        print("Public Key Pengirim :", pengirim_public)
        print("Public Key Penerima :", (e_receiver, n_receiver))
        print("Ciphertext :", cipher)

    # ==========================
    # DECRYPT
    # ==========================
    elif menu == "3":

        print("\n=== DECRYPT PESAN ===")

        d = int(input("Masukkan private key (d): "))
        n = int(input("Masukkan n: "))

        ciphertext_input = input("Masukkan Ciphertext (pisahkan koma): ")
        ciphertext = [int(x.strip()) for x in ciphertext_input.split(",")]

        plaintext = ""
        for c in ciphertext:
            m = pow(c, d, n)
            plaintext += chr(m)

        print("\n=== PESAN MASUK ===")
        print("Public Key Pengirim :", pengirim_public)
        print("Pesan asli:", plaintext)

    # ==========================
    # EXIT
    # ==========================
    elif menu == "4":
        break

    else:
        print("Menu tidak valid")