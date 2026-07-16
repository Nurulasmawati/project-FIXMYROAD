from copy import deepcopy
from pathlib import Path
from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_CELL_VERTICAL_ALIGNMENT
from docx.shared import Pt
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / '.codex-report' / 'template.docx'
OUT = ROOT / 'Laporan_Project_FixMyRoad_IMRAD.docx'
d = Document(SRC)

def set_text(p, text, bold=None, italic=None, size=None):
    for r in list(p.runs):
        p._element.remove(r._element)
    r = p.add_run(text)
    if bold is not None: r.bold = bold
    if italic is not None: r.italic = italic
    if size: r.font.size = Pt(size)
    return p

texts = {
0: 'LAPORAN PROYEK / ARTIKEL JURNAL FORMAT IMRAD',
1: '(Studi Kasus: Pengembangan Aplikasi Pelaporan Jalan Rusak Berbasis Web dengan Node.js dan Vue.js)',
3: 'RANCANG BANGUN APLIKASI PELAPORAN JALAN RUSAK BERBASIS WEB MENGGUNAKAN NODE.JS DAN VUE.JS (FIXMYROAD)',
4: '(Design and Development of a Web-Based Road Damage Reporting Application Using Node.js and Vue.js: FixMyRoad)',
5: 'Identitas Penulis',
6: '[NAMA PENULIS / MAHASISWA]¹, [NAMA PEMBIMBING / CO-AUTHOR]²',
7: '¹[PROGRAM STUDI], [NAMA INSTITUSI], Indonesia — email: [EMAIL PENULIS]',
8: '²[PROGRAM STUDI PEMBIMBING], [NAMA INSTITUSI], Indonesia — email: [EMAIL PEMBIMBING]',
10: 'Abstrak',
11: ('Pelaporan kerusakan jalan memerlukan alur informasi yang cepat, terstruktur, dan dapat dipantau oleh masyarakat maupun petugas. Proyek ini bertujuan merancang dan membangun FixMyRoad, aplikasi web berbasis peran untuk mengelola pelaporan jalan rusak dari tahap pengajuan hingga penyelesaian. Pengembangan dilakukan secara iteratif melalui analisis kebutuhan, perancangan alur dan basis data, implementasi antarmuka Vue.js, penyediaan layanan HTTP/REST dengan Node.js, serta pengujian fungsional black box. Sistem membedakan hak akses masyarakat, admin, dan petugas. Masyarakat dapat mendaftar, masuk, membuat laporan disertai lokasi, tingkat kerusakan, deskripsi, dan foto, lalu memantau status. Admin dapat memverifikasi, menolak, dan menugaskan laporan, sedangkan petugas dapat memulai serta menyelesaikan perbaikan. Data pengembangan disimpan pada berkas JSON dan tersedia skema SQLite/MySQL untuk kebutuhan implementasi basis data. Dokumen pengujian proyek mencatat 45 skenario yang mencakup autentikasi, registrasi, pelaporan, kontrol akses, perubahan status, dan antarmuka; seluruh skenario berstatus lulus. Hasil tersebut menunjukkan bahwa fungsi utama FixMyRoad telah sesuai dengan kebutuhan yang ditetapkan, meskipun pengujian keamanan, performa, dan penerapan produksi masih diperlukan.'),
12: 'Kata Kunci: pelaporan jalan rusak; Vue.js; Node.js; REST API; black box testing',
14: 'Abstract',
15: ('Road-damage reporting requires a fast, structured, and traceable information flow for citizens and field officers. This project aims to design and develop FixMyRoad, a role-based web application that manages road-damage reports from submission to completion. The system was developed iteratively through requirements analysis, workflow and database design, Vue.js interface implementation, Node.js HTTP/REST services, and black-box functional testing. Access is separated into citizen, administrator, and field-officer roles. Citizens can register, sign in, submit a report containing location, severity, description, and photo evidence, and monitor its status. Administrators can verify, reject, and assign reports, while field officers can start and complete repair work. Development data is stored in a JSON file, and SQLite/MySQL schemas are available for database implementation. The project test document records 45 scenarios covering authentication, registration, reporting, access control, status transitions, and interface behavior; all scenarios passed. These results indicate that FixMyRoad\'s main functions meet the defined requirements, although security, performance, and production-deployment testing remain necessary.'),
16: 'Keywords: road damage reporting; Vue.js; Node.js; REST API; black-box testing',
17: 'I. PENDAHULUAN',
18: '1.1 Latar Belakang',
19: ('Kerusakan jalan dapat mengganggu mobilitas, meningkatkan risiko kecelakaan, dan menurunkan kualitas pelayanan publik. Proses pelaporan yang tidak terpusat membuat informasi lokasi, tingkat kerusakan, bukti foto, dan perkembangan penanganan sulit ditelusuri. Aplikasi web dapat menghubungkan masyarakat, administrator, dan petugas lapangan melalui satu alur data yang konsisten.'),
20: ('FixMyRoad dikembangkan sebagai aplikasi pelaporan jalan rusak berbasis peran. Kode proyek menunjukkan pemisahan fitur autentikasi, dashboard, formulir laporan, verifikasi admin, tugas petugas, data master, transaksi, dan rekap. Antarmuka menggunakan Vue.js dengan pola komponen, sedangkan server utama menggunakan modul HTTP bawaan Node.js dan menyediakan endpoint JSON.'),
21: ('Solusi ini dirancang agar masyarakat dapat mengirim dan memantau laporan, admin dapat melakukan verifikasi serta penugasan, dan petugas dapat memperbarui progres pekerjaan. Status laporan membentuk alur Menunggu Verifikasi, Diterima atau Ditolak, Ditugaskan, Dalam Perbaikan, dan Selesai.'),
22: '1.2 Rumusan Masalah',
23: 'Bagaimana merancang aplikasi web pelaporan jalan rusak yang membedakan akses masyarakat, admin, dan petugas?',
24: 'Bagaimana hasil pengujian fungsional fitur utama FixMyRoad berdasarkan metode black box testing?',
25: '1.3 Tujuan Penelitian',
26: 'Merancang dan membangun FixMyRoad sebagai aplikasi web pelaporan jalan rusak berbasis peran menggunakan Vue.js dan Node.js.',
27: 'Mengevaluasi kesesuaian fungsi autentikasi, pelaporan, kontrol akses, dan perubahan status melalui black box testing.',
28: '1.4 Tinjauan Pustaka / Landasan Teknologi',
29: ('Vue.js digunakan untuk membangun antarmuka secara deklaratif dan berbasis komponen. Karakter tersebut sesuai dengan struktur frontend FixMyRoad yang memisahkan tampilan autentikasi, dashboard, laporan, admin, petugas, data master, transaksi, dan rekap ke dalam modul fitur.'),
30: ('Pada sisi server, modul HTTP Node.js digunakan untuk menerima permintaan API dan menyajikan aset statis. Komunikasi frontend-backend menggunakan Fetch API dan payload JSON. Untuk penyimpanan terstruktur, proyek menyediakan skema SQLite yang terdiri atas tabel users, reports, dan status_histories, serta skrip MySQL untuk phpMyAdmin.'),
31: ('Kebaruan praktis proyek terletak pada integrasi alur pelaporan publik dan penanganan internal dalam satu aplikasi ringan yang dapat dijalankan tanpa proses pemasangan dependensi backend tambahan. Aplikasi juga memiliki fallback localStorage ketika backend tidak tersedia, sehingga demonstrasi frontend tetap dapat dilakukan.'),
32: 'II. METODE PENELITIAN',
33: '2.1 Jenis Penelitian dan Objek Penelitian',
34: ('Kegiatan ini merupakan penelitian rancang bangun dengan objek berupa proses pelaporan dan penanganan kerusakan jalan. Unit pengguna terdiri atas masyarakat sebagai pelapor, admin sebagai verifikator dan pemberi tugas, serta petugas sebagai pelaksana penanganan.'),
35: '2.2 Metode Pengembangan Sistem',
36: ('Pengembangan dilakukan secara iteratif dengan tiga kelompok kegiatan utama agar kebutuhan dan hasil implementasi dapat diperiksa pada setiap tahap:'),
37: 'Perencanaan kebutuhan: mengidentifikasi aktor, batas akses, data laporan, alur status, kebutuhan rekap, dan validasi input.',
38: 'Perancangan: menyusun alur sistem dan DFD, struktur komponen frontend, endpoint API, serta skema users, reports, dan status_histories.',
39: 'Implementasi dan evaluasi: membangun komponen Vue.js, server Node.js, penyimpanan data, lalu menjalankan pengujian backend/API dan inspeksi komponen frontend.',
40: '2.3 Arsitektur dan Perangkat Sistem',
41: ('Browser memuat frontend Vue.js dari server yang sama. Modul api.js mengirim permintaan ke /api menggunakan Fetch API. Server Node.js mengarahkan permintaan ke route autentikasi, pengguna, dan laporan, lalu mengembalikan respons JSON. Penyimpanan runtime Node menggunakan berkas JSON; proyek juga menyediakan SQLite dan skrip MySQL sebagai alternatif implementasi basis data.'),
42: '2.4 Teknik Pengujian Sistem',
43: ('Pengujian menggunakan pendekatan black box dengan membandingkan aksi/data uji, hasil yang diharapkan, dan hasil aktual. Cakupan meliputi login, registrasi, pemfilteran laporan sesuai peran, pembuatan laporan, transisi status, validasi API, pembatasan menu, rekap, cetak, dan notifikasi. Status Lulus diberikan apabila hasil aktual sesuai dengan hasil yang diharapkan.'),
44: 'III. HASIL DAN PEMBAHASAN',
45: '3.1 Hasil Analisis dan Perancangan',
46: ('Hasil analisis menghasilkan tiga aktor dan enam kelompok fungsi: autentikasi/registrasi, dashboard, pelaporan masyarakat, verifikasi dan penugasan admin, pemutakhiran pekerjaan petugas, serta data master/transaksi/rekap. Struktur kode frontend memisahkan setiap kelompok fungsi ke folder features dan menggunakan komponen bersama untuk status serta notifikasi. Alur dan DFD proyek disimpan dalam berkas diagram Draw.io.'),
47: '3.2 Hasil Implementasi Sistem',
48: ('Implementasi menghasilkan aplikasi responsif dengan navigasi yang berubah sesuai peran. Dashboard menghitung total, laporan menunggu, laporan dalam proses, dan laporan selesai. Form laporan mengumpulkan judul, alamat, tingkat kerusakan, deskripsi, dan bukti foto. Admin dapat menerima, menolak, atau menugaskan laporan; petugas dapat memulai perbaikan dan menandai pekerjaan selesai. Setiap perubahan status menambahkan catatan riwayat.'),
49: '3.3 Hasil Pengujian Black Box Testing',
50: 'Ringkasan skenario representatif ditampilkan pada Tabel 2. Dokumen pengujian lengkap mencatat 45 dari 45 skenario berstatus Lulus dan tidak ada skenario Gagal.',
51: ('Hasil tersebut memberikan tingkat keberhasilan fungsional 100% pada cakupan uji yang didokumentasikan. Angka ini menyatakan kesesuaian terhadap skenario yang diuji, bukan jaminan bahwa sistem bebas dari seluruh cacat atau siap digunakan pada lingkungan produksi.'),
52: '3.4 Pembahasan',
53: ('Pemisahan akses berbasis peran membuat alur kerja mudah dipahami: masyarakat berfokus pada pengajuan dan pemantauan, admin pada verifikasi dan penugasan, sedangkan petugas pada penyelesaian pekerjaan. Arsitektur komponen Vue.js mendukung pemisahan tanggung jawab tampilan. Penggunaan REST API dan JSON menyederhanakan komunikasi data, sedangkan fallback penyimpanan lokal membantu demonstrasi ketika backend belum aktif.'),
54: ('Keterbatasan proyek meliputi belum adanya bukti uji beban, audit keamanan, pengujian lintas peramban/perangkat yang terdokumentasi, integrasi peta/GPS, notifikasi eksternal, serta penerapan autentikasi produksi seperti hashing kata sandi dan token sesi yang kuat. Penggunaan data JSON cocok untuk prototipe, tetapi implementasi multi-pengguna sebaiknya memakai basis data transaksional dan kontrol konkurensi.'),
55: 'IV. KESIMPULAN DAN SARAN',
56: ('FixMyRoad berhasil dibangun sebagai aplikasi web pelaporan jalan rusak berbasis peran menggunakan Vue.js dan Node.js. Sistem mendukung pengajuan laporan oleh masyarakat, verifikasi dan penugasan oleh admin, pembaruan pekerjaan oleh petugas, pemantauan riwayat status, serta rekap laporan. Berdasarkan dokumen pengujian, seluruh 45 skenario fungsional yang dicatat berstatus Lulus.'),
57: ('Pengembangan berikutnya disarankan menambahkan peta dan koordinat GPS, kompresi serta penyimpanan foto yang aman, notifikasi WhatsApp/email, autentikasi dan otorisasi produksi, migrasi penuh ke SQLite/MySQL, audit keamanan, uji beban, uji kegunaan, dan deployment HTTPS dengan pencadangan data.'),
58: 'DAFTAR PUSTAKA',
59: 'FixMyRoad. (2026). README dan dokumentasi struktur proyek FixMyRoad [Dokumentasi proyek internal].',
60: 'FixMyRoad. (2026). Dokumen pengujian Black Box Testing FixMyRoad: Semua fitur lulus [Dokumentasi proyek internal].',
61: 'Mozilla Developer Network. (2026). Fetch API. https://developer.mozilla.org/en-US/docs/Web/API/Fetch_API',
62: 'Node.js. (2026). HTTP API documentation. https://nodejs.org/dist/latest/docs/api/http.html',
63: 'SQLite Consortium. (2026). SQLite documentation. https://sqlite.org/docs.html',
64: 'Vue.js. (2026). Introduction: The progressive JavaScript framework. https://vuejs.org/guide/introduction',
}

