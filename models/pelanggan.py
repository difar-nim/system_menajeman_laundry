class Pelanggan:
    def __init__(self, id_pelanggan: int, nama: str, telepon: str):
        if not nama or not nama.strip():
            raise ValueError("Nama pelanggan tidak boleh kosong.")
        if not telepon or not telepon.strip():
            raise ValueError("Nomor telepon tidak boleh kosong.")

        self.__id = id_pelanggan
        self.__nama = nama.strip()
        self.__telepon = telepon.strip()

    @property
    def id(self) -> int:
        return self.__id

    @property
    def nama(self) -> str:
        return self.__nama

    @property
    def telepon(self) -> str:
        return self.__telepon

    def ubah_data(self, nama: str, telepon: str):
        if not nama or not nama.strip():
            raise ValueError("Nama pelanggan baru tidak boleh kosong.")
        if not telepon or not telepon.strip():
            raise ValueError("Nomor telepon baru tidak boleh kosong.")

        self.__nama = nama.strip()
        self.__telepon = telepon.strip()