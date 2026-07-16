from pathlib import Path
from docx import Document
from docx.shared import Inches, Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

ROOT = Path(r"D:\FIXMYROAD")
MEDIA = ROOT / ".codex-report" / "report_media"

REPORT_SRC = ROOT / "Laporan_Project_FixMyRoad_IMRAD_FINAL_FULL.docx"
REPORT_OUT = ROOT / "Laporan_Project_FixMyRoad_IMRAD_FINAL_FULL_REVISI.docx"
TEST_SRC = ROOT / "Black Box Testing FixMyRoad - Semua Fitur Lulus.docx"
TEST_OUT = ROOT / "Black Box Testing FixMyRoad - Semua Fitur Lulus_REVISI.docx"

report_replacements = {
    "Gambar 1. Halaman login dan registrasi FixMyRoad":
        "Gambar 1. Halaman login FixMyRoad",
    "Gambar 1 perlu menampilkan input email, kata sandi, tombol masuk, akses registrasi, dan pesan validasi. Gunakan data demo tanpa menampilkan informasi pribadi. Pastikan seluruh bidang terlihat dan ukuran gambar cukup besar untuk dibaca.":
        "Gambar 1 memperlihatkan halaman awal autentikasi dengan input email dan kata sandi serta tombol Login. Tab Login dan Daftar memisahkan proses masuk dari pembuatan akun. Tampilan ini sesuai dengan rancangan autentikasi manual dan skenario pengujian UI BB-025 serta BB-026.",
    "Gambar 2. Dashboard masyarakat dan daftar laporan milik pengguna":
        "Gambar 2. Dashboard masyarakat dan ringkasan laporan pengguna",
    "Gambar 2 perlu memperlihatkan kartu statistik, filter status, daftar laporan, status pill, dan panel detail. Pilih laporan contoh yang memiliki riwayat agar fungsi pemantauan terlihat jelas.":
        "Gambar 2 menunjukkan dashboard setelah masyarakat berhasil login. Identitas pengguna dan role tampil di kanan atas, sedangkan kartu statistik merangkum laporan milik akun yang sedang aktif. Menu yang terlihat hanya Dashboard dan Buat laporan, sesuai pembatasan akses masyarakat pada BB-011, BB-012, dan BB-028.",
    "Gambar 3. Form pembuatan laporan kerusakan jalan":
        "Gambar 3. Form pembuatan laporan kerusakan jalan",
    "Gambar 3 sebaiknya memperlihatkan seluruh input wajib dan area unggah foto. Gunakan contoh alamat yang tidak mengandung data pribadi serta gambar jalan yang aman untuk dipublikasikan.":
        "Gambar 3 memperlihatkan form laporan dengan judul, tingkat kerusakan, alamat, foto bukti, deskripsi, dan lokasi GPS. Form ini mendukung pengumpulan data kerusakan secara terstruktur serta sesuai dengan pengujian pembuatan laporan, validasi field wajib, dan pembentukan identitas laporan.",
    "Gambar 4. Verifikasi, penolakan, dan penugasan laporan oleh admin":
        "Gambar 4. Dashboard admin dan ringkasan laporan masuk",
    "Gambar 4 perlu memperlihatkan daftar laporan menunggu, tombol tindakan, dan pilihan petugas. Jika tindakan terbagi ke beberapa panel, gunakan dua screenshot yang diberi label 4a dan 4b.":
        "Gambar 4 menunjukkan dashboard admin setelah login, dengan 45 laporan masuk, 41 menunggu verifikasi, 2 dalam proses, dan 2 selesai. Menu Admin, Data master, Transaksi, dan Laporan menegaskan perbedaan kewenangan admin. Screenshot ini mendukung skenario login admin dan pembatasan menu; tindakan terima, tolak, dan penugasan dijalankan melalui menu Admin.",
    "Gambar 5. Data master dan lane transaksi laporan":
        "Gambar 5. Data master pengguna, petugas, kategori, dan wilayah layanan",
    "Gambar 6. Tugas petugas dan tindakan pembaruan status":
        "Gambar 6. Dashboard petugas dan ringkasan tugas lapangan",
}

def set_cell_shading(cell, fill):
    tc_pr = cell._tc.get_or_add_tcPr()
    shd = tc_pr.find(qn('w:shd'))
    if shd is None:
        shd = OxmlElement('w:shd')
        tc_pr.append(shd)
    shd.set(qn('w:fill'), fill)

def style_caption(paragraph):
    paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
    paragraph.paragraph_format.space_before = Pt(4)
    paragraph.paragraph_format.space_after = Pt(3)
    for run in paragraph.runs:
        run.bold = True
        run.font.size = Pt(9)