for i,p in enumerate(d.paragraphs):
    if i in texts:
        set_text(p, texts[i])
    elif i >= 65:
        set_text(p, '')

# Restore explicit title formatting and alignment.
for i in (0,1,3,4):
    d.paragraphs[i].alignment = WD_ALIGN_PARAGRAPH.CENTER
set_text(d.paragraphs[0], texts[0], bold=True, size=10)
set_text(d.paragraphs[1], texts[1], italic=True, size=10)
set_text(d.paragraphs[3], texts[3], bold=True, size=13)
set_text(d.paragraphs[4], texts[4], italic=True, size=10)

# Remove all instructional callout tables, retaining the technology and test tables.
for ti,t in reversed(list(enumerate(d.tables))):
    if ti not in (11,15):
        t._element.getparent().remove(t._element)

# Technology table (first retained table).
t = d.tables[0]
rows = [
['Komponen','Teknologi','Fungsi dalam Sistem'],
['Frontend','Vue.js 3 (CDN), HTML5, CSS3','Antarmuka berbasis komponen, navigasi per peran, formulir, dashboard, dan rekap.'],
['Komunikasi data','Fetch API, JSON','Mengirim permintaan dari browser ke endpoint /api dan memproses respons.'],
['Backend','Node.js, modul HTTP bawaan','Menyajikan aset statis serta route autentikasi, pengguna, dan laporan.'],
['Penyimpanan','JSON; skema SQLite dan MySQL','Menyimpan akun, laporan, status, riwayat, dan data master.'],
['Alat bantu','Visual Studio Code, Draw.io, browser','Pengembangan kode, perancangan alur/DFD, dan pengujian antarmuka.'],
]
while len(t.rows) < len(rows): t.add_row()
for ri,row in enumerate(rows):
    for ci,val in enumerate(row):
        t.cell(ri,ci).text = val
        t.cell(ri,ci).vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER

