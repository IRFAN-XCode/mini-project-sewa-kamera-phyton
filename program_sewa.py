daftar_kamera = {
    "kamera canon" : {"harga" : 300000, "stok" : 10},
    "kamera sony" : {"harga" : 200000, "stok" : 20},
    "kamera nikon" : {"harga" : 250000, "stok" : 15},
    "kamera panasonic" : {"harga" : 275000 , "stok" : 12},
    "kamera olympus" : {"harga" : 220000, "stok" : 18}
}


riwayat = [
  ]

def lihat_barang():
    print("=== DAFTAR KAMERA ===")
    for nilai, kunci in daftar_kamera.items(): # Digunakan untuk menampilkan list dictionary daftar kamera
        print(f"{nilai} : {kunci}")
    print("Lanjut Sewa? (y/n)")
    jawab = input("Jawaban: ") # jawaban y atau n
    if jawab == "y":
        proses_sewa = sewa_barang() # memanggil fungsi sewa_barang()
    else:
        print("Kembali ke Menu Utama")

def sewa_barang():
    print("=== Daftar Kamera ====")
    for nilai, kunci in daftar_kamera.items():
        print(f"{nilai} : {kunci}")
    pilih = input("Masukkan nama kamera yang ingin disewa: ") # input nama kamera
    nama = str(input("Masukkan Nama Anda: ")) # input nama 
    no_id = int(input("Masukkan Nomor Identitas: ")) # input nomor id
    durasi = int(input("Masukkan lama sewa (hari): ")) # input lama sewa
    harga = daftar_kamera[pilih]["harga"]
    riwayat.append({ # menambahkan data ke dalam list riwayat
        "Nama": nama,
        "Nomor ID" : no_id,
        "Nama Barang" : pilih,
        "Durasi Sewa" : durasi,
        "Harga" : harga,
        "Total Biaya" : durasi * harga
    })
    print(riwayat)

def ubah_sewa():
    print("==== Daftar Riwayat Sewa ====")
    if riwayat: # jika list riwayat tidak kosong akan menjalankan for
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
        # input nomor transaksi
        no_trans = int(input("Masukkan nomor transaksi yang ingin diubah: "))
        indeks = no_trans - 1 
         # proses mengubah data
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
        else:
            print("Nomor transaksi tidak ditemukan")
    else:
        print("Anda belum melakukan transaksi")

def batal_sewa():
    no = 1
    for i in riwayat: # menampilkan riwayat sewa
        print(f"Nomor Transaski: {no}")
        print("Nama : ", i["Nama"])
        print("Nomor ID: ", i["Nomor ID"])
        print("Nama Barang : ", i["Nama Barang"])
        print("Durasi Sewa : ", i["Durasi Sewa"])
        print("Harga : ", i["Harga"])
        print("Total Biaya : ", i["Total Biaya"])
        print("-----------------------")
        no = no + 1
    # input nomor transaksi
    no_trans = int(input("Masukkan nomor transaksi: "))
    indeks = no_trans - 1
    del riwayat[indeks] # menghapus data transaksi
    print("Transaksi Sewa berhasil dibatalkan")
    print(riwayat)

