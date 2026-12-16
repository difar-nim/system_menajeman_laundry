import sqlite3
from models.pelanggan import Pelanggan
from models.layanan import LayananKiloan, LayananExpress
from models.pesanan import Pesanan


class PelangganRepository:
    def __init__(self, db_path: str = "laundry.db"):
        self.__db_path = db_path
        self.__buat_tabel()

    def __connect(self):
        return sqlite3.connect(self.__db_path)

    def __buat_tabel(self):
        with self.__connect() as conn:
            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS pelanggan (
                    id INTEGER PRIMARY KEY,
                    nama TEXT NOT NULL,
                    telepon TEXT NOT NULL
                )
                """
            )

    def tambah(self, pelanggan: Pelanggan):
        try:
            with self.__connect() as conn:
                conn.execute(
                    "INSERT INTO pelanggan (id, nama, telepon) VALUES (?, ?, ?)",
                    (pelanggan.id, pelanggan.nama, pelanggan.telepon),
                )
        except sqlite3.IntegrityError:
            raise ValueError(f"Pelanggan dengan ID {pelanggan.id} sudah terdaftar.")

    def cari(self, id_pelanggan: int) -> Pelanggan:
        with self.__connect() as conn:
            row = conn.execute(
                "SELECT id, nama, telepon FROM pelanggan WHERE id = ?",
                (id_pelanggan,),
            ).fetchone()
        if not row:
            raise ValueError(f"Pelanggan dengan ID {id_pelanggan} tidak ditemukan.")
        return Pelanggan(row[0], row[1], row[2])

    def semua(self) -> list[Pelanggan]:
        with self.__connect() as conn:
            rows = conn.execute(
                "SELECT id, nama, telepon FROM pelanggan ORDER BY id ASC"
            ).fetchall()
        return [Pelanggan(r[0], r[1], r[2]) for r in rows]

    def ubah(self, pelanggan: Pelanggan):
        with self.__connect() as conn:
            cur = conn.execute(
                "UPDATE pelanggan SET nama = ?, telepon = ? WHERE id = ?",
                (pelanggan.nama, pelanggan.telepon, pelanggan.id),
            )
            if cur.rowcount == 0:
                raise ValueError(f"Pelanggan dengan ID {pelanggan.id} tidak ditemukan.")

    def hapus(self, id_pelanggan: int):
        with self.__connect() as conn:
            cur = conn.execute(
                "DELETE FROM pelanggan WHERE id = ?",
                (id_pelanggan,),
            )
            if cur.rowcount == 0:
                raise ValueError(f"Pelanggan dengan ID {id_pelanggan} tidak ditemukan.")


class PesananRepository:
    def __init__(self, pelanggan_repo: PelangganRepository, db_path: str = "laundry.db"):
        self.__pelanggan_repo = pelanggan_repo
        self.__db_path = db_path
        self.__buat_tabel()

    def __connect(self):
        return sqlite3.connect(self.__db_path)

    def __buat_tabel(self):
        with self.__connect() as conn:
            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS pesanan (
                    id INTEGER PRIMARY KEY,
                    id_pelanggan INTEGER NOT NULL,
                    jenis_layanan TEXT NOT NULL,
                    nama_layanan TEXT NOT NULL,
                    harga_layanan REAL NOT NULL,
                    biaya_tambahan REAL NOT NULL,
                    berat REAL NOT NULL,
                    total REAL NOT NULL,
                    status TEXT NOT NULL,
                    FOREIGN KEY (id_pelanggan) REFERENCES pelanggan(id)
                )
                """
            )

    def __row_to_pesanan(self, row) -> Pesanan:
        id_pes, id_pel, jenis, nama_lay, harga_lay, tambahan, berat, total, status = row
        pelanggan = self.__pelanggan_repo.cari(id_pel)
        if jenis == "Express":
            layanan = LayananExpress(nama_lay, harga_lay, tambahan)
        else:
            layanan = LayananKiloan(nama_lay, harga_lay)
        return Pesanan(id_pes, pelanggan, layanan, berat, status, total)

    def tambah(self, pesanan: Pesanan):
        jenis = "Express" if isinstance(pesanan.layanan, LayananExpress) else "Kiloan"
        tambahan = (
            pesanan.layanan.biaya_tambahan
            if isinstance(pesanan.layanan, LayananExpress)
            else 0.0
        )
        try:
            with self.__connect() as conn:
                conn.execute(
                    """
                    INSERT INTO pesanan (
                        id, id_pelanggan, jenis_layanan, nama_layanan,
                        harga_layanan, biaya_tambahan, berat, total, status
                    ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
                    """,
                    (
                        pesanan.id,
                        pesanan.pelanggan.id,
                        jenis,
                        pesanan.layanan.nama,
                        pesanan.layanan.harga,
                        tambahan,
                        pesanan.berat,
                        pesanan.total,
                        pesanan.status,
                    ),
                )
        except sqlite3.IntegrityError:
            raise ValueError(f"Pesanan dengan ID {pesanan.id} sudah ada.")

    def cari(self, id_pesanan: int) -> Pesanan:
        with self.__connect() as conn:
            row = conn.execute(
                "SELECT * FROM pesanan WHERE id = ?",
                (id_pesanan,),
            ).fetchone()
        if not row:
            raise ValueError(f"Pesanan dengan ID {id_pesanan} tidak ditemukan.")
        return self.__row_to_pesanan(row)

    def cari_by_pelanggan(self, id_pelanggan: int) -> list[Pesanan]:
        with self.__connect() as conn:
            rows = conn.execute(
                "SELECT * FROM pesanan WHERE id_pelanggan = ? ORDER BY id ASC",
                (id_pelanggan,),
            ).fetchall()
        return [self.__row_to_pesanan(r) for r in rows]

    def semua(self) -> list[Pesanan]:
        with self.__connect() as conn:
            rows = conn.execute("SELECT * FROM pesanan ORDER BY id ASC").fetchall()
        return [self.__row_to_pesanan(r) for r in rows]

    def ubah(self, pesanan: Pesanan):
        with self.__connect() as conn:
            cur = conn.execute(
                """
                UPDATE pesanan
                SET berat = ?, total = ?, status = ?
                WHERE id = ?
                """,
                (pesanan.berat, pesanan.total, pesanan.status, pesanan.id),
            )
            if cur.rowcount == 0:
                raise ValueError(f"Pesanan dengan ID {pesanan.id} tidak ditemukan.")

    def hapus(self, id_pesanan: int):
        with self.__connect() as conn:
            cur = conn.execute(
                "DELETE FROM pesanan WHERE id = ?",
                (id_pesanan,),
            )
            if cur.rowcount == 0:
                raise ValueError(f"Pesanan dengan ID {id_pesanan} tidak ditemukan.")