# Test summary table (second retained table), compact representative coverage.
t = d.tables[1]
test_rows = [
['No','Skenario Pengujian','Hasil yang Diharapkan','Hasil Aktual','Status'],
['1','Login akun valid untuk tiga peran','Masuk dengan role yang sesuai','Sesuai role','Lulus'],
['2','Password salah / email tidak terdaftar','Permintaan ditolak 401','Ditolak 401','Lulus'],
['3','Registrasi masyarakat baru','Akun dibuat (HTTP 201)','HTTP 201','Lulus'],
['4','Registrasi email duplikat / role tidak sah','Permintaan ditolak','Ditolak 409/422','Lulus'],
['5','Masyarakat membuat laporan lengkap','Status Menunggu Verifikasi','Sesuai','Lulus'],
['6','Admin menerima, menolak, dan menugaskan','Status dan petugas diperbarui','Sesuai','Lulus'],
['7','Petugas memulai dan menyelesaikan perbaikan','Status berubah hingga Selesai','Sesuai','Lulus'],
['8','Akses menu berdasarkan role','Menu hanya sesuai hak akses','Sesuai','Lulus'],
['9','Rekap, cetak, transaksi, dan toast','Fitur pendukung tersedia','Sesuai','Lulus'],
['10','Rekap seluruh dokumen uji','45 skenario lulus; 0 gagal','45 lulus; 0 gagal','Lulus'],
]
# Clear and rebuild rows to exact count, preserving table style.
while len(t.rows) > 1:
    t._element.remove(t.rows[-1]._tr)
