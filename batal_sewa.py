daftar_kamera = {
    "kamera canon" : {"harga" : 300000, "stok" : 10},
    "kamera sony" : {"harga" : 200000, "stok" : 20},
    "kamera nikon" : {"harga" : 250000, "stok" : 15},
    "kamera panasonic" : {"harga" : 275000 , "stok" : 12},
    "kamera olympus" : {"harga" : 220000, "stok" : 18}
}


riwayat = [{"Nama" : "Irfan", "Nomor ID" : 1933, "Nama Barang" : "kamera sony",
            "Durasi Sewa" : 2, "Harga" : 250000, "Biaya Jaminan" : 250000, "Total Biaya" : 750000}
        
  ]

def batal_sewa():
    no = 1
    for i in riwayat:
        print(f"Nomor Transaski: {no}")
        print("Nama : ", i["Nama"])
        print("Nomor ID: ", i["Nomor ID"])
        print("Nama Barang : ", i["Nama Barang"])
        print("Durasi Sewa : ", i["Durasi Sewa"])
        print("Harga : ", i["Harga"])
        print("Total Biaya : ", i["Total Biaya"])
        print("-----------------------")
        no = no + 1

    no_trans = int(input("Masukkan nomor transaksi: ")) 
    indeks = no_trans - 1
    del riwayat[indeks]
    print("Transaksi Sewa berhasil dibatalkan")
    print(riwayat)

batal_sewa()