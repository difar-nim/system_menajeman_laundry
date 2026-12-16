from models.pelanggan import Pelanggan
from models.layanan import Layanan


class Pesanan:
    STATUS_VALID = ("Diterima", "Dicuci", "Selesai", "Diambil")

    def __init__(
        self,
        id_pesanan: int,
        pelanggan: Pelanggan,
        layanan: Layanan,
        berat: float,
        status: str = "Diterima",
        total: float | None = None,
    ):
        if berat <= 0:
            raise ValueError("Berat cucian harus lebih dari 0 kg.")
        if status not in self.STATUS_VALID:
            raise ValueError(f"Status harus salah satu dari: {', '.join(self.STATUS_VALID)}")

        self.__id = id_pesanan
        self.__pelanggan = pelanggan
        self.__layanan = layanan
        self.__berat = float(berat)
        self.__status = status
        self.__total = float(total) if total is not None else self.hitung_total()

    @property
    def id(self) -> int:
        return self.__id

    @property
    def pelanggan(self) -> Pelanggan:
        return self.__pelanggan

    @property
    def layanan(self) -> Layanan:
        return self.__layanan

    @property
    def berat(self) -> float:
        return self.__berat

    @property
    def total(self) -> float:
        return self.__total

    @property
    def status(self) -> str:
        return self.__status

    def hitung_total(self) -> float:
        self.__total = self.__layanan.hitung_biaya(self.__berat)
        return self.__total

    def ubah_berat(self, berat_baru: float):
        if berat_baru <= 0:
            raise ValueError("Berat cucian baru harus lebih dari 0 kg.")
        self.__berat = float(berat_baru)
        self.hitung_total()

    def ubah_status(self, status_baru: str):
        if status_baru not in self.STATUS_VALID:
            raise ValueError(f"Status tidak valid. Pilih: {', '.join(self.STATUS_VALID)}")
        self.__status = status_baru