from pathlib import Path
from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

ROOT = Path(r"D:\FIXMYROAD")
SOURCE = ROOT / "Laporan_Project_FixMyRoad_IMRAD_FINAL_FULL_HASIL_TESTING_LENGKAP.docx"
OUTPUT = ROOT / "Laporan_Project_FixMyRoad_CHECKLIST_SCREENSHOT_LENGKAP.docx"

doc = Document(SOURCE)
anchor = next(p for p in doc.paragraphs if p.text.strip() == "3.6 Metode dan Cakupan Pengujian")

def insert_before(obj):
    anchor._p.addprevious(obj._element)

def add_p(text="", bold=False, size=9, color=None, align=WD_ALIGN_PARAGRAPH.JUSTIFY, before=0, after=5):
    p = doc.add_paragraph()
    p.alignment = align
    p.paragraph_format.space_before = Pt(before)
    p.paragraph_format.space_after = Pt(after)
    r = p.add_run(text)
    r.bold = bold
    r.font.size = Pt(size)
    if color:
        r.font.color.rgb = RGBColor(*color)
    insert_before(p)
    return p

def shade(cell, fill):
    tc_pr = cell._tc.get_or_add_tcPr()
    shd = tc_pr.find(qn('w:shd'))
    if shd is None:
        shd = OxmlElement('w:shd')
        tc_pr.append(shd)
    shd.set(qn('w:fill'), fill)

def margins(cell, value=70):
    tc_pr = cell._tc.get_or_add_tcPr()
    tc_mar = tc_pr.first_child_found_in('w:tcMar')
    if tc_mar is None:
        tc_mar = OxmlElement('w:tcMar')
        tc_pr.append(tc_mar)
    for side in ('top', 'start', 'bottom', 'end'):
        node = OxmlElement(f'w:{side}')
        node.set(qn('w:w'), str(value))
        node.set(qn('w:type'), 'dxa')
        tc_mar.append(node)

def repeat_header(row):
    tr_pr = row._tr.get_or_add_trPr()
    node = OxmlElement('w:tblHeader')
    node.set(qn('w:val'), 'true')
    tr_pr.append(node)

items = [
    ("G1", "Semua", "Halaman login", "LENGKAP", "Sudah ada: input email, password, tab Login/Daftar, dan tombol Login."),
    ("G7", "Masyarakat", "Form registrasi akun", "PERLU SCREENSHOT", "Buka tab Daftar; tampilkan nama, email, password, dan tombol Daftar akun."),
    ("G8", "Masyarakat", "Registrasi berhasil dan kembali ke Login", "PERLU SCREENSHOT", "Daftarkan akun demo; tangkap pesan akun berhasil dibuat dan tab Login aktif."),
    ("G9", "Semua", "Validasi login atau email/password salah", "PERLU SCREENSHOT", "Masukkan kredensial salah dan tangkap toast Email atau password salah."),
    ("G2", "Masyarakat", "Dashboard dan statistik laporan sendiri", "LENGKAP", "Sudah ada: identitas role, menu masyarakat, hero, dan kartu statistik."),
    ("G10", "Masyarakat", "Daftar laporan dan filter status", "PERLU SCREENSHOT", "Scroll ke Laporan saya; tampilkan tombol Semua, Menunggu, Proses, Selesai dan hasil filter."),
    ("G11", "Masyarakat/Admin/Petugas", "Detail laporan, foto, status, dan timeline", "PERLU SCREENSHOT", "Pilih satu laporan; tampilkan foto bukti, alamat, petugas, tingkat kerusakan, status pill, dan seluruh riwayat."),
    ("G12", "Masyarakat", "Filter tanpa hasil", "PERLU SCREENSHOT", "Pilih status yang kosong hingga pesan Tidak ada laporan terlihat."),
    ("G3", "Masyarakat", "Form laporan bagian atas", "LENGKAP SEBAGIAN", "Sudah ada judul, severity, alamat, tombol kamera/galeri, deskripsi, dan awal peta."),
    ("G13", "Masyarakat", "Kamera langsung", "PERLU SCREENSHOT", "Klik Ambil foto langsung; tampilkan preview kamera serta tombol Gunakan foto dan Tutup kamera."),
    ("G14", "Masyarakat", "Galeri dan pratinjau foto", "PERLU SCREENSHOT", "Pilih foto dari galeri; tampilkan preview, sumber foto, dan tombol Ganti foto."),
    ("G15", "Masyarakat", "Lokasi GPS dan tombol form", "PERLU SCREENSHOT", "Tangkap bagian bawah form: peta/GPS, koordinat, Kirim laporan, dan Bersihkan."),
    ("G16", "Masyarakat", "Validasi foto wajib/kamera gagal", "PERLU SCREENSHOT", "Kirim tanpa foto atau tolak izin kamera; tampilkan pesan kesalahan di bawah area foto."),
    ("G17", "Masyarakat", "Laporan berhasil dikirim", "PERLU SCREENSHOT", "Kirim data valid; tampilkan alert sukses, nomor FMR, dan status awal Menunggu Verifikasi."),
    ("G4", "Admin", "Dashboard admin", "LENGKAP", "Sudah ada: seluruh statistik, identitas admin, dan menu khusus admin."),
    ("G18", "Admin", "Verifikasi laporan", "PERLU SCREENSHOT", "Buka menu Admin; tampilkan kartu laporan beserta tombol Terima, Tugaskan, dan Tolak."),
    ("G19", "Admin", "Hasil aksi Terima/Tolak", "PERLU SCREENSHOT", "Klik salah satu aksi pada data uji dan tangkap perubahan status pill serta toast."),
    ("G20", "Admin", "Penugasan ke Tim Lapangan A", "PERLU SCREENSHOT", "Klik Tugaskan dan tampilkan laporan berstatus Ditugaskan kepada Tim Lapangan A."),
    ("G5", "Admin", "Data master", "LENGKAP", "Sudah ada: user role, petugas, kategori kerusakan, dan wilayah layanan."),
    ("G21", "Admin/Petugas", "Board transaksi lima tahap", "PERLU SCREENSHOT", "Buka Transaksi; tampilkan lane Menunggu Verifikasi, Diterima, Ditugaskan, Dalam Perbaikan, dan Selesai."),
    ("G22", "Admin", "Rekap laporan dan grafik", "PERLU SCREENSHOT", "Buka menu Laporan; tampilkan komposisi status dan prioritas Ringan/Sedang/Berat."),
    ("G23", "Admin", "Cetak laporan", "PERLU SCREENSHOT", "Klik Cetak laporan; tangkap print preview atau tampilan dokumen siap cetak."),
    ("G6", "Petugas", "Dashboard petugas", "LENGKAP", "Sudah ada: identitas Tim Lapangan A, menu petugas, dan statistik tugas sendiri."),
    ("G24", "Petugas", "Daftar tugas dan aksi progres", "PERLU SCREENSHOT", "Buka Petugas; tampilkan detail tugas, status, Mulai perbaikan, dan Selesai."),
    ("G25", "Petugas", "Status Dalam Perbaikan", "PERLU SCREENSHOT", "Klik Mulai perbaikan dan tangkap status berubah menjadi Dalam Perbaikan beserta toast."),
    ("G26", "Petugas", "Status Selesai", "PERLU SCREENSHOT", "Klik Selesai dan tangkap status Selesai serta perubahan statistik."),
    ("G27", "Petugas", "Keadaan belum ada tugas", "PERLU SCREENSHOT", "Gunakan petugas tanpa penugasan; tampilkan pesan Belum ada tugas."),
    ("G28", "Semua", "Logout", "PERLU SCREENSHOT", "Klik Logout; tangkap aplikasi kembali ke halaman login dan toast berhasil logout."),
    ("G29", "Semua", "Mode backend tidak aktif", "PERLU SCREENSHOT", "Jika aman untuk demo, hentikan backend; tangkap toast penggunaan data lokal sementara."),
    ("G30", "Semua", "Tampilan responsif perangkat kecil", "PERLU SCREENSHOT", "Gunakan mode mobile browser; tampilkan login dan satu dashboard tanpa potongan/overlap."),
]

