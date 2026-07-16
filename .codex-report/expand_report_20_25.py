from pathlib import Path
from docx import Document
from docx.shared import Pt, Inches, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from docx.enum.section import WD_SECTION
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / 'Laporan_Project_FixMyRoad_IMRAD.docx'
OUT = ROOT / 'Laporan_Project_FixMyRoad_IMRAD_FINAL_FULL.docx'
d = Document(SRC)

# Preserve section/style definitions but rebuild the report body for a controlled long-form layout.
body = d._element.body
sectPr = body.sectPr
for child in list(body):
    if child is not sectPr:
        body.remove(child)

sec = d.sections[0]
sec.page_width, sec.page_height = Cm(21), Cm(29.7)
sec.top_margin = sec.bottom_margin = sec.left_margin = sec.right_margin = Inches(1)
sec.header_distance = Cm(1.25)
sec.footer_distance = Cm(1.25)

styles = d.styles
normal = styles['Normal']
normal.font.name = 'Times New Roman'
normal.font.size = Pt(12)
normal.paragraph_format.space_after = Pt(8)
normal.paragraph_format.line_spacing = 1.75
for sname, size in [('Heading 1',14),('Heading 2',12),('Heading 3',11)]:
    st = styles[sname]
    st.font.name = 'Times New Roman'; st.font.size = Pt(size); st.font.bold = True
    st.font.color.rgb = RGBColor(0,0,0)
    st.paragraph_format.space_before = Pt(8); st.paragraph_format.space_after = Pt(5)

def para(text='', bold=False, italic=False, center=False, indent=True, keep=False):
    p = d.add_paragraph(style='Normal')
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER if center else WD_ALIGN_PARAGRAPH.JUSTIFY
    p.paragraph_format.first_line_indent = None if center or not indent else Cm(1)
    p.paragraph_format.keep_with_next = keep
    r = p.add_run(text); r.bold = bold; r.italic = italic
    r.font.name = 'Times New Roman'; r.font.size = Pt(12)
    if text.startswith('[') and any(k in text for k in ('NAMA','PROGRAM STUDI','EMAIL','ISI ')):
        from docx.enum.text import WD_COLOR_INDEX
        r.font.highlight_color = WD_COLOR_INDEX.YELLOW
    return p

def h(text, level=1):
    p = d.add_paragraph(text, style=f'Heading {level}')
    p.paragraph_format.keep_with_next = True
    return p

def bullet(text):
    p = d.add_paragraph(style='List Paragraph')
    p.paragraph_format.left_indent = Cm(0.75); p.paragraph_format.first_line_indent = Cm(-0.5)
    p.add_run('• ').bold = True; p.add_run(text)
    return p

def new_page():
    # Continuous flow prevents half-empty pages; Word paginates naturally.
    return None

def caption(text):
    p=para(text, italic=True, center=True, indent=False)
    p.paragraph_format.keep_with_next = True
    return p

def placeholder(title, lines=10):
    t=d.add_table(rows=1, cols=1)
    t.alignment=WD_TABLE_ALIGNMENT.CENTER; t.autofit=False
    c=t.cell(0,0); c.width=Cm(15.5); c.vertical_alignment=WD_CELL_VERTICAL_ALIGNMENT.CENTER
    p=c.paragraphs[0]; p.alignment=WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before=Pt(20); p.paragraph_format.space_after=Pt(20)
    r=p.add_run(title+'\n' + ('\n' * lines) + 'Ganti kotak ini dengan screenshot aplikasi.')
    r.bold=True; r.font.color.rgb=RGBColor(31,78,121); r.font.size=Pt(11)
    from docx.enum.text import WD_COLOR_INDEX
    r.font.highlight_color = WD_COLOR_INDEX.YELLOW
    tcPr=c._tc.get_or_add_tcPr(); shd=OxmlElement('w:shd'); shd.set(qn('w:fill'),'EAF2F8'); tcPr.append(shd)
    return t

def table(headers, rows, widths=None, font=8.5):
    t=d.add_table(rows=1, cols=len(headers)); t.style='Normal Table'; t.alignment=WD_TABLE_ALIGNMENT.CENTER
    # Apply explicit borders because the retained template has no built-in Table Grid style.
    tblPr=t._tbl.tblPr
    borders=OxmlElement('w:tblBorders')
    for edge in ('top','left','bottom','right','insideH','insideV'):
        el=OxmlElement(f'w:{edge}'); el.set(qn('w:val'),'single'); el.set(qn('w:sz'),'4'); el.set(qn('w:color'),'808080'); borders.append(el)
    tblPr.append(borders)
    t.autofit=False
    for i,x in enumerate(headers):
        c=t.cell(0,i); c.text=x; c.vertical_alignment=WD_CELL_VERTICAL_ALIGNMENT.CENTER
        for r in c.paragraphs[0].runs: r.bold=True; r.font.size=Pt(font)
        tcPr=c._tc.get_or_add_tcPr(); shd=OxmlElement('w:shd'); shd.set(qn('w:fill'),'D9EAF7'); tcPr.append(shd)
    for row in rows:
        cells=t.add_row().cells
        for i,x in enumerate(row):
            cells[i].text=str(x); cells[i].vertical_alignment=WD_CELL_VERTICAL_ALIGNMENT.CENTER
            for p in cells[i].paragraphs:
                p.paragraph_format.space_after=Pt(1); p.paragraph_format.line_spacing=1
                for r in p.runs: r.font.size=Pt(font)
    if widths:
        for row in t.rows:
            for i,w in enumerate(widths): row.cells[i].width=Cm(w)
    trPr=t.rows[0]._tr.get_or_add_trPr(); rep=OxmlElement('w:tblHeader'); rep.set(qn('w:val'),'true'); trPr.append(rep)
    return t

