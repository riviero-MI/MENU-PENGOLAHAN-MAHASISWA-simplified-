students = {}

while True:
    print("\n" + "=" * 40)
    print("MENU PENGOLAHAN MAHASISWA")
    print("=" * 40)
    print("1. Tambah Mahasiswa")
    print("2. Tampilkan Semua Mahasiswa")
    print("3. Cari Mahasiswa (NIM)")
    print("4. Hapus Mahasiswa")
    print("5. Keluar")

    choice = input("\nPilih opsi (1-5): ")

    if choice == '1':
        name = input("Nama Mahasiswa:")
        nim = input("NIM:")
        prodi = input("Masukkan Program Studi:")
        students[nim] = name, prodi
        print(f"Added {nim}: {name} - {prodi} ")

    elif choice == '2':
        if students:
            for nim, data in students.items():
                name, prodi = data
                print(f" NIM: {nim}, Nama: {name}, Program Studi: {prodi}")
        else:
            print("Mahasiswa tidak ditemukan.")
    elif choice == '3':
        nim = input("Cari Mahasiswa (NIM):")
        if nim in students:
            name, prodi = students[nim]
            print(f"Found: NIM: {nim}, Nama: {name}, Program Studi: {prodi}")
        else:
            print("Mahasiswa tidak ditemukan.")
    elif choice == '4':
        nim = input("Hapus Mahasiswa (NIM): ")
        if nim in students:
            del students[nim]
            print(f"Deleted: {nim}, Nama: {name}, Program Studi: {prodi}")
        else:
          print("Mahasiswa tidak ditemukan.")
    elif choice == '5':
        break