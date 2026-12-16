from abc import ABC, abstractmethod


class Layanan(ABC):
    def __init__(self, nama: str, harga: float):
        if not nama or not nama.strip():
            raise ValueError("Nama layanan tidak boleh kosong.")
        if harga <= 0:
            raise ValueError("Harga layanan harus lebih dari 0.")

        self.__nama = nama.strip()
        self.__harga = float(harga)

    @property
    def nama(self) -> str:
        return self.__nama

    @property
    def harga(self) -> float:
        return self.__harga

    def ubah_harga(self, harga_baru: float):
        if harga_baru <= 0:
            raise ValueError("Harga baru harus lebih dari 0.")
        self.__harga = float(harga_baru)

    @abstractmethod
    def hitung_biaya(self, berat: float) -> float:
        pass


class LayananKiloan(Layanan):
    def hitung_biaya(self, berat: float) -> float:
        if berat <= 0:
            raise ValueError("Berat cucian harus lebih dari 0 kg.")
        return self.harga * berat


class LayananExpress(Layanan):
    def __init__(self, nama: str, harga: float, biaya_tambahan: float):
        super().__init__(nama, harga)
        if biaya_tambahan < 0:
            raise ValueError("Biaya tambahan tidak boleh negatif.")
        self.__biaya_tambahan = float(biaya_tambahan)

    @property
    def biaya_tambahan(self) -> float:
        return self.__biaya_tambahan

    def hitung_biaya(self, berat: float) -> float:
        if berat <= 0:
            raise ValueError("Berat cucian harus lebih dari 0 kg.")
        return (self.harga * berat) + self.__biaya_tambahan