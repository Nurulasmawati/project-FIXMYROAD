from pathlib import Path
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

ROOT = Path(r"D:\FIXMYROAD")
REPORT = ROOT / "Laporan_Project_FixMyRoad_IMRAD_FINAL_FULL_REVISI.docx"
TESTING = ROOT / "Black Box Testing FixMyRoad - Semua Fitur Lulus.docx"
OUTPUT = ROOT / "Laporan_Project_FixMyRoad_IMRAD_FINAL_FULL_HASIL_TESTING_LENGKAP.docx"

doc = Document(REPORT)
test_doc = Document(TESTING)
anchor = next(p for p in doc.paragraphs if p.text.strip() == "3.9 Pembahasan")

# Remove the earlier representative-only table so the complete matrix is not duplicated.
for table in list(doc.tables):
    values = [cell.text.strip() for row in table.rows for cell in row.cells]
    if any(value.startswith('BB-') for value in values):
        table._element.getparent().remove(table._element)
for paragraph in list(doc.paragraphs):
    if paragraph.text.strip().startswith("Tabel di atas menampilkan skenario representatif"):
        paragraph._element.getparent().remove(paragraph._element)

def insert_before(obj):
    anchor._p.addprevious(obj._element)

def add_paragraph(text="", style=None, before=0, after=5, bold=False, size=9, align=WD_ALIGN_PARAGRAPH.JUSTIFY):
    p = doc.add_paragraph(style=style)
    p.paragraph_format.space_before = Pt(before)
    p.paragraph_format.space_after = Pt(after)
    p.alignment = align
    run = p.add_run(text)
    run.bold = bold
    run.font.size = Pt(size)
    insert_before(p)
    return p

def set_repeat_header(row):
    tr_pr = row._tr.get_or_add_trPr()
    tbl_header = OxmlElement('w:tblHeader')
    tbl_header.set(qn('w:val'), 'true')
    tr_pr.append(tbl_header)

def set_cell_margins(cell, top=70, start=70, bottom=70, end=70):
    tc = cell._tc
    tc_pr = tc.get_or_add_tcPr()
    tc_mar = tc_pr.first_child_found_in('w:tcMar')
    if tc_mar is None:
        tc_mar = OxmlElement('w:tcMar')
        tc_pr.append(tc_mar)
    for side, value in [('top', top), ('start', start), ('bottom', bottom), ('end', end)]:
        node = tc_mar.find(qn(f'w:{side}'))
        if node is None:
            node = OxmlElement(f'w:{side}')
            tc_mar.append(node)
        node.set(qn('w:w'), str(value))
        node.set(qn('w:type'), 'dxa')

def shade(cell, fill):
    tc_pr = cell._tc.get_or_add_tcPr()
    shd = tc_pr.find(qn('w:shd'))
    if shd is None:
        shd = OxmlElement('w:shd')
        tc_pr.append(shd)
    shd.set(qn('w:fill'), fill)

def set_width(cell, width_inches):
    cell.width = Inches(width_inches)
    tc_pr = cell._tc.get_or_add_tcPr()
    tc_w = tc_pr.find(qn('w:tcW'))
    if tc_w is None:
        tc_w = OxmlElement('w:tcW')
        tc_pr.append(tc_w)
    tc_w.set(qn('w:w'), str(int(width_inches * 1440)))
    tc_w.set(qn('w:type'), 'dxa')

def copy_test_table(source_table):
    rows = [[cell.text.strip() for cell in row.cells] for row in source_table.rows]
    table = doc.add_table(rows=len(rows), cols=7)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = False
    widths = [0.48, 0.72, 0.65, 1.18, 1.24, 1.24, 0.55]
    for ri, values in enumerate(rows):
        row = table.rows[ri]
        if ri == 0:
            set_repeat_header(row)
        for ci, value in enumerate(values):
            cell = row.cells[ci]
            set_width(cell, widths[ci])
            set_cell_margins(cell)
            cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
            cell.text = value
            if ri == 0:
                shade(cell, '14532D')
            elif ri % 2 == 0:
                shade(cell, 'F0FDF4')
            for p in cell.paragraphs:
                p.paragraph_format.space_before = Pt(0)
                p.paragraph_format.space_after = Pt(0)
                p.paragraph_format.line_spacing = 1.0
                p.alignment = WD_ALIGN_PARAGRAPH.CENTER if ci in (0, 1, 2, 6) else WD_ALIGN_PARAGRAPH.LEFT
                for run in p.runs:
                    run.font.name = 'Arial'
                    run.font.size = Pt(6.5)
                    if ri == 0:
                        run.bold = True
                        run.font.color.rgb = RGBColor(255, 255, 255)
                    elif ci == 6:
                        run.bold = True
                        run.font.color.rgb = RGBColor(21, 128, 61)
    insert_before(table)
    spacer = doc.add_paragraph()
    spacer.paragraph_format.space_after = Pt(4)
    insert_before(spacer)