# PAGE 1 - title and identity
para('LAPORAN PROYEK / ARTIKEL JURNAL FORMAT IMRAD', bold=True, center=True, indent=False)
para('(Studi Kasus: Pengembangan Aplikasi Pelaporan Jalan Rusak Berbasis Web dengan Node.js dan Vue.js)', italic=True, center=True, indent=False)
para('', indent=False)
para('RANCANG BANGUN APLIKASI PELAPORAN JALAN RUSAK BERBASIS WEB MENGGUNAKAN NODE.JS DAN VUE.JS (FIXMYROAD)', bold=True, center=True, indent=False)
para('(Design and Development of a Web-Based Road Damage Reporting Application Using Node.js and Vue.js: FixMyRoad)', italic=True, center=True, indent=False)
h('Identitas Penulis',2)
para('[NAMA PENULIS / MAHASISWA][1], [NAMA PEMBIMBING / CO-AUTHOR][2]', bold=True, center=True, indent=False)
para('[1] [PROGRAM STUDI], [NAMA INSTITUSI], Indonesia - email: [EMAIL PENULIS]', center=True, indent=False)
para('[2] [PROGRAM STUDI PEMBIMBING], [NAMA INSTITUSI], Indonesia - email: [EMAIL PEMBIMBING]', center=True, indent=False)
h('Abstrak',2)
para('Pelaporan kerusakan jalan membutuhkan alur informasi yang cepat, lengkap, dan dapat ditelusuri. Proyek ini bertujuan merancang dan membangun FixMyRoad, aplikasi web berbasis peran yang mengelola laporan kerusakan jalan sejak pengajuan masyarakat sampai penyelesaian oleh petugas. Pengembangan dilaksanakan melalui analisis kebutuhan, perancangan proses dan basis data, implementasi antarmuka Vue.js, penyediaan layanan HTTP/REST dengan Node.js, serta pengujian black box. Sistem membedakan kewenangan masyarakat, admin, dan petugas. Masyarakat dapat mendaftar, masuk, membuat laporan berisi lokasi, tingkat kerusakan, deskripsi, serta foto, kemudian memantau status. Admin memverifikasi, menolak, dan menugaskan laporan, sedangkan petugas memulai serta menyelesaikan perbaikan. Dokumen pengujian mencatat 45 skenario yang meliputi autentikasi, registrasi, pelaporan, kontrol akses, perubahan status, dan fungsi antarmuka; seluruh skenario berstatus lulus. Hasil ini menunjukkan fungsi utama telah sesuai dengan kebutuhan yang ditetapkan. Namun, pengujian keamanan, kinerja, aksesibilitas, dan penggunaan nyata masih diperlukan sebelum penerapan produksi.')
para('Kata Kunci: pelaporan jalan rusak; Vue.js; Node.js; REST API; black box testing', bold=True, indent=False)

# PAGE 2 - abstract and overview
new_page(); h('Abstract',2)
para('Road-damage reporting requires a fast, complete, and traceable information flow. This project designs and develops FixMyRoad, a role-based web application that manages road-damage reports from citizen submission to field completion. Development covered requirements analysis, process and database design, Vue.js interface implementation, Node.js HTTP/REST services, and black-box testing. The system separates citizen, administrator, and field-officer authority. Citizens can register, sign in, create reports containing location, severity, description, and photo evidence, and monitor status. Administrators verify, reject, and assign reports, while field officers start and complete repairs. The project test document contains 45 scenarios covering authentication, registration, reporting, access control, status changes, and interface functions; all scenarios passed. The results indicate that the main functions meet the specified requirements. Nevertheless, security, performance, accessibility, and real-use evaluations are still required before production deployment.')
para('Keywords: road damage reporting; Vue.js; Node.js; REST API; black-box testing', bold=True, indent=False)
h('Ringkasan Proyek',2)
para('FixMyRoad merupakan prototipe layanan digital untuk mempertemukan tiga pihak yang terlibat dalam penanganan kerusakan jalan. Masyarakat berperan sebagai sumber laporan lapangan, admin bertugas memeriksa validitas dan menentukan tindak lanjut, sedangkan petugas lapangan melaksanakan pekerjaan dan memperbarui progres. Seluruh pihak melihat sumber data yang sama sehingga perubahan status dapat dipantau secara konsisten.')
table(['Aktor','Kebutuhan Utama','Keluaran Sistem'],[
['Masyarakat','Mengirim laporan dan memantau perkembangan','Laporan baru, detail, foto, dan riwayat status'],
['Admin','Memverifikasi, menolak, menugaskan, dan merekap','Keputusan verifikasi, petugas tujuan, dan rekap'],
['Petugas','Melihat tugas dan memperbarui pekerjaan','Status Dalam Perbaikan atau Selesai'],
], [3,6,6])
para('Ruang lingkup laporan ini berfokus pada perangkat lunak yang tersedia di repositori proyek. Klaim hasil dibatasi pada fitur yang dapat ditelusuri dalam kode dan dokumen pengujian. Dampak terhadap waktu respons instansi, kepuasan masyarakat, serta kualitas perbaikan fisik belum diukur karena proyek belum melalui uji operasional pada instansi nyata.')

# PAGE 3 - introduction, regulatory background and citations 1-3
new_page(); h('I. PENDAHULUAN',1); h('1.1 Latar Belakang',2)
para('Jalan merupakan prasarana penting bagi pergerakan manusia dan barang. Kerusakan berupa lubang, retak, amblas, atau kerusakan bahu jalan dapat mengurangi kenyamanan, memperlambat perjalanan, dan meningkatkan risiko bagi pengguna. Undang-Undang Republik Indonesia Nomor 2 Tahun 2022 menegaskan pembaruan penyelenggaraan jalan agar sesuai dengan perkembangan kebutuhan hukum dan pelayanan kepada masyarakat (Republik Indonesia, 2022a). Kerangka tersebut menempatkan informasi kondisi jalan sebagai bagian penting dari kegiatan pengelolaan dan pemeliharaan.')
para('Dari sudut pandang pelayanan publik, masyarakat bukan sekadar penerima layanan, tetapi juga sumber informasi lapangan. Undang-Undang Nomor 25 Tahun 2009 mengatur pemenuhan kebutuhan warga atas barang publik, jasa publik, dan pelayanan administratif, sedangkan pelaksanaannya menekankan layanan yang berkualitas, cepat, mudah, terjangkau, dan terukur (Republik Indonesia, 2009). Sistem pelaporan yang memiliki nomor laporan, bukti, status, dan riwayat tindak lanjut membantu menerjemahkan prinsip tersebut ke dalam proses yang dapat diperiksa.')
para('Transformasi proses tersebut sejalan dengan arah Sistem Pemerintahan Berbasis Elektronik. Peraturan Presiden Nomor 95 Tahun 2018 mendorong tata kelola pemerintahan yang efektif, transparan, akuntabel, serta pelayanan publik yang berkualitas melalui pemanfaatan sistem elektronik (Republik Indonesia, 2018). Aplikasi pelaporan jalan rusak dapat menjadi bagian kecil dari ekosistem tersebut karena mengubah komunikasi yang tersebar menjadi data terstruktur dan jejak proses yang dapat dipantau.')
para('Pada proses manual, laporan sering disampaikan lewat percakapan pribadi atau media sosial. Informasi lokasi dapat tidak lengkap, foto tidak terhubung dengan identitas laporan, dan perkembangan penanganan tidak diketahui pelapor. Akibatnya, admin harus mengulang permintaan informasi, petugas kesulitan menentukan prioritas, dan masyarakat tidak memperoleh kepastian apakah laporan telah diterima. FixMyRoad dirancang untuk menutup kesenjangan ini melalui satu alur kerja digital.')

