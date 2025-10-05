daftar_kamera = {
    "kamera canon" : {"harga" : 300000, "stok" : 10},
    "kamera sony" : {"harga" : 200000, "stok" : 20},
    "kamera nikon" : {"harga" : 250000, "stok" : 15},
    "kamera panasonic" : {"harga" : 275000 , "stok" : 12},
    "kamera olympus" : {"harga" : 220000, "stok" : 18}
}


riwayat = [{"Nama" : "irfan", "Nomor ID" : 1933, "Nama Barang" : "kamera sony",
            "Durasi Sewa" : 2, "Harga" : 200000, "Total Biaya" : 400000}]

def ubah_sewa():
    if riwayat:
        print("==== Daftar Riwayat Sewa ====")
        no = 1
        for i in riwayat:
            print(f"Nomor Transaksi: {no}")
            print("Nama : ", i["Nama"])
            print("Nomor ID: ", i["Nomor ID"])
            print("Nama Barang : ", i["Nama Barang"])
            print("Durasi Sewa : ", i["Durasi Sewa"])
            print("Harga : ", i["Harga"])
            print("Total Biaya : ", i["Total Biaya"])
            print("-----------------------")
            no = no + 1
        while True:    
            no_trans = int(input("Masukkan nomor transaksi yang ingin diubah: "))
            indeks = no_trans - 1
            if 0 <= indeks < len(riwayat):
                riwayat[indeks]["Nama"] = input("Nama Baru: ")
                riwayat[indeks]["Nomor ID"] = int(input("Nomor ID Baru: " ))
                barang = riwayat[indeks]["Nama Barang"] = input("Nama Barang Baru: ")
                durasi = riwayat[indeks]["Durasi Sewa"] = int(input("Durasi Sewa Baru (hari): "))
                harga = riwayat[indeks]["Harga"] = daftar_kamera[barang]["harga"]
                riwayat[indeks]["Total Biaya"] = durasi * harga 
                print(f"Transaksi dengan Nomor {no_trans} berhasil diubah")
                for r in riwayat:
                    print("Nama : ", i["Nama"])
                    print("Nomor ID: ", i["Nomor ID"])
                    print("Nama Barang : ", i["Nama Barang"])
                    print("Durasi Sewa : ", i["Durasi Sewa"])
                    print("Harga : ", i["Harga"])
                    print("Total Biaya : ", i["Total Biaya"])
                    print("-----------------------")
                break
            else:
                print("Nomor transaksi tidak ditemukan")
    else:
        print("Anda belum melakukan transaksi")

ubah_sewa()