add_p("3.5.1 Checklist Kelengkapan Screenshot Seluruh Fitur Aplikasi", bold=True, size=11, color=(20, 83, 45), align=WD_ALIGN_PARAGRAPH.LEFT, before=8, after=5)
add_p(
    "Checklist ini disusun dari seluruh komponen dan aksi yang benar-benar tersedia pada aplikasi FixMyRoad. Baris berstatus PERLU SCREENSHOT adalah penanda bagian yang harus dilengkapi. Kode G7-G30 merupakan nomor gambar usulan setelah enam screenshot yang sudah ada. Satu screenshot boleh membuktikan beberapa tombol sekaligus selama seluruh elemen dan hasil aksinya terbaca.",
    bold=True,
    color=(153, 27, 27),
)

table = doc.add_table(rows=1, cols=5)
table.alignment = WD_TABLE_ALIGNMENT.CENTER
table.autofit = False
headers = ["Kode", "Role/Menu", "Fitur yang Dibuktikan", "Status", "Screenshot yang Harus Diambil"]
widths = [0.48, 0.78, 1.35, 0.92, 2.65]
repeat_header(table.rows[0])
for i, (header, width) in enumerate(zip(headers, widths)):
    cell = table.rows[0].cells[i]
    cell.width = Inches(width)
    cell.text = header
    shade(cell, "14532D")
    margins(cell)
    for run in cell.paragraphs[0].runs:
        run.bold = True
        run.font.color.rgb = RGBColor(255, 255, 255)
        run.font.size = Pt(7)
    cell.paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER

for index, row_data in enumerate(items, start=1):
    cells = table.add_row().cells
    for ci, (value, width) in enumerate(zip(row_data, widths)):
        cell = cells[ci]
        cell.width = Inches(width)
        cell.text = value
        margins(cell)
        cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
        if row_data[3] == "PERLU SCREENSHOT":
            shade(cell, "FEE2E2")
        elif row_data[3] == "LENGKAP SEBAGIAN":
            shade(cell, "FEF3C7")
        elif index % 2 == 0:
            shade(cell, "F0FDF4")
        for p in cell.paragraphs:
            p.paragraph_format.space_before = Pt(0)
            p.paragraph_format.space_after = Pt(0)
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER if ci in (0, 1, 3) else WD_ALIGN_PARAGRAPH.LEFT
            for run in p.runs:
                run.font.name = "Arial"
                run.font.size = Pt(6.8)
                if ci == 3:
                    run.bold = True
                    run.font.color.rgb = RGBColor(185, 28, 28) if "PERLU" in value else RGBColor(21, 128, 61)

insert_before(table)
add_p(
    "Prioritas pengambilan screenshot: (1) registrasi; (2) daftar/filter/detail laporan; (3) kamera, galeri, validasi, dan sukses kirim; (4) verifikasi serta penugasan admin; (5) transaksi; (6) rekap dan cetak; (7) tugas serta perubahan status petugas; kemudian state logout, fallback backend, dan tampilan mobile.",
    bold=True,
    size=8.5,
    color=(153, 27, 27),
    before=5,
    after=8,
)

doc.save(OUTPUT)
print(OUTPUT)
print(f"items={len(items)} complete={sum('LENGKAP' in row[3] for row in items)} missing={sum(row[3] == 'PERLU SCREENSHOT' for row in items)}")