# PAGE 4 - related road reporting studies citations 13-15
new_page(); h('1.1 Latar Belakang (lanjutan)',2)
para('Penelitian terdahulu memperlihatkan bahwa sistem pengaduan kerusakan jalan berbasis digital dapat menyatukan data lokasi dan proses tindak lanjut. Sistem informasi geografis untuk pemetaan dan pengaduan jalan rusak menyediakan antarmuka digital bagi pengguna serta membantu pengelola memetakan informasi jalan (Hermawan et al., 2021). Temuan tersebut mendukung kebutuhan FixMyRoad untuk menempatkan alamat, bukti foto, dan status dalam satu objek laporan, walaupun versi saat ini belum memiliki peta interaktif.')
para('Ferijal (2025) merancang aplikasi pengaduan kerusakan jalan berbasis Android untuk lingkungan pengelola jalan nasional. Kajian itu menunjukkan pentingnya kanal pelaporan yang mudah digunakan masyarakat dan dashboard pengelolaan bagi instansi. Pada konteks FixMyRoad, gagasan tersebut diterapkan dalam bentuk aplikasi web responsif agar dapat diakses dari browser tanpa pemasangan aplikasi khusus.')
para('Habib dan Arfianto (2026) mengembangkan sistem pelaporan kerusakan jalan dan saluran air berbasis web yang menggabungkan GPS serta metode Simple Additive Weighting untuk membantu prioritas perbaikan. Penelitian tersebut menyoroti masalah laporan manual yang tidak lengkap, sulit diverifikasi, dan sulit ditindaklanjuti. FixMyRoad mengambil fokus yang lebih mendasar, yaitu memastikan alur pelaporan, verifikasi, penugasan, pengerjaan, serta penyelesaian berjalan terlebih dahulu sebelum fitur prioritas otomatis ditambahkan.')
para('Cantikasari dan Widarti (2026) mengintegrasikan GIS, kecerdasan buatan, serta gamifikasi untuk klasifikasi dan partisipasi pelapor. Hasil mereka memperlihatkan arah pengembangan yang lebih maju, khususnya pemetaan presisi dan klasifikasi tingkat kerusakan. Dibandingkan penelitian tersebut, FixMyRoad masih berupa fondasi operasional: autentikasi berbasis peran, formulir laporan, riwayat status, pembagian tugas, dan rekap. Posisi ini penting karena kualitas fitur cerdas tetap bergantung pada proses dasar dan kualitas data yang konsisten.')
para('Dengan demikian, kebutuhan utama proyek bukan hanya membuat formulir daring. Sistem harus memastikan siapa yang boleh melihat data, siapa yang boleh mengubah status, bagaimana laporan dipisahkan menurut pemilik atau petugas, bagaimana riwayat dipertahankan, serta bagaimana kegagalan input ditangani. Keseluruhan kebutuhan tersebut membentuk dasar rumusan masalah dan tujuan penelitian.')

# PAGE 5 - technology, security, accessibility, testing citations 4-12
new_page(); h('1.2 Landasan Teknologi dan Kualitas',2)
para('Vue.js dipilih karena mendukung model antarmuka deklaratif dan berbasis komponen, sehingga tampilan dapat dipisahkan menurut tanggung jawab fitur (Vue.js, 2026). Struktur proyek mengikuti gagasan tersebut melalui komponen autentikasi, layout, dashboard, formulir laporan, halaman admin, halaman petugas, data master, transaksi, rekap, status, dan toast. Pemisahan komponen membuat perubahan pada satu fitur tidak harus mengubah seluruh halaman.')
para('Server menggunakan modul HTTP bawaan Node.js. Dokumentasi Node.js menjelaskan bahwa modul HTTP menyediakan antarmuka tingkat rendah untuk membangun server dan klien HTTP (Node.js, 2026). Pendekatan ini membuat backend proyek dapat berjalan tanpa pemasangan paket tambahan. Di sisi browser, Fetch API dipakai untuk mengirim permintaan dan menerima respons melalui objek Request/Response serta Promise (MDN, 2026).')
para('Penyimpanan pengembangan menggunakan berkas JSON, sedangkan repositori menyediakan skema SQLite dan MySQL. SQLite merupakan mesin basis data transaksional yang tertanam, tanpa proses server terpisah, dan sesuai untuk aplikasi kecil atau prototipe yang membutuhkan penyimpanan satu berkas (SQLite Consortium, 2026). Migrasi dari JSON ke basis data penting ketika sistem mulai menangani akses bersamaan, integritas relasi, pencadangan, dan audit data.')
para('Kualitas layanan publik juga bergantung pada keamanan dan aksesibilitas. OWASP ASVS menempatkan autentikasi, manajemen sesi, validasi, serta kontrol akses sebagai kelompok verifikasi penting pada aplikasi web (OWASP Foundation, 2024). WCAG 2.2 mengelompokkan aksesibilitas ke dalam prinsip dapat dipersepsi, dapat dioperasikan, dapat dipahami, dan kokoh (W3C, 2024). FixMyRoad telah memiliki pembatasan menu berbasis peran, tetapi belum dapat diklaim memenuhi ASVS atau WCAG sebelum audit khusus dilakukan.')
para('Pengujian black box memeriksa perilaku yang terlihat melalui input dan output. Wulandari et al. (2022) menerapkan equivalence partitioning pada sistem informasi berbasis web. Triady et al. (2023) menegaskan bahwa pembagian domain input menjadi partisi dapat menghasilkan kasus uji yang mewakili kondisi valid dan tidak valid. Prinsip tersebut menjadi dasar penyusunan skenario autentikasi, registrasi, laporan, status, kontrol akses, dan fitur antarmuka FixMyRoad.')

# PAGE 6 - problem formulation and goals
new_page(); h('1.3 Rumusan Masalah',2)
bullet('Bagaimana merancang aplikasi pelaporan jalan rusak berbasis web yang memisahkan kewenangan masyarakat, admin, dan petugas?')
bullet('Bagaimana merancang alur status agar laporan dapat ditelusuri sejak dibuat, diverifikasi, ditugaskan, dikerjakan, sampai selesai atau ditolak?')
bullet('Bagaimana menghubungkan antarmuka Vue.js dengan layanan Node.js melalui endpoint REST dan respons JSON?')
bullet('Bagaimana menyimpan data pengguna, laporan, bukti foto, petugas, dan riwayat status secara konsisten?')
bullet('Bagaimana hasil pengujian fungsional FixMyRoad berdasarkan skenario black box yang terdokumentasi?')
h('1.4 Tujuan Penelitian',2)
bullet('Menghasilkan aplikasi web pelaporan jalan rusak dengan antarmuka yang menyesuaikan peran pengguna.')
bullet('Menyediakan proses pengajuan, verifikasi, penolakan, penugasan, pengerjaan, penyelesaian, dan riwayat laporan.')
bullet('Menyediakan backend HTTP/REST yang menangani autentikasi, registrasi, daftar pengguna, daftar laporan, pembuatan laporan, dan pembaruan status.')
bullet('Mendokumentasikan struktur data dan alternatif penyimpanan melalui JSON, SQLite, serta MySQL.')
bullet('Mengukur kesesuaian fungsi terhadap skenario black box yang ditetapkan.')
h('1.5 Manfaat Penelitian',2)
para('Bagi masyarakat, sistem memberi kanal pelaporan yang lebih terstruktur dan transparan. Bagi admin, sistem mengurangi pencatatan terpisah dan membantu pemantauan laporan. Bagi petugas, daftar tugas menjadi lebih jelas karena hanya laporan yang ditugaskan kepadanya yang ditampilkan. Bagi pengembang, proyek menyediakan contoh pemisahan frontend, route backend, data, dan komponen bersama dalam aplikasi berukuran kecil.')
h('1.6 Batasan Penelitian',2)
para('Penelitian dibatasi pada fungsi yang tersedia dalam repositori per Juli 2026. Sistem belum mencakup validasi koordinat GPS, integrasi peta, notifikasi eksternal, analisis prioritas otomatis, pengukuran Service Level Agreement, audit keamanan formal, uji beban, uji aksesibilitas, dan deployment produksi. Akun demo dan data seed hanya digunakan untuk pengujian.')

