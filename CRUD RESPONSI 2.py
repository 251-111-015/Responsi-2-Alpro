barang = []
riwayat = []
id_barang = 1


def tambah_barang():
    global id_barang
    nama = input("Nama Barang: ").strip()

    for b in barang:
        if b["nama"].lower() == nama.lower():
            print("Barang Dengan Nama Tersebut Sudah Ada Dalam Daftar.")
            return

    try:
        harga = int(input("Harga Barang: "))
        stok = int(input("Stok Awal: "))

        if harga < 500 or stok < 0:
            print("Harga Minimal 500 Dan Stok Tidak Boleh Negatif.")
            return
    except ValueError:
        print("Harga Dan Stok Harus Berupa Angka.")
        return

    barang.append({
        "id": id_barang,
        "nama": nama.capitalize(),
        "harga": harga,
        "stok": stok
    })

    riwayat.append(
        f"Barang Masuk: {nama.capitalize()} | Stok {stok} | Harga Rp{harga}"
    )

    id_barang += 1
    print("Barang Berhasil Ditambahkan.")


def tampilkan_barang():
    if not barang:
        print("\nBelum Ada Data Barang.")
    else:
        print("\nDaftar Barang")
        print("-" * 60)
        for b in barang:
            print(
                f"ID: {b['id']} | Nama: {b['nama']} | "
                f"Harga: Rp{b['harga']} | Stok: {b['stok']}"
            )
        print("-" * 60)


def update_barang():
    tampilkan_barang()
    if not barang:
        return

    try:
        id_update = int(input("Masukkan ID Barang Yang Ingin Diupdate: "))
    except ValueError:
        print("ID Harus Berupa Angka.")
        return

    for b in barang:
        if b["id"] == id_update:
            nama_lama = b["nama"]
            stok_lama = b["stok"]
            harga_lama = b["harga"]

            nama_baru = input("Nama Baru: ").strip()

            for other in barang:
                if other["id"] != id_update and other["nama"].lower() == nama_baru.lower():
                    print("Nama Barang Sudah Digunakan.")
                    return

            try:
                harga_baru = int(input("Harga Baru: "))
                stok_baru = int(input("Stok Baru: "))

                if harga_baru < 500 or stok_baru < 0:
                    print("Harga Minimal 500 Dan Stok Tidak Boleh Negatif.")
                    return
            except ValueError:
                print("Harga Dan Stok Harus Berupa Angka.")
                return


            riwayat.append(
                f"Barang Diubah: {nama_lama} > {nama_baru.capitalize()} | "
                f"Stok {stok_baru} | Harga Rp{harga_baru}"
            )

            riwayat.append(
                f"Barang Keluar: {nama_lama} | Stok {stok_lama} | Harga Rp{harga_lama}"
            )

            b["nama"] = nama_baru.capitalize()
            b["harga"] = harga_baru
            b["stok"] = stok_baru

            print("Barang Berhasil Diupdate.")
            return

    print("Barang Tidak Ditemukan.")


def hapus_barang():
    tampilkan_barang()
    if not barang:
        return

    try:
        id_hapus = int(input("Masukkan ID Barang Yang Ingin Dihapus: "))
    except ValueError:
        print("ID Harus Berupa Angka.")
        return

    for b in barang:
        if b["id"] == id_hapus:
            barang.remove(b)
            riwayat.append(
                f"Barang Dihapus: {b['nama']} | Harga Rp{b['harga']} |Stok {b['stok']}"
            )
            print("Barang Berhasil Dihapus.")
            return

    print("Barang Tidak Ditemukan.")


def tampilkan_riwayat():
    if not riwayat:
        print("\nBelum Ada Riwayat.")
    else:
        print("\nRiwayat Perubahan Barang")
        print("-" * 60)
        for i, r in enumerate(riwayat, start=1):
            print(f"{i}. {r}")
        print("-" * 60)


def menu():
    while True:
        print("""
===== Menu Manajemen Barang =====
1. Tambah Barang
2. Tampilkan Barang
3. Update Barang
4. Hapus Barang
5. Riwayat
6. Keluar
""")
        pilihan = input("Pilih Menu: ")

        if pilihan == "1":
            tambah_barang()
        elif pilihan == "2":
            tampilkan_barang()
        elif pilihan == "3":
            update_barang()
        elif pilihan == "4":
            hapus_barang()
        elif pilihan == "5":
            tampilkan_riwayat()
        elif pilihan == "6":
            print("Terima Kasih.")
            break
        else:
            print("Menu Tidak Valid.")


menu()