while len(t.rows) < len(test_rows): t.add_row()
for ri,row in enumerate(test_rows):
    for ci,val in enumerate(row):
        t.cell(ri,ci).text = val
        t.cell(ri,ci).vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER

# Insert screenshot placeholders immediately after implementation prose.
anchor = d.paragraphs[48]._element
figures = [
('Gambar 1. Halaman login dan registrasi','[MASUKKAN SCREENSHOT HALAMAN LOGIN / REGISTRASI DI SINI]'),
('Gambar 2. Dashboard masyarakat','[MASUKKAN SCREENSHOT DASHBOARD MASYARAKAT DI SINI]'),
('Gambar 3. Form pembuatan laporan','[MASUKKAN SCREENSHOT FORM BUAT LAPORAN DI SINI]'),
('Gambar 4. Dashboard dan verifikasi admin','[MASUKKAN SCREENSHOT HALAMAN ADMIN DI SINI]'),
('Gambar 5. Data master dan transaksi','[MASUKKAN SCREENSHOT DATA MASTER / TRANSAKSI DI SINI]'),
('Gambar 6. Halaman tugas petugas','[MASUKKAN SCREENSHOT HALAMAN PETUGAS DI SINI]'),
('Gambar 7. Rekap laporan','[MASUKKAN SCREENSHOT REKAP LAPORAN DI SINI]'),
]
for caption,placeholder in figures:
    p = deepcopy(d.paragraphs[48]._element)
    for child in list(p):
        if child.tag != qn('w:pPr'): p.remove(child)
    pPr = p.find(qn('w:pPr'))
    jc = OxmlElement('w:jc'); jc.set(qn('w:val'),'center'); pPr.append(jc)
    r = OxmlElement('w:r'); rPr=OxmlElement('w:rPr');
    color=OxmlElement('w:color'); color.set(qn('w:val'),'1F4E78'); rPr.append(color)
    bold=OxmlElement('w:b'); rPr.append(bold); r.append(rPr)
    txt=OxmlElement('w:t'); txt.text=placeholder; r.append(txt); p.append(r)
    anchor.addnext(p); anchor=p
    cap = OxmlElement('w:p'); capPr=OxmlElement('w:pPr'); jc2=OxmlElement('w:jc'); jc2.set(qn('w:val'),'center'); capPr.append(jc2); cap.append(capPr)
    cr=OxmlElement('w:r'); crPr=OxmlElement('w:rPr'); ital=OxmlElement('w:i'); crPr.append(ital); cr.append(crPr)
    ct=OxmlElement('w:t'); ct.text=caption; cr.append(ct); cap.append(cr)
    anchor.addnext(cap); anchor=cap

# Mark table headers as repeating and apply basic font size for table readability.
for table in d.tables:
    trPr = table.rows[0]._tr.get_or_add_trPr()
    tblHeader = OxmlElement('w:tblHeader'); tblHeader.set(qn('w:val'),'true'); trPr.append(tblHeader)
    for row in table.rows:
        for cell in row.cells:
            for p in cell.paragraphs:
                for r in p.runs: r.font.size = Pt(9)
    for cell in table.rows[0].cells:
        for r in cell.paragraphs[0].runs: r.bold = True

# Metadata and deferred Word field refresh.
d.core_properties.title = 'Laporan Project FixMyRoad Format IMRAD'
d.core_properties.subject = 'Rancang bangun aplikasi pelaporan jalan rusak berbasis web'
d.core_properties.author = '[NAMA PENULIS]'
settings = d.settings._element
update = settings.find(qn('w:updateFields'))
if update is None:
    update = OxmlElement('w:updateFields'); settings.append(update)
update.set(qn('w:val'),'true')
d.save(OUT)
print(OUT)