# PAGE 7 - novelty and conceptual framework
new_page(); h('1.7 Posisi dan Kontribusi Proyek',2)
para('Kontribusi utama FixMyRoad adalah menyediakan alur kerja ujung-ke-ujung dalam satu prototipe yang ringan. Sistem tidak berhenti pada pencatatan laporan, tetapi menghubungkan pelapor, pemeriksa, pemberi tugas, dan pelaksana. Setiap aktor memperoleh tampilan yang berbeda dari sumber data yang sama. Konsep ini mengurangi duplikasi proses dan membentuk jejak status yang dapat dikembangkan menjadi audit trail.')
para('Dibandingkan sistem penelitian yang sudah menggunakan GIS, kecerdasan buatan, atau metode prioritas, FixMyRoad memusatkan perhatian pada konsistensi proses dasar. Pendekatan ini memiliki nilai praktis karena organisasi perlu memastikan hak akses, validasi, transisi status, serta kualitas data sebelum menambahkan fitur analitik. Dengan kata lain, proyek berfungsi sebagai minimum viable workflow yang dapat menjadi dasar iterasi berikutnya.')
h('1.8 Kerangka Berpikir',2)
table(['Kondisi Awal','Intervensi Sistem','Hasil yang Diharapkan'],[
['Laporan tersebar dan sulit ditelusuri','Form laporan terstruktur dan ID unik','Setiap laporan memiliki identitas dan data wajib'],
['Tidak jelas siapa yang menindaklanjuti','Verifikasi dan penugasan admin','Tanggung jawab petugas tercatat'],
['Pelapor tidak mengetahui perkembangan','Status dan riwayat laporan','Perkembangan dapat dipantau'],
['Data tersimpan terpisah','Sumber data bersama melalui API','Dashboard dan rekap konsisten'],
['Kualitas fungsi belum terukur','Black box testing','Kesesuaian fungsi terdokumentasi'],
],[4.8,5.2,5.2])
para('Kerangka berpikir tersebut menghubungkan masalah operasional dengan fitur perangkat lunak dan indikator hasil. Penelitian tidak mengklaim bahwa aplikasi secara langsung memperbaiki jalan. Aplikasi berperan sebagai sarana informasi dan koordinasi; keputusan teknis, anggaran, serta pekerjaan fisik tetap berada pada kewenangan instansi dan petugas terkait.')

# PAGE 8 - methods
new_page(); h('II. METODE PENELITIAN',1); h('2.1 Jenis dan Pendekatan Penelitian',2)
para('Penelitian ini merupakan penelitian rancang bangun dengan pendekatan studi kasus pada proses pelaporan kerusakan jalan. Produk yang dihasilkan adalah prototipe aplikasi web beserta kode sumber, skema data, diagram proses, dan dokumen pengujian. Evaluasi utama menggunakan pengujian fungsional karena tujuan tahap ini adalah memastikan alur yang dirancang dapat dijalankan.')
h('2.2 Sumber Data dan Bahan',2)
para('Sumber data teknis berasal dari kode frontend, backend, skema basis data, berkas seed, README, diagram Draw.io, dan dokumen Black Box Testing FixMyRoad. Data laporan contoh mencakup judul, alamat, tingkat kerusakan, status, pelapor, petugas, deskripsi, foto, tanggal, serta riwayat. Data identitas yang digunakan merupakan data demo, bukan data warga sebenarnya.')
h('2.3 Tahapan Pengembangan',2)
table(['Tahap','Kegiatan','Keluaran'],[
['Analisis kebutuhan','Mengidentifikasi aktor, proses, input, output, dan batas akses','Daftar kebutuhan fungsional/nonfungsional'],
['Perancangan','Menyusun alur, DFD, komponen, endpoint, dan skema data','Model proses dan rancangan teknis'],
['Implementasi','Membangun frontend, backend, penyimpanan, dan data awal','Aplikasi yang dapat dijalankan'],
['Pengujian','Menjalankan skenario valid, tidak valid, dan kontrol akses','Dokumen hasil black box'],
['Evaluasi','Membandingkan kebutuhan, kode, dan hasil pengujian','Kesimpulan dan rekomendasi'],
],[3,6.5,5.5])
para('Tahapan bersifat iteratif. Temuan pada pengujian dapat dikembalikan ke tahap implementasi, sedangkan perubahan kebutuhan dapat memengaruhi rancangan. Pola ini sesuai dengan karakter prototipe yang berkembang melalui pemeriksaan berulang, bukan melalui satu kali penyerahan akhir.')

# PAGE 9 - requirements
new_page(); h('2.4 Analisis Kebutuhan Fungsional',2)
table(['Kode','Aktor','Kebutuhan Fungsional'],[
['KF-01','Semua','Login menggunakan email dan kata sandi serta menampilkan pesan ketika gagal.'],
['KF-02','Masyarakat','Mendaftarkan akun baru dengan role masyarakat.'],
['KF-03','Masyarakat','Membuat laporan lengkap dengan foto dan memantau laporan sendiri.'],
['KF-04','Admin','Melihat seluruh laporan dan data pengguna tanpa kata sandi.'],
['KF-05','Admin','Menerima, menolak, serta menugaskan laporan kepada petugas.'],
['KF-06','Petugas','Melihat laporan yang ditugaskan dan memperbarui progres.'],
['KF-07','Admin/Petugas','Melihat transaksi dan lane status laporan.'],
['KF-08','Admin','Melihat data master, rekap, dan mencetak laporan.'],
['KF-09','Sistem','Mencatat riwayat setiap perubahan status.'],
['KF-10','Sistem','Membatasi menu dan data berdasarkan role pengguna.'],
],[2,3,10])
h('2.5 Kebutuhan Nonfungsional',2)
bullet('Usability: label, tombol, pesan validasi, dan status harus mudah dipahami.')
bullet('Reliability: kegagalan backend harus ditangani dan tidak menyebabkan antarmuka berhenti tanpa informasi.')
bullet('Security: kata sandi tidak boleh dikirim dalam daftar pengguna; setiap perubahan status harus diverifikasi kewenangannya pada server.')
bullet('Maintainability: frontend dan backend dipisah per fitur/route agar perubahan lebih terlokalisasi.')
bullet('Portability: aplikasi dapat dijalankan melalui browser dan server Node.js tanpa proses build frontend.')
bullet('Accessibility: navigasi keyboard, kontras, label input, fokus, dan pesan kesalahan perlu memenuhi pemeriksaan WCAG 2.2 pada iterasi berikutnya.')

