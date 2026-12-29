class Policy:
    def __init__(self, nama, usia, uang_pertanggungan):
        self.nama = nama
        self.usia = usia
        self.uang_pertanggungan = uang_pertanggungan

    def hitung_premi(self):
        premi = 0.02 * self.uang_pertanggungan
        if self.usia > 50:
            premi *= 1.30
        return premi


class Claim:
    def __init__(self, jumlah, peserta=""):
        self.jumlah = jumlah
        self.peserta = peserta

    def __add__(self, other):
        if isinstance(other, Claim):
            return Claim(self.jumlah + other.jumlah, "Total Klaim")
        return NotImplemented