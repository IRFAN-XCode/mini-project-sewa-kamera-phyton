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
    for nilai, kunci in daftar_kamera.items():
        print(f"{nilai} : {kunci}")
    print("Lanjut Sewa? (y/n)")
    jawab = input("Jawaban: ")
    if jawab == "y":
        proses_sewa = sewa_barang()
    else:
        print("Kembali ke Menu Utama")

def sewa_barang():
    print("=== Daftar Kamera ====")
    for nilai, kunci in daftar_kamera.items():
        print(f"{nilai} : {kunci}")
    pilih = input("Masukkan nama kamera yang ingin disewa: ")
    nama = str(input("Masukkan Nama Anda: "))
    no_id = int(input("Masukkan Nomor Identitas: "))
    durasi = int(input("Masukkan lama sewa (hari): "))
    harga = daftar_kamera[pilih]["harga"]
    riwayat.append({
        "Nama": nama,
        "Nomor ID" : no_id,
        "Nama Barang" : pilih,
        "Durasi Sewa" : durasi,
        "Harga" : harga,
        "Total Biaya" : durasi * harga
    })
    print(riwayat)

lihat_barang()