# PAGE 10 - architecture
new_page(); h('2.6 Arsitektur Sistem',2)
para('Arsitektur FixMyRoad menggunakan pola client-server sederhana. Browser meminta aset statis dari server, kemudian Vue.js membangun antarmuka. Saat pengguna melakukan aksi yang membutuhkan data, api.js mengirim permintaan ke alamat /api pada origin yang sama. Server memeriksa metode dan jalur, meneruskan permintaan ke route terkait, memproses data, lalu mengirim respons JSON dengan kode status HTTP.')
table(['Lapisan','Komponen','Tanggung Jawab'],[
['Presentasi','Vue.js, HTML, CSS','Menampilkan halaman, form, tabel, statistik, status, dan notifikasi.'],
['Aplikasi frontend','App.js dan features','Menjaga sesi, memilih tampilan, menyaring data, dan mengirim event.'],
['Komunikasi','core/api.js dan Fetch API','Menyusun permintaan HTTP dan menangani respons/error.'],
['Layanan','Node.js routes','Menangani autentikasi, pengguna, laporan, dan aset statis.'],
['Data','JSON / SQLite / MySQL','Menyimpan akun, laporan, riwayat, dan data master.'],
],[3,4,8])
h('2.7 Aliran Permintaan',2)
bullet('Pengguna mengisi form atau memilih aksi pada antarmuka.')
bullet('Komponen mengirim event ke App.js sebagai pengelola state utama.')
bullet('App.js memanggil apiRequest dengan method dan body JSON yang sesuai.')
bullet('Server memilih route, membaca payload, memvalidasi data, dan mengubah penyimpanan.')
bullet('Server mengirim respons data atau pesan error; frontend memperbarui state dan menampilkan toast.')
para('Ketika halaman dibuka dari protokol HTTP dan backend tidak dapat diakses, aplikasi mengalihkan sebagian fungsi ke data lokal. Fallback ini berguna untuk demonstrasi, tetapi harus dibatasi pada lingkungan pengembangan agar tidak menimbulkan perbedaan data pada penggunaan nyata.')

# PAGE 11 - data design
new_page(); h('2.8 Perancangan Data',2)
table(['Entitas','Atribut Kunci','Relasi/Fungsi'],[
['users','id, name, email, role, created_at','Menyimpan identitas dan peran akun.'],
['reports','id, title, address, severity, status, reporter, officer, description, photo, created_at','Objek utama laporan kerusakan.'],
['status_histories','id, report_id, status_note, created_at','Mencatat kronologi perubahan laporan.'],
],[3.5,7,4.5])
para('Tabel reports menggunakan ID berformat FMR sebagai identitas yang dapat ditampilkan kepada pengguna. Kolom severity membatasi nilai Ringan, Sedang, atau Berat. Kolom status menyimpan posisi laporan pada alur kerja. Officer bernilai tanda hubung sebelum penugasan. Riwayat disimpan terpisah agar satu laporan dapat memiliki banyak catatan perubahan.')
h('2.9 Aturan Integritas dan Validasi',2)
bullet('Email harus unik agar satu alamat tidak menghasilkan akun ganda.')
bullet('Role hanya masyarakat, admin, atau petugas pada penyimpanan backend; frontend memetakan role ke citizen/admin/officer untuk tampilan.')
bullet('Laporan baru wajib memiliki judul, alamat, tingkat kerusakan, deskripsi, dan foto.')
bullet('Status hanya boleh berubah ke nilai yang dikenal sistem; status tidak valid menghasilkan HTTP 422.')
bullet('Laporan yang tidak ditemukan menghasilkan HTTP 404.')
bullet('Penghapusan laporan seharusnya menghapus riwayat terkait melalui foreign key ON DELETE CASCADE pada implementasi SQLite.')
para('Untuk produksi, kolom reporter sebaiknya diganti dengan foreign key user_id agar perubahan nama tidak memutus hubungan data. Foto juga sebaiknya disimpan sebagai objek pada penyimpanan berkas dengan URL yang tervalidasi, bukan payload besar di dalam data utama.')

# PAGE 12 - API and access
new_page(); h('2.10 Perancangan Endpoint API',2)
table(['Method','Endpoint','Fungsi','Respons Utama'],[
['POST','/api/auth/login','Memeriksa email dan kata sandi','200 atau 401'],
['POST','/api/auth/register','Mendaftarkan masyarakat','201, 409, atau 422'],
['GET','/api/users','Mengambil akun tanpa password','200'],
['GET','/api/reports','Mengambil laporan sesuai parameter role','200'],
['POST','/api/reports','Membuat laporan baru','201 atau 422'],
['PATCH','/api/reports/{id}','Mengubah status dan petugas','200, 404, atau 422'],
],[2.2,4.5,6,2.3],8)
h('2.11 Matriks Kontrol Akses',2)
table(['Fungsi','Masyarakat','Admin','Petugas'],[
['Dashboard','Laporan sendiri','Semua laporan','Tugas sendiri'],
['Buat laporan','Ya','Tidak','Tidak'],
['Verifikasi/tolak','Tidak','Ya','Tidak'],
['Penugasan','Tidak','Ya','Tidak'],
['Mulai/selesai perbaikan','Tidak','Tidak','Ya'],
['Data master dan rekap','Tidak','Ya','Tidak'],
['Transaksi','Tidak','Ya','Ya'],
],[6,3,3,3])
para('Pembatasan menu di frontend meningkatkan kejelasan pengalaman pengguna, tetapi bukan pengganti otorisasi backend. Pada implementasi produksi, server harus memverifikasi identitas dan role dari sesi atau token pada setiap endpoint sensitif. Data dari browser tidak boleh dipercaya hanya karena tombol tertentu tidak terlihat.')

# PAGE 13 - implementation frontend
new_page(); h('III. HASIL DAN PEMBAHASAN',1); h('3.1 Hasil Implementasi Frontend',2)
para('Frontend terbagi menjadi core, data, features, dan shared. Folder core berisi akses API serta localStorage. Folder data menyimpan akun dan laporan awal. Folder features mengelompokkan komponen berdasarkan proses bisnis. Folder shared berisi StatusPill dan ToastMessage yang dipakai lintas halaman. Struktur ini memudahkan pencarian kode dan mengurangi duplikasi elemen visual.')
para('App.js bertindak sebagai koordinator utama. Komponen ini memuat pengguna, memulihkan sesi, mengambil laporan, menyaring laporan menurut role, menghitung statistik, memindahkan tampilan, serta menangani pembuatan dan pembaruan laporan. allowedViewsByRole mencegah role mengakses menu yang tidak disediakan, sedangkan defaultViewByRole menentukan halaman awal setelah login.')
para('Dashboard menampilkan statistik total, menunggu, proses, dan selesai. Bagi masyarakat, perhitungan menggunakan laporan milik email yang sedang masuk. Bagi petugas, data disaring berdasarkan nama officer. Admin melihat seluruh laporan. Pendekatan scopedReports memastikan angka ringkasan dan daftar detail menggunakan cakupan data yang sama.')
h('3.2 Hasil Implementasi Form Laporan',2)
para('Form laporan mengumpulkan judul kejadian, alamat, tingkat kerusakan, deskripsi, dan foto. Setelah data lolos validasi, App.js menambahkan nama serta email pengguna yang sedang masuk. Laporan baru memperoleh status Menunggu Verifikasi, petugas awal tanda hubung, serta riwayat Laporan dibuat oleh masyarakat. Setelah berhasil, form dikosongkan, laporan dipilih, dan pengguna diarahkan ke dashboard.')
para('Jika backend tidak aktif, aplikasi membentuk ID FMR lokal dan menyimpan laporan dalam localStorage. Mekanisme ini menjaga alur demo, tetapi hasil lokal tidak otomatis tersinkronisasi dengan backend. Pada penerapan nyata, sistem perlu mekanisme antrean sinkronisasi atau harus menonaktifkan pembuatan laporan saat koneksi server gagal.')

