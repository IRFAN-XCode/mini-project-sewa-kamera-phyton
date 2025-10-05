
import program_sewa


while True:
    print("=== Daftar Menu ===")
    print("1. Lihat Barang \n2. Sewa Barang \n"
    "3. Ubah Transaksi \n4. Pembatalan Transaksi \n5. Keluar")
    menu = int(input("Masukkan pilihan menu: "))
    if menu == 1:
        program_sewa.lihat_barang()
    elif menu == 2:
        program_sewa.sewa_barang()
    elif menu == 3:
        program_sewa.ubah_sewa()
    elif menu == 4:
        program_sewa.batal_sewa()
    else:
        print("PROGRAM SELESAI")
        break
    