def revise_report():
    doc = Document(REPORT_SRC)
    for p in doc.paragraphs:
        if p.text in report_replacements:
            new_text = report_replacements[p.text]
            p.clear()
            run = p.add_run(new_text)
            if new_text.startswith("Gambar "):
                style_caption(p)
            else:
                p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
                p.paragraph_format.space_after = Pt(6)
                run.font.size = Pt(9)

    # Add missing explanations after figures 5 and 6.
    additions = {
        "Gambar 5. Data master pengguna, petugas, kategori, dan wilayah layanan":
            "Gambar 5 memperlihatkan data referensi yang dipakai sistem, yaitu pengguna berdasarkan role, petugas lapangan dan wilayah kerjanya, kategori kerusakan beserta prioritas, serta wilayah layanan. Pemisahan ini membantu admin menjaga konsistensi data yang digunakan pada proses verifikasi dan penugasan.",
        "Gambar 6. Dashboard petugas dan ringkasan tugas lapangan":
            "Gambar 6 menunjukkan dashboard Tim Lapangan A. Statistik hanya merangkum laporan yang ditugaskan kepada petugas tersebut, sehingga data petugas tidak bercampur dengan tugas tim lain. Menu Petugas dan Transaksi digunakan untuk melihat tugas serta memperbarui status menjadi Dalam Perbaikan atau Selesai, sesuai BB-014, BB-020, dan BB-021.",
    }
    for p in list(doc.paragraphs):
        if p.text in additions:
            new_p = OxmlElement('w:p')
            p._p.addnext(new_p)
            inserted = p._parent.add_paragraph()
            inserted._p.getparent().remove(inserted._p)
            new_p.addnext(inserted._p)
            inserted.add_run(additions[p.text]).font.size = Pt(9)
            inserted.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
            inserted.paragraph_format.space_after = Pt(6)

    # Normalize all screenshot containers to inline images for stable placement.
    image_tables = [table for table in doc.tables if table._tbl.xpath('.//w:drawing') or table._tbl.xpath('.//w:pict')]
    for index, table in enumerate(image_tables, start=1):
        cell = table.cell(0, 0)
        for child in list(cell._tc):
            if child.tag != qn('w:tcPr'):
                cell._tc.remove(child)
        p = cell.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.add_run().add_picture(str(MEDIA / f"image{index}.png"), width=Inches(5.95))
    doc.save(REPORT_OUT)

def insert_before(paragraph, new_paragraph):
    paragraph._p.addprevious(new_paragraph._element)

def revise_testing():
    doc = Document(TEST_SRC)
    conclusion = next(p for p in doc.paragraphs if p.text.startswith("Berdasarkan hasil pengujian"))

    heading = doc.add_paragraph()
    heading.style = doc.styles['Heading 1']
    heading.add_run("Bukti Visual Hasil Pengujian")
    insert_before(conclusion, heading)

    intro = doc.add_paragraph("Screenshot berikut merupakan bukti visual pendukung. Setiap gambar dicocokkan dengan fitur dan skenario pengujian yang relevan; hasil Lulus tetap didasarkan pada keluaran aktual pada tabel pengujian.")
    intro.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    insert_before(conclusion, intro)

    figures = [
        ("image1.png", "Gambar 1. Halaman login FixMyRoad", "Form menyediakan input email dan password manual tanpa menampilkan daftar akun demo. Bukti ini sesuai dengan BB-025 dan BB-026; akun masyarakat, admin, dan petugas diuji pada BB-001 sampai BB-004."),
        ("image2.png", "Gambar 2. Dashboard masyarakat", "Dashboard menampilkan identitas role Masyarakat, menu yang dibatasi, dan statistik laporan milik pengguna aktif. Bukti ini mendukung BB-011, BB-012, BB-013, dan BB-028."),
        ("image3.png", "Gambar 3. Form buat laporan", "Form memuat judul laporan, tingkat kerusakan, alamat, unggah foto, deskripsi, dan lokasi GPS. Tampilan ini mendukung pengujian pembuatan laporan serta validasi input wajib."),
        ("image4.png", "Gambar 4. Dashboard admin", "Dashboard admin memperlihatkan ringkasan seluruh laporan dan menu khusus Admin, Data master, Transaksi, serta Laporan. Bukti ini mendukung login admin, akses menu berbasis role, dan alur pengelolaan laporan pada BB-018 dan BB-019."),
        ("image5.png", "Gambar 5. Data master", "Halaman menampilkan data pengguna, petugas lapangan, kategori kerusakan, dan wilayah layanan. Bukti ini menunjukkan bahwa data referensi tersedia untuk mendukung verifikasi dan penugasan."),
        ("image6.png", "Gambar 6. Dashboard petugas", "Dashboard petugas hanya merangkum tugas Tim Lapangan A dan menyediakan menu Petugas serta Transaksi. Bukti ini mendukung penyaringan tugas BB-014 dan alur pembaruan status BB-020 sampai BB-021."),
    ]

    for filename, caption, explanation in figures:
        holder = doc.add_table(rows=1, cols=1)
        holder.alignment = WD_TABLE_ALIGNMENT.CENTER
        holder.autofit = False
        cell = holder.cell(0, 0)
        cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
        cell.width = Inches(6.2)
        pic_p = cell.paragraphs[0]
        pic_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        pic_p.add_run().add_picture(str(MEDIA / filename), width=Inches(6.0))
        insert_before(conclusion, holder)

        cap = doc.add_paragraph(caption)
        style_caption(cap)
        insert_before(conclusion, cap)

        desc = doc.add_paragraph(explanation)
        desc.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        desc.paragraph_format.space_after = Pt(8)
        insert_before(conclusion, desc)

    doc.save(TEST_OUT)

revise_report()
revise_testing()
print(REPORT_OUT)
print(TEST_OUT)