# PAGE 14 - backend
new_page(); h('3.3 Hasil Implementasi Backend',2)
para('Backend Node.js menggunakan http.createServer. Setiap permintaan ke /api diteruskan ke handler autentikasi, pengguna, atau laporan. Permintaan lain dilayani sebagai aset statis dari folder frontend. Blok try/catch pada server utama mengubah kegagalan tak terduga menjadi respons JSON 500 agar frontend menerima pesan yang konsisten.')
para('Route autentikasi memeriksa login dan registrasi. Registrasi dibatasi untuk masyarakat; email duplikat ditolak. Route pengguna mengembalikan daftar akun tanpa password. Route laporan mendukung pengambilan data, pembuatan laporan, dan patch status. Pemisahan route dari store dan helper HTTP membuat tanggung jawab kode lebih jelas daripada menempatkan seluruh logika pada satu berkas.')
h('3.4 Alur Status Laporan',2)
table(['Status','Pemicu','Makna Operasional'],[
['Menunggu Verifikasi','Laporan dibuat masyarakat','Data belum diputuskan admin.'],
['Diterima','Admin menerima','Laporan dinilai layak ditindaklanjuti.'],
['Ditolak','Admin menolak','Laporan tidak dilanjutkan; alasan idealnya dicatat.'],
['Ditugaskan','Admin memilih petugas','Tanggung jawab lapangan telah diberikan.'],
['Dalam Perbaikan','Petugas memulai pekerjaan','Penanganan fisik sedang berlangsung.'],
['Selesai','Petugas menyelesaikan pekerjaan','Pekerjaan dinyatakan selesai.'],
],[3.5,4.5,7])
para('Setiap perubahan menambahkan catatan riwayat. Riwayat diperlukan untuk menjelaskan mengapa status berubah dan kapan proses berlangsung. Versi mendatang sebaiknya menambahkan waktu, pengguna pelaku, catatan keputusan, foto sebelum/sesudah, dan alasan penolakan agar audit lebih lengkap.')

# PAGE 15 - screenshots 1-2
new_page(); h('3.5 Dokumentasi Antarmuka',2)
placeholder('[MASUKKAN SCREENSHOT HALAMAN LOGIN DAN REGISTRASI DI SINI]',5)
caption('Gambar 1. Halaman login dan registrasi FixMyRoad')
para('Gambar 1 perlu menampilkan input email, kata sandi, tombol masuk, akses registrasi, dan pesan validasi. Gunakan data demo tanpa menampilkan informasi pribadi. Pastikan seluruh bidang terlihat dan ukuran gambar cukup besar untuk dibaca.')
placeholder('[MASUKKAN SCREENSHOT DASHBOARD MASYARAKAT DI SINI]',5)
caption('Gambar 2. Dashboard masyarakat dan daftar laporan milik pengguna')
para('Gambar 2 perlu memperlihatkan kartu statistik, filter status, daftar laporan, status pill, dan panel detail. Pilih laporan contoh yang memiliki riwayat agar fungsi pemantauan terlihat jelas.')

# PAGE 16 - screenshots 3-4
new_page(); h('3.5 Dokumentasi Antarmuka (lanjutan)',2)
placeholder('[MASUKKAN SCREENSHOT FORM PEMBUATAN LAPORAN DI SINI]',5)
caption('Gambar 3. Form pembuatan laporan kerusakan jalan')
para('Gambar 3 sebaiknya memperlihatkan seluruh input wajib dan area unggah foto. Gunakan contoh alamat yang tidak mengandung data pribadi serta gambar jalan yang aman untuk dipublikasikan.')
placeholder('[MASUKKAN SCREENSHOT HALAMAN VERIFIKASI ADMIN DI SINI]',5)
caption('Gambar 4. Verifikasi, penolakan, dan penugasan laporan oleh admin')
para('Gambar 4 perlu memperlihatkan daftar laporan menunggu, tombol tindakan, dan pilihan petugas. Jika tindakan terbagi ke beberapa panel, gunakan dua screenshot yang diberi label 4a dan 4b.')

# PAGE 17 - screenshots 5-7
new_page(); h('3.5 Dokumentasi Antarmuka (lanjutan)',2)
placeholder('[MASUKKAN SCREENSHOT DATA MASTER / TRANSAKSI DI SINI]',3)
caption('Gambar 5. Data master dan lane transaksi laporan')
placeholder('[MASUKKAN SCREENSHOT HALAMAN TUGAS PETUGAS DI SINI]',3)
caption('Gambar 6. Tugas petugas dan tindakan pembaruan status')
placeholder('[MASUKKAN SCREENSHOT REKAP LAPORAN DI SINI]',3)
caption('Gambar 7. Rekap dan fasilitas cetak laporan')
para('Ketiga gambar harus menggunakan skala tampilan yang konsisten. Hindari pemotongan label dan pastikan identitas akun demo tidak disalahartikan sebagai pengguna nyata. Setelah screenshot dimasukkan, hapus teks penanda di dalam kotak tetapi pertahankan nomor dan keterangan gambar.')

# PAGE 18 - testing method
new_page(); h('3.6 Metode dan Cakupan Pengujian',2)
para('Pengujian dilakukan dengan pendekatan black box. Penguji memberikan input atau aksi, mengamati respons sistem, lalu membandingkannya dengan hasil yang diharapkan. Dokumen pengujian menggabungkan pengujian backend/API dan inspeksi komponen frontend. Total terdapat 45 skenario, seluruhnya berstatus Lulus, dan tidak ada skenario Gagal.')
table(['Kelompok','Jumlah','Contoh Cakupan'],[
['Login, pengguna, registrasi','10','Akun tiga role, password salah, email tidak terdaftar, email duplikat.'],
['Masyarakat dan laporan','7','Filter laporan, validasi form, dan pembuatan laporan.'],
['Admin dan petugas','7','Terima, tolak, tugas, mulai perbaikan, selesai, status tidak valid.'],
['UI dan fitur pendukung','21','Menu role, filter, event form, data master, transaksi, rekap, toast.'],
['Total','45','45 lulus dan 0 gagal.'],
],[5,2.5,7.5])
h('3.7 Kriteria Evaluasi',2)
bullet('Lulus: keluaran aktual sama dengan perilaku yang diharapkan pada skenario.')
bullet('Gagal: keluaran berbeda, aksi tidak tersedia, validasi tidak berjalan, atau data berubah secara salah.')
bullet('Tidak diuji: aspek yang tidak memiliki skenario, misalnya uji beban, penetrasi, aksesibilitas, dan kompatibilitas luas.')
para('Persentase keberhasilan dihitung sebagai jumlah skenario lulus dibagi total skenario, yaitu 45/45 × 100% = 100%. Nilai ini tidak boleh ditafsirkan sebagai kualitas sempurna karena hanya berlaku pada ruang lingkup dan data uji yang didokumentasikan.')