# Full testing section inserted after the existing representative table and before discussion.
page_break = doc.add_paragraph()
page_break.add_run().add_break(WD_BREAK.PAGE)
insert_before(page_break)
add_paragraph("3.8.1 Hasil Pengujian Black Box Lengkap", style="Heading 2", after=6, bold=True, size=11, align=WD_ALIGN_PARAGRAPH.LEFT)
add_paragraph(
    "Pengujian lengkap terdiri atas 45 skenario yang mencakup autentikasi, registrasi, penyaringan data berdasarkan role, pembuatan dan perubahan status laporan, endpoint API, serta perilaku antarmuka. Seluruh data pada tabel berikut disalin dari dokumen pengujian proyek agar hasil yang dilaporkan dapat ditelusuri sampai ke skenario, keluaran yang diharapkan, keluaran aktual, dan status masing-masing pengujian."
)
add_paragraph(
    "Rekapitulasi: 45 skenario diuji, 45 skenario Lulus, 0 Gagal, dan tingkat keberhasilan fungsional 100% pada cakupan uji yang didokumentasikan. Angka ini tidak mencakup uji keamanan, performa, aksesibilitas, kompatibilitas lintas peramban, maupun usability testing dengan pengguna nyata.",
    bold=True
)

groups = [
    ("A. Autentikasi, Registrasi, dan Keamanan Data Pengguna (BB-001–BB-010)",
     "Kelompok ini memastikan akun masyarakat, admin, dan petugas dapat masuk dengan kredensial yang benar; kredensial yang salah ditolak; registrasi masyarakat berjalan; email duplikat dan role yang tidak diizinkan ditolak; serta endpoint pengguna tidak mengirimkan password.", 2),
    ("B. Penyaringan Dashboard, Akses Data, dan Pembuatan Laporan (BB-011–BB-017)",
     "Kelompok ini memeriksa isolasi data berdasarkan email masyarakat dan nama petugas, akses admin terhadap seluruh laporan, pembuatan laporan baru, serta respons ketika data wajib belum lengkap.", 3),
    ("C. Siklus Status, Penugasan, dan Validasi Endpoint (BB-018–BB-024)",
     "Kelompok ini menguji alur laporan dari diterima, ditugaskan, mulai diperbaiki, selesai, atau ditolak. Pengujian juga memastikan status tidak valid dan ID laporan yang tidak ditemukan menghasilkan respons kesalahan yang tepat.", 4),
    ("D. Antarmuka, Menu Berbasis Role, Komponen, dan Interaksi UI (BB-025–BB-045)",
     "Kelompok ini memeriksa login manual, penyembunyian akun demo, registrasi masyarakat, pembatasan menu setiap role, penomoran menu, filter status, komponen detail, tombol tindakan admin dan petugas, data master, transaksi, rekap, serta tombol cetak.", 5),
]

for title, explanation, table_index in groups:
    add_paragraph(title, bold=True, size=9.5, before=5, after=3, align=WD_ALIGN_PARAGRAPH.LEFT)
    add_paragraph(explanation, after=4)
    copy_test_table(test_doc.tables[table_index])

add_paragraph("3.8.2 Interpretasi Hasil Pengujian", style="Heading 2", before=6, after=5, bold=True, size=11, align=WD_ALIGN_PARAGRAPH.LEFT)
add_paragraph(
    "Hasil autentikasi menunjukkan pemisahan akun berdasarkan role berjalan pada data uji. Registrasi dibatasi untuk masyarakat dan daftar pengguna yang dikirim melalui API tidak memuat password. Meskipun demikian, keberhasilan ini belum membuktikan keamanan produksi karena penyimpanan password masih memerlukan hashing, autentikasi sesi atau token, rate limiting, dan otorisasi server-side."
)
add_paragraph(
    "Pada pengelolaan laporan, penyaringan berdasarkan email pelapor dan nama petugas menghasilkan ruang data yang sesuai dengan role. Admin dapat mengelola keseluruhan laporan, sedangkan masyarakat dan petugas hanya memperoleh data yang terkait dengan identitasnya. Siklus status utama—Diterima, Ditugaskan, Dalam Perbaikan, Selesai, dan Ditolak—memberikan jejak proses yang dapat dipantau."
)
add_paragraph(
    "Pengujian UI mengonfirmasi bahwa menu dan tindakan yang tampil sesuai dengan kewenangan pengguna. Bukti screenshot pada Subbab 3.5 mendukung temuan visual tersebut, sedangkan tabel lengkap di atas menjadi bukti rinci untuk setiap skenario. Dengan demikian, kesimpulan 100% Lulus berlaku khusus terhadap 45 skenario fungsional yang diuji dan tidak boleh ditafsirkan sebagai jaminan bahwa sistem bebas dari seluruh jenis kesalahan."
)

doc.save(OUTPUT)
print(OUTPUT)
