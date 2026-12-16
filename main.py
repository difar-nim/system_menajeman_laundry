from flask import Flask, request, redirect, url_for, flash
from models.pelanggan import Pelanggan
from models.repository import PelangganRepository, PesananRepository
from views.laundry_view import WebView
from controllers.laundry_controller import LaundryController

app = Flask(__name__)
app.secret_key = "kunci_rahasia_laundry_mvc"

db_file = "laundry.db"
pelanggan_repo = PelangganRepository(db_file)
pesanan_repo = PesananRepository(pelanggan_repo, db_file)
view = WebView("index.html")
controller = LaundryController(pelanggan_repo, pesanan_repo, view)

if not pelanggan_repo.semua():
    pelanggan_repo.tambah(Pelanggan(1, "Budi Santoso", "081234567890"))
    pelanggan_repo.tambah(Pelanggan(2, "Siti Aminah", "082298765432"))


@app.route("/", methods=["GET"])
def index():
    return controller.halaman_utama()


@app.route("/pelanggan/tambah", methods=["POST"])
def tambah_pelanggan():
    pesan, kategori = controller.tambah_pelanggan(request.form)
    flash(pesan, kategori)
    return redirect(url_for("index"))


@app.route("/pelanggan/ubah", methods=["POST"])
def ubah_pelanggan():
    pesan, kategori = controller.ubah_pelanggan(request.form)
    flash(pesan, kategori)
    return redirect(url_for("index"))


@app.route("/pelanggan/hapus/<int:id_pel>", methods=["POST"])
def hapus_pelanggan(id_pel):
    pesan, kategori = controller.hapus_pelanggan(id_pel)
    flash(pesan, kategori)
    return redirect(url_for("index"))


@app.route("/pesanan/buat", methods=["POST"])
def buat_pesanan():
    pesan, kategori = controller.buat_pesanan(request.form)
    flash(pesan, kategori)
    return redirect(url_for("index"))


@app.route("/pesanan/cari", methods=["GET"])
def cari_pesanan():
    try:
        hasil, info = controller.cari_pesanan(request.args)
        if hasil is None:
            return redirect(url_for("index"))
        flash(info, "info")
        return controller.halaman_utama(hasil_cari=hasil)
    except ValueError as e:
        flash(f"Pencarian gagal: {e}", "danger")
        return redirect(url_for("index"))


@app.route("/pesanan/ubah-berat", methods=["POST"])
def ubah_pesanan():
    pesan, kategori = controller.ubah_pesanan(request.form)
    flash(pesan, kategori)
    return redirect(url_for("index"))


@app.route("/pesanan/ubah-status", methods=["POST"])
def ubah_status_pesanan():
    pesan, kategori = controller.ubah_status_pesanan(request.form)
    flash(pesan, kategori)
    return redirect(url_for("index"))


@app.route("/pesanan/hapus/<int:id_pes>", methods=["POST"])
def hapus_pesanan(id_pes):
    pesan, kategori = controller.hapus_pesanan(id_pes)
    flash(pesan, kategori)
    return redirect(url_for("index"))


if __name__ == "__main__":
    app.run(debug=True)