# PAGE 19 - representative test cases
new_page(); h('3.8 Hasil Pengujian Black Box',2)
table(['ID','Skenario','Diharapkan','Aktual','Status'],[
['BB-001','Login masyarakat valid','Role citizen','Role citizen','Lulus'],
['BB-003','Login admin valid','Akun admin','Akun admin','Lulus'],
['BB-005','Password salah','Ditolak 401','Ditolak 401','Lulus'],
['BB-008','Registrasi masyarakat','HTTP 201','HTTP 201','Lulus'],
['BB-009','Email duplikat','Ditolak 409','Ditolak 409','Lulus'],
['BB-016','Laporan tidak lengkap','Ditolak 422','Ditolak 422','Lulus'],
['BB-017','Laporan lengkap','Menunggu Verifikasi','Sesuai','Lulus'],
['BB-018','Admin menerima','Diterima','Diterima','Lulus'],
['BB-019','Admin menugaskan','Petugas tercatat','Sesuai','Lulus'],
['BB-020','Petugas memulai','Dalam Perbaikan','Sesuai','Lulus'],
['BB-021','Petugas menyelesaikan','Selesai','Sesuai','Lulus'],
['BB-022','Admin menolak','Ditolak','Ditolak','Lulus'],
['BB-023','Status tidak valid','Ditolak 422','Ditolak 422','Lulus'],
['BB-024','Laporan tidak ada','Ditolak 404','Ditolak 404','Lulus'],
],[1.8,5,4,2.8,2],7.5)
para('Tabel di atas menampilkan skenario representatif. Skenario UI lainnya memeriksa pembatasan menu per role, nomor menu otomatis, filter dashboard, event create-report, tombol tindakan admin/petugas, data master, transaksi, fasilitas cetak, dan ToastMessage. Seluruh hasil aktual dinyatakan sesuai.')

# PAGE 20 - discussion and limitations
new_page(); h('3.9 Pembahasan',2)
para('Hasil pengujian menunjukkan bahwa fungsi utama dapat dijalankan pada kondisi uji. Keberhasilan login dan registrasi memastikan pintu masuk sistem bekerja. Penyaringan laporan berdasarkan email pelapor atau nama petugas mendukung prinsip pembatasan data. Transisi status membuktikan bahwa proses dapat bergerak dari pengajuan ke penyelesaian. Fungsi rekap dan transaksi menyediakan pandangan agregat bagi admin.')
para('Dari sisi desain, pemisahan komponen frontend meningkatkan keterbacaan kode. Penggunaan satu koordinator state pada App.js memudahkan prototipe, tetapi dapat menjadi kompleks ketika jumlah fitur meningkat. Iterasi selanjutnya dapat memindahkan state ke store khusus dan memperkenalkan router resmi. Backend modular per route sudah menjadi fondasi yang baik untuk penambahan middleware autentikasi dan validasi.')
para('Dari sisi data, JSON sederhana mendukung demonstrasi cepat tetapi tidak ideal untuk akses bersamaan. Skema SQLite dan MySQL menunjukkan jalur migrasi. Implementasi produksi perlu transaksi, indeks, foreign key, migrasi skema, pencadangan, serta mekanisme pemulihan. Penyimpanan foto juga perlu pembatasan ukuran, validasi tipe MIME, nama berkas aman, dan pemindaian konten.')
h('3.10 Keterbatasan',2)
bullet('Belum ada pengujian keamanan berdasarkan OWASP ASVS atau penetrasi independen.')
bullet('Belum ada pengujian performa dengan banyak pengguna dan laporan secara bersamaan.')
bullet('Belum ada evaluasi aksesibilitas terhadap WCAG 2.2 dan pengguna teknologi bantu.')
bullet('Belum ada uji kegunaan dengan masyarakat, admin instansi, dan petugas lapangan nyata.')
bullet('Belum ada koordinat GPS, peta, SLA, notifikasi, alasan penolakan terstruktur, dan bukti foto setelah perbaikan.')
bullet('Hasil 100% hanya menggambarkan 45 skenario yang didokumentasikan.')

# PAGE 21 - conclusion and recommendations
new_page(); h('IV. KESIMPULAN DAN SARAN',1); h('4.1 Kesimpulan',2)
para('FixMyRoad berhasil dirancang dan dibangun sebagai aplikasi web pelaporan jalan rusak berbasis peran menggunakan Vue.js dan Node.js. Sistem membedakan kewenangan masyarakat, admin, dan petugas; mendukung registrasi dan login; mengelola laporan beserta foto dan riwayat; memfasilitasi verifikasi, penolakan, penugasan, pengerjaan, dan penyelesaian; serta menyediakan data master, transaksi, dan rekap.')
para('Arsitektur client-server menggunakan Fetch API dan respons JSON. Struktur frontend dipisah per fitur, sementara backend dipisah per route, store, seed, dan helper HTTP. Proyek menyediakan penyimpanan JSON untuk runtime pengembangan serta skema SQLite dan MySQL. Berdasarkan dokumen pengujian, 45 dari 45 skenario berstatus Lulus sehingga tingkat keberhasilan pada cakupan uji adalah 100%.')
para('Rumusan masalah mengenai pembagian akses, alur status, integrasi frontend-backend, struktur data, dan kesesuaian fungsi telah dijawab pada tingkat prototipe. Meskipun demikian, kesiapan produksi belum dapat disimpulkan karena keamanan, kinerja, aksesibilitas, usability, dan operasi instansi belum diuji secara formal.')
h('4.2 Saran Pengembangan',2)
bullet('Menambahkan autentikasi berbasis sesi/token, hashing kata sandi, rate limiting, CSRF protection, dan otorisasi server-side.')
bullet('Memigrasikan data runtime ke SQLite/MySQL dengan transaksi, migrasi, indeks, dan backup.')
bullet('Menambahkan koordinat GPS, peta interaktif, validasi lokasi, dan prioritas penanganan.')
bullet('Menambahkan alasan penolakan, SLA, notifikasi WhatsApp/email, serta foto sebelum dan sesudah perbaikan.')
bullet('Melaksanakan uji keamanan, uji beban, uji lintas peramban, audit WCAG 2.2, dan usability testing.')
bullet('Menyediakan dashboard analitik tanpa membuka identitas pribadi pelapor.')

