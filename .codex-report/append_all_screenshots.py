from pathlib import Path
from PIL import Image
from docx import Document
from docx.shared import Inches, Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

ROOT = Path(r"D:\FIXMYROAD")
SOURCE = ROOT / "Laporan_Project_FixMyRoad_IMRAD_FINAL_FULL_HASIL_TESTING_LENGKAP.docx"
OUTPUT = ROOT / "Laporan_Project_FixMyRoad_IMRAD_FINAL_FULL_HASIL_TESTING_DAN_LAMPIRAN_SCREENSHOT.docx"
SCREEN_DIR = ROOT / ".codex-report" / "all_feature_screenshots"
PREP_DIR = ROOT / ".codex-report" / "appendix_media"
PREP_DIR.mkdir(parents=True, exist_ok=True)

figures = [
    ("01-login.png", "Lampiran Gambar 1. Halaman login FixMyRoad", "Tampilan awal autentikasi menyediakan tab Login dan Daftar, input email, input password, serta tombol Login untuk seluruh role pengguna."),
    ("02-registrasi.png", "Lampiran Gambar 2. Form registrasi masyarakat", "Tab Daftar digunakan untuk membuat akun masyarakat baru melalui nama lengkap, email, dan password minimal enam karakter."),
    ("03-validasi-login.png", "Lampiran Gambar 3. Validasi kredensial login", "Sistem menolak email atau password yang tidak sesuai dan menampilkan pesan kesalahan kepada pengguna."),
    ("04-dashboard-masyarakat.png", "Lampiran Gambar 4. Dashboard masyarakat", "Dashboard masyarakat menampilkan statistik laporan milik pengguna, menu yang dibatasi berdasarkan role, daftar laporan, filter status, serta panel detail dan riwayat."),
    ("05-daftar-filter-detail-laporan.png", "Lampiran Gambar 5. Daftar, filter, dan detail laporan", "Bagian Laporan Saya menyediakan filter Semua, Menunggu, Proses, dan Selesai. Laporan terpilih menampilkan alamat, tingkat kerusakan, status, petugas, dan timeline perubahan."),
    ("06-form-laporan.png", "Lampiran Gambar 6. Form pembuatan laporan", "Form laporan memuat judul, tingkat kerusakan, alamat, foto bukti, deskripsi, lokasi GPS, serta tombol Kirim laporan dan Bersihkan."),
    ("07-validasi-foto-wajib.png", "Lampiran Gambar 7. Validasi foto bukti wajib", "Sistem mencegah pengiriman laporan tanpa foto kondisi jalan dan menampilkan pesan validasi pada area unggah foto."),
    ("08-preview-foto-galeri.png", "Lampiran Gambar 8. Pratinjau foto dari galeri", "Foto yang dipilih dari perangkat ditampilkan sebagai pratinjau. Pengguna dapat memeriksa foto atau menggantinya sebelum mengirim laporan."),
    ("09-respons-kirim-laporan.png", "Lampiran Gambar 9. Hasil pengiriman laporan", "Setelah form dikirim, laporan muncul pada daftar pengguna dengan identitas FMR, foto bukti, status awal, dan riwayat proses."),
    ("10-dashboard-admin.png", "Lampiran Gambar 10. Area kerja admin", "Admin dapat melihat keseluruhan laporan dan mengakses menu Dashboard, Admin, Data master, Transaksi, serta Laporan."),
    ("11-verifikasi-penugasan-admin.png", "Lampiran Gambar 11. Verifikasi dan penugasan oleh admin", "Setiap laporan memiliki status dan tombol Terima, Tugaskan, atau Tolak. Tombol tersebut mengubah status serta penanggung jawab laporan."),
    ("12-data-master.png", "Lampiran Gambar 12. Data master", "Data master menampilkan pengguna berdasarkan role, petugas lapangan, kategori kerusakan, prioritas, wilayah layanan, dan status data referensi."),
    ("13-board-transaksi.png", "Lampiran Gambar 13. Board transaksi laporan", "Board transaksi mengelompokkan laporan ke dalam tahap Menunggu Verifikasi, Diterima, Ditugaskan, Dalam Perbaikan, dan Selesai."),
    ("14-rekap-laporan.png", "Lampiran Gambar 14. Rekap dan statistik laporan", "Menu Laporan menyajikan komposisi status, prioritas berdasarkan tingkat kerusakan, jumlah laporan, dan tombol Cetak laporan."),
    ("15-dashboard-petugas.png", "Lampiran Gambar 15. Dashboard petugas", "Dashboard petugas hanya menampilkan statistik dan laporan yang ditugaskan kepada tim lapangan yang sedang login."),
    ("16-tugas-dan-update-petugas.png", "Lampiran Gambar 16. Tugas dan pembaruan progres petugas", "Menu Petugas menampilkan detail tugas, status pekerjaan, tombol Mulai perbaikan, dan tombol Selesai untuk memperbarui progres."),
    ("17-transaksi-petugas.png", "Lampiran Gambar 17. Monitoring transaksi oleh petugas", "Petugas dapat memantau posisi tugas pada board transaksi dari tahap penugasan sampai pekerjaan dinyatakan selesai."),
]

