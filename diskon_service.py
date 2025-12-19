class DiskonCalculator:
    def hitung_diskon(self, harga_awal, persentase_diskon):
        if harga_awal < 0 or persentase_diskon < 0:
            raise ValueError("Input tidak boleh negatif")

        jumlah_diskon = harga_awal * persentase_diskon / 100
        harga_akhir = harga_awal - jumlah_diskon

        return harga_akhir