# PAGE 22-23 - exactly 15 references
new_page(); h('DAFTAR PUSTAKA',1)
refs = [
'Cantikasari, Y., & Widarti, E. (2026). Terrai: A road damage reporting application based on GIS, gamification, and artificial intelligence. Journal of Software Engineering and Multimedia, 4(1), 1–12. https://doi.org/10.20895/jasmed.v4i1.10900',
'Ferijal. (2025). Design of a road damage complaint application for the National Road Implementation Center I Aceh based on Android. Journal Informatic, Education and Management, 7(2), 16–26. https://doi.org/10.61992/jiem.v7i2.113',
'Habib, A., & Arfianto, I. D. (2026). Sistem pelaporan kerusakan jalan dan saluran air berbasis website dengan metode SAW. METIK Jurnal. https://doi.org/10.47002/hh3sse63',
'Hermawan, I. M. D. A., Piarsa, I. N., & Buana, P. W. (2021). Geographic information system for mapping and complaint of damaged roads. Jurnal Ilmiah Merpati, 9(3). https://doi.org/10.24843/JIM.2021.v09.i03.p05',
'Mozilla Developer Network. (2026). Fetch API. https://developer.mozilla.org/en-US/docs/Web/API/Fetch_API',
'Node.js. (2026). HTTP API documentation. https://nodejs.org/dist/latest/docs/api/http.html',
'OWASP Foundation. (2024). Application Security Verification Standard 4.0. https://owasp.org/www-project-application-security-verification-standard/',
'Republik Indonesia. (2009). Undang-Undang Republik Indonesia Nomor 25 Tahun 2009 tentang Pelayanan Publik.',
]
for r in refs:
    p=para(r, indent=False); p.paragraph_format.left_indent=Cm(1); p.paragraph_format.first_line_indent=Cm(-1)
new_page(); h('DAFTAR PUSTAKA (lanjutan)',1)
refs2 = [
'Republik Indonesia. (2018). Peraturan Presiden Republik Indonesia Nomor 95 Tahun 2018 tentang Sistem Pemerintahan Berbasis Elektronik.',
'Republik Indonesia. (2022a). Undang-Undang Republik Indonesia Nomor 2 Tahun 2022 tentang Perubahan Kedua atas Undang-Undang Nomor 38 Tahun 2004 tentang Jalan.',
'SQLite Consortium. (2026). SQLite documentation. https://sqlite.org/docs.html',
'Triady, D., Musdar, I. A., & Surasa, H. (2023). Blackbox testing on worker’s website using equivalence partitioning method. KHARISMA Tech, 18(1), 84–98. https://doi.org/10.55645/kharismatech.v18i1.292',
'Vue.js. (2026). Introduction: The progressive JavaScript framework. https://vuejs.org/guide/introduction',
'World Wide Web Consortium. (2024). Web Content Accessibility Guidelines (WCAG) 2.2. https://www.w3.org/TR/WCAG22/',
'Wulandari, A. S., Saepudin, A., Kinanti, M. P., Sudesi, Z., Saifudin, A., & Yulianti. (2022). Pengujian aplikasi sistem informasi akademik berbasis web menggunakan metode black box testing equivalence partitioning. Jurnal Teknologi Sistem Informasi dan Aplikasi, 5(2), 102–109. https://doi.org/10.32493/jtsi.v5i2.17561',
]
# Exactly 15 references: 8 on the first reference page and 7 on this page.
for r in refs2:
    p=para(r, indent=False); p.paragraph_format.left_indent=Cm(1); p.paragraph_format.first_line_indent=Cm(-1)
h('Catatan Pengisian Akhir',2)
para('Lengkapi identitas penulis dan pembimbing pada halaman pertama. Masukkan tujuh screenshot pada kotak yang tersedia, kemudian hapus teks penanda tetapi pertahankan caption. Setelah gambar dimasukkan, perbarui nomor halaman dan periksa kembali jumlah halaman karena ukuran gambar dapat mengubah pagination.', indent=False)
h('Checklist Bagian yang Wajib Anda Isi',2)
table(['No.','Penanda dalam Dokumen','Data yang Harus Dimasukkan'],[
['1','[NAMA PENULIS / MAHASISWA]','Nama lengkap mahasiswa tanpa gelar.'],
['2','[NAMA PEMBIMBING / CO-AUTHOR]','Nama lengkap dosen pembimbing atau penulis kedua.'],
['3','[PROGRAM STUDI] dan [NAMA INSTITUSI]','Program studi, fakultas (jika diminta), dan nama kampus.'],
['4','[EMAIL PENULIS] dan [EMAIL PEMBIMBING]','Alamat email aktif untuk korespondensi.'],
['5','Screenshot Gambar 1–2','Halaman login/registrasi dan dashboard masyarakat.'],
['6','Screenshot Gambar 3–4','Form pembuatan laporan dan halaman verifikasi admin.'],
['7','Screenshot Gambar 5–7','Data master/transaksi, halaman petugas, dan rekap.'],
], [1.2,6.2,7.6],8)
para('[ISI OPSIONAL - NAMA INSTANSI/DAERAH STUDI KASUS]: apabila dosen meminta objek penelitian yang spesifik, tambahkan nama dinas, kabupaten/kota, atau wilayah penerapan pada judul, bagian objek penelitian, dan kesimpulan. Jangan menambahkan nama instansi tanpa izin atau tanpa bukti bahwa proyek memang diterapkan di instansi tersebut.', indent=False)
para('[ISI OPSIONAL - DATA PENGUJIAN TERBARU]: apabila Anda melakukan pengujian ulang setelah memasukkan screenshot atau mengubah aplikasi, perbarui tanggal pengujian, jumlah skenario, hasil aktual, dan persentase kelulusan. Pertahankan angka 45 skenario hanya jika dokumen pengujian masih sama dan seluruh hasil tetap lulus.', indent=False)
para('Sebelum dikumpulkan, hapus warna penanda kuning setelah semua data terisi, periksa kembali ejaan nama, pastikan screenshot tidak memuat data pribadi, perbarui nomor halaman di Microsoft Word, dan cocokkan setiap sitasi dalam teks dengan 15 sumber pada daftar pustaka.', indent=False)

# Footer page number field.
footer = sec.footer
fp = footer.paragraphs[0]
fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
for child in list(fp._p):
    if child.tag != qn('w:pPr'):
        fp._p.remove(child)
fp.add_run('Halaman ')
run = fp.add_run()
fldChar1 = OxmlElement('w:fldChar'); fldChar1.set(qn('w:fldCharType'),'begin')
instrText = OxmlElement('w:instrText'); instrText.set(qn('xml:space'),'preserve'); instrText.text=' PAGE '
fldChar2 = OxmlElement('w:fldChar'); fldChar2.set(qn('w:fldCharType'),'end')
run._r.extend([fldChar1,instrText,fldChar2])

d.core_properties.title='Laporan Project FixMyRoad Format IMRAD 20-25 Halaman'
d.core_properties.subject='Aplikasi pelaporan jalan rusak berbasis web'
d.core_properties.author='[NAMA PENULIS]'
settings=d.settings._element
upd=settings.find(qn('w:updateFields'))
if upd is None: upd=OxmlElement('w:updateFields'); settings.append(upd)
upd.set(qn('w:val'),'true')
d.save(OUT)
print(OUT)