def prepare_image(source, target):
    image = Image.open(source).convert('RGB')
    width, height = image.size
    # Very tall element screenshots contain repeated records. Keep the top functional area readable.
    if height / width > 1.15:
        crop_height = min(height, int(width * 0.72))
        image = image.crop((0, 0, width, crop_height))
    image.save(target, quality=92)
    return image.size

def keep_with_next(paragraph):
    p_pr = paragraph._p.get_or_add_pPr()
    node = OxmlElement('w:keepNext')
    p_pr.append(node)

doc = Document(SOURCE)
doc.add_page_break()

title = doc.add_paragraph()
title.alignment = WD_ALIGN_PARAGRAPH.CENTER
title.paragraph_format.space_after = Pt(8)
run = title.add_run("LAMPIRAN A\nDOKUMENTASI SELURUH FITUR APLIKASI FIXMYROAD")
run.bold = True
run.font.size = Pt(14)

intro = doc.add_paragraph(
    "Lampiran ini memuat dokumentasi visual seluruh kelompok fitur utama yang tersedia pada aplikasi FixMyRoad. Screenshot diambil dari aplikasi yang dijalankan secara lokal menggunakan akun masyarakat, admin, dan petugas. Data yang terlihat merupakan data demonstrasi untuk kebutuhan dokumentasi dan pengujian."
)
intro.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
intro.paragraph_format.space_after = Pt(10)

for index, (filename, caption_text, explanation) in enumerate(figures):
    if index:
        doc.add_page_break()
    source = SCREEN_DIR / filename
    prepared = PREP_DIR / filename
    width_px, height_px = prepare_image(source, prepared)

    table = doc.add_table(rows=1, cols=1)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = False
    cell = table.cell(0, 0)
    cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
    cell.width = Inches(6.15)
    picture_p = cell.paragraphs[0]
    picture_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    max_width, max_height = 6.0, 6.9
    ratio = width_px / height_px
    if max_width / ratio <= max_height:
        picture_p.add_run().add_picture(str(prepared), width=Inches(max_width))
    else:
        picture_p.add_run().add_picture(str(prepared), height=Inches(max_height))

    caption = doc.add_paragraph()
    caption.alignment = WD_ALIGN_PARAGRAPH.CENTER
    caption.paragraph_format.space_before = Pt(4)
    caption.paragraph_format.space_after = Pt(4)
    caption_run = caption.add_run(caption_text)
    caption_run.bold = True
    caption_run.font.size = Pt(9)
    keep_with_next(caption)

    desc = doc.add_paragraph(explanation)
    desc.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    desc.paragraph_format.space_after = Pt(4)
    for desc_run in desc.runs:
        desc_run.font.size = Pt(9)

doc.save(OUTPUT)
print(OUTPUT)
print(f"appendix_figures={len(figures)}")
