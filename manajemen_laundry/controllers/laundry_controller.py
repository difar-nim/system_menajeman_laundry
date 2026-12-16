from models.pelanggan import Pelanggan
from models.layanan import LayananKiloan, LayananExpress
from models.pesanan import Pesanan
from models.repository import PelangganRepository, PesananRepository
from views.laundry_view import BaseView


class LaundryController:
    def __init__(
        self,
        pelanggan_repo: PelangganRepository,
        pesanan_repo: PesananRepository,
        view: BaseView,
    ):
        self.__pelanggan_repo = pelanggan_repo
        self.__pesanan_repo = pesanan_repo
        self.__view = view

        self.__katalog_layanan = {
            "kiloan": LayananKiloan("Cuci Setrika Reguler", 7000),
            "express": LayananExpress("Cuci Setrika Express (1 Hari)", 10000, 5000),
        }

    def halaman_utama(self, hasil_cari=None):
        semua_pesanan = self.__pesanan_repo.semua()
        total_omzet = sum(p.total for p in semua_pesanan)
        selesai = sum(1 for p in semua_pesanan if p.status in ("Selesai", "Diambil"))

        context = {
            "pelanggan_list": self.__pelanggan_repo.semua(),
            "pesanan_list": hasil_cari if hasil_cari is not None else semua_pesanan,
            "katalog_layanan": self.__katalog_layanan,
            "status_valid": Pesanan.STATUS_VALID,
            "laporan": {
                "total_transaksi": len(semua_pesanan),
                "pesanan_selesai": selesai,
                "total_pendapatan": total_omzet,
            },
            "sedang_cari": hasil_cari is not None,
        }
        return self.__view.render_dashboard(context)

    # ==================== CRUD PELANGGAN ====================
    def tambah_pelanggan(self, form_data: dict) -> tuple[str, str]:
        try:
            id_pel = int(form_data.get("id_pelanggan", 0))
            nama = form_data.get("nama", "")
            telepon = form_data.get("telepon", "")

            pelanggan = Pelanggan(id_pel, nama, telepon)
            self.__pelanggan_repo.tambah(pelanggan)
            return f"Pelanggan '{nama}' berhasil ditambahkan.", "success"
        except ValueError as e:
            return f"Gagal menambah pelanggan: {e}", "danger"

    def ubah_pelanggan(self, form_data: dict) -> tuple[str, str]:
        try:
            id_pel = int(form_data.get("id_pelanggan", 0))
            nama_baru = form_data.get("nama", "")
            telepon_baru = form_data.get("telepon", "")

            pelanggan = self.__pelanggan_repo.cari(id_pel)
            pelanggan.ubah_data(nama_baru, telepon_baru)
            self.__pelanggan_repo.ubah(pelanggan)
            return f"Data pelanggan ID #{id_pel} berhasil diperbarui.", "success"
        except ValueError as e:
            return f"Gagal mengubah pelanggan: {e}", "danger"

    def hapus_pelanggan(self, id_pel: int) -> tuple[str, str]:
        try:
            if self.__pesanan_repo.cari_by_pelanggan(id_pel):
                raise ValueError("Pelanggan masih memiliki riwayat pesanan.")
            self.__pelanggan_repo.hapus(id_pel)
            return f"Pelanggan ID #{id_pel} berhasil dihapus.", "success"
        except ValueError as e:
            return f"Gagal menghapus pelanggan: {e}", "danger"

    # ==================== TRANSAKSI PESANAN ====================
    def buat_pesanan(self, form_data: dict) -> tuple[str, str]:
        try:
            id_pes = int(form_data.get("id_pesanan", 0))
            id_pel = int(form_data.get("id_pelanggan", 0))
            kode_layanan = form_data.get("kode_layanan", "")
            berat = float(form_data.get("berat", 0))

            if kode_layanan not in self.__katalog_layanan:
                raise ValueError("Jenis layanan tidak valid.")

            pelanggan = self.__pelanggan_repo.cari(id_pel)
            layanan = self.__katalog_layanan[kode_layanan]
            pesanan = Pesanan(id_pes, pelanggan, layanan, berat)
            self.__pesanan_repo.tambah(pesanan)

            return (
                f"Pesanan #{id_pes} berhasil dibuat (Total: Rp{pesanan.total:,.0f}).",
                "success",
            )
        except ValueError as e:
            return f"Gagal membuat pesanan: {e}", "danger"

    def cari_pesanan(self, query_params: dict):
        mode = query_params.get("mode", "")
        keyword = query_params.get("keyword", "").strip()
        if not keyword:
            return None, None

        val = int(keyword)
        if mode == "id_pesanan":
            return [self.__pesanan_repo.cari(val)], f"Hasil pencarian ID Order #{val}"
        elif mode == "id_pelanggan":
            hasil = self.__pesanan_repo.cari_by_pelanggan(val)
            return hasil, f"Menampilkan {len(hasil)} pesanan untuk Pelanggan ID #{val}"
        raise ValueError("Mode pencarian tidak valid.")

    def ubah_pesanan(self, form_data: dict) -> tuple[str, str]:
        try:
            id_pes = int(form_data.get("id_pesanan", 0))
            berat_baru = float(form_data.get("berat_baru", 0))

            pesanan = self.__pesanan_repo.cari(id_pes)
            pesanan.ubah_berat(berat_baru)
            self.__pesanan_repo.ubah(pesanan)
            return (
                f"Berat pesanan #{id_pes} diubah menjadi {berat_baru} kg (Total: Rp{pesanan.total:,.0f}).",
                "success",
            )
        except ValueError as e:
            return f"Gagal mengubah berat pesanan: {e}", "danger"

    def ubah_status_pesanan(self, form_data: dict) -> tuple[str, str]:
        try:
            id_pes = int(form_data.get("id_pesanan", 0))
            status_baru = form_data.get("status_baru", "")

            pesanan = self.__pesanan_repo.cari(id_pes)
            pesanan.ubah_status(status_baru)
            self.__pesanan_repo.ubah(pesanan)
            return f"Status pesanan #{id_pes} diubah menjadi '{status_baru}'.", "success"
        except ValueError as e:
            return f"Gagal mengubah status: {e}", "danger"

    def hapus_pesanan(self, id_pes: int) -> tuple[str, str]:
        try:
            self.__pesanan_repo.hapus(id_pes)
            return f"Pesanan #{id_pes} berhasil dihapus.", "success"
        except ValueError as e:
            return f"Gagal menghapus pesanan: {e}", "danger"