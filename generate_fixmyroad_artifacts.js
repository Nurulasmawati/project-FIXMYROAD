const fs = require("fs");
const path = require("path");
const PptxGenJS = require("pptxgenjs");

const outDir = "D:\\FIXMYROAD";
const pptxPath = path.join(outDir, "Desain UI FixMyRoad - Canva.pptx");
const drawioPath = path.join(outDir, "DFD FixMyRoad.drawio");

const pptx = new PptxGenJS();
pptx.layout = "LAYOUT_WIDE";
pptx.author = "Codex";
pptx.subject = "Desain UI FixMyRoad untuk Canva";
pptx.title = "Desain UI FixMyRoad";
pptx.company = "FIXMYROAD";
pptx.lang = "id-ID";
pptx.theme = {
  headFontFace: "Aptos Display",
  bodyFontFace: "Aptos",
  lang: "id-ID",
};
pptx.defineLayout({ name: "LAYOUT_WIDE", width: 13.333, height: 7.5 });

const C = {
  ink: "17202A",
  muted: "65717E",
  bg: "F6F8FB",
  paper: "FFFFFF",
  green: "1F9D65",
  green2: "DDF5EA",
  blue: "2563EB",
  blue2: "E8F0FF",
  amber: "F59E0B",
  amber2: "FFF3D7",
  red: "DC2626",
  red2: "FFE6E6",
  line: "D6DEE8",
  dark: "101828",
};

function addText(slide, text, x, y, w, h, opts = {}) {
  slide.addText(text, {
    x, y, w, h,
    fontFace: opts.fontFace || "Aptos",
    fontSize: opts.fontSize || 14,
    bold: opts.bold || false,
    color: opts.color || C.ink,
    valign: opts.valign || "mid",
    margin: opts.margin ?? 0.04,
    breakLine: false,
    fit: opts.fit || "shrink",
    ...opts,
  });
}

function addRound(slide, x, y, w, h, fill, line = C.line, r = 0.08) {
  slide.addShape(pptx.ShapeType.roundRect, {
    x, y, w, h,
    rectRadius: r,
    fill: { color: fill },
    line: { color: line, width: 1 },
  });
}

function addCard(slide, x, y, w, h) {
  addRound(slide, x, y, w, h, C.paper, C.line, 0.05);
}

function addPhone(slide, x, y, w, h) {
  addRound(slide, x, y, w, h, "111827", "111827", 0.16);
  addRound(slide, x + 0.12, y + 0.22, w - 0.24, h - 0.44, C.paper, C.paper, 0.1);
  slide.addShape(pptx.ShapeType.roundRect, {
    x: x + w * 0.37, y: y + 0.08, w: w * 0.26, h: 0.05,
    rectRadius: 0.03,
    fill: { color: "4B5563" },
    line: { color: "4B5563" },
  });
}

function addBrowser(slide, x, y, w, h) {
  addRound(slide, x, y, w, h, C.paper, C.line, 0.06);
  slide.addShape(pptx.ShapeType.rect, {
    x, y, w, h: 0.42,
    fill: { color: "F1F5F9" },
    line: { color: C.line, width: 1 },
  });
  ["EF4444", "F59E0B", "22C55E"].forEach((color, i) => {
    slide.addShape(pptx.ShapeType.ellipse, {
      x: x + 0.17 + i * 0.18, y: y + 0.15, w: 0.09, h: 0.09,
      fill: { color },
      line: { color },
    });
  });
}

function addTopBar(slide, title, role) {
  slide.background = { color: C.bg };
  addText(slide, "FIXMYROAD", 0.52, 0.32, 2.1, 0.32, { fontSize: 16, bold: true, color: C.green });
  addText(slide, title, 3.0, 0.26, 5.2, 0.42, { fontSize: 18, bold: true, color: C.dark });
  addRound(slide, 10.8, 0.24, 1.95, 0.42, C.green2, "BDEBD6", 0.05);
  addText(slide, role, 10.95, 0.31, 1.65, 0.18, { fontSize: 9, bold: true, color: C.green });
  slide.addShape(pptx.ShapeType.line, { x: 0.4, y: 0.9, w: 12.5, h: 0, line: { color: C.line, width: 1 } });
}

function addStatusPill(slide, text, x, y, w, color, fill) {
  addRound(slide, x, y, w, 0.28, fill, fill, 0.06);
  addText(slide, text, x + 0.08, y + 0.055, w - 0.16, 0.11, { fontSize: 8.5, bold: true, color, align: "center" });
}

function addSlideTitle(slide, kicker, title, subtitle) {
  slide.background = { color: C.bg };
  addText(slide, kicker, 0.65, 0.55, 2.8, 0.24, { fontSize: 10, bold: true, color: C.green });
  addText(slide, title, 0.65, 0.88, 8.7, 0.72, { fontSize: 31, bold: true, color: C.dark, fit: "shrink" });
  if (subtitle) addText(slide, subtitle, 0.68, 1.63, 7.9, 0.42, { fontSize: 13, color: C.muted, fit: "shrink" });
}

function slideCover() {
  const slide = pptx.addSlide();
  slide.background = { color: "ECFDF5" };
  slide.addShape(pptx.ShapeType.rect, { x: 0, y: 0, w: 13.333, h: 7.5, fill: { color: "ECFDF5" }, line: { color: "ECFDF5" } });
  slide.addShape(pptx.ShapeType.rect, { x: 0, y: 5.72, w: 13.333, h: 1.78, fill: { color: C.green }, line: { color: C.green } });
  addText(slide, "FIXMYROAD", 0.75, 0.65, 3.3, 0.5, { fontSize: 22, bold: true, color: C.green });
  addText(slide, "Desain UI Sistem Pelaporan Jalan Rusak", 0.75, 1.46, 6.2, 1.25, { fontSize: 40, bold: true, color: C.dark, fit: "shrink" });
  addText(slide, "Mockup aplikasi web untuk masyarakat, admin, dan petugas lapangan. File ini bisa di-upload ke Canva dan diedit kembali.", 0.78, 2.88, 5.8, 0.74, { fontSize: 15, color: C.muted, fit: "shrink" });
  addRound(slide, 0.78, 4.03, 2.15, 0.48, C.paper, "BDEBD6", 0.07);
  addText(slide, "Laravel + MySQL", 0.96, 4.18, 1.8, 0.16, { fontSize: 10, bold: true, color: C.green });
  addRound(slide, 3.15, 4.03, 1.68, 0.48, C.paper, "BDEBD6", 0.07);
  addText(slide, "Web Responsif", 3.34, 4.18, 1.3, 0.16, { fontSize: 10, bold: true, color: C.green });
  addPhone(slide, 8.15, 0.75, 2.28, 5.35);
  addBrowser(slide, 5.3, 1.34, 5.95, 4.12);
  addText(slide, "Laporkan jalan rusak", 5.62, 2.0, 2.45, 0.28, { fontSize: 15, bold: true, color: C.dark });
  addText(slide, "Foto, lokasi, tingkat kerusakan, dan deskripsi dikirim ke dinas untuk diverifikasi.", 5.62, 2.38, 3.15, 0.45, { fontSize: 10, color: C.muted, fit: "shrink" });
  addRound(slide, 5.62, 3.12, 1.72, 0.46, C.green, C.green, 0.06);
  addText(slide, "Buat Laporan", 5.9, 3.27, 1.1, 0.14, { fontSize: 9, bold: true, color: "FFFFFF", align: "center" });
  addCard(slide, 8.0, 3.04, 2.8, 1.2);
  addText(slide, "Status", 8.2, 3.22, 0.65, 0.16, { fontSize: 9, bold: true, color: C.muted });
  addStatusPill(slide, "Dalam Perbaikan", 8.2, 3.55, 1.4, C.amber, C.amber2);
  addText(slide, "Jl. Merdeka KM 3", 8.2, 3.93, 1.7, 0.16, { fontSize: 9.5, bold: true, color: C.dark });
  addText(slide, "Desain siap untuk Canva", 0.78, 6.24, 3.8, 0.42, { fontSize: 20, bold: true, color: "FFFFFF" });
  addText(slide, "Format keluaran: PowerPoint editable (.pptx)", 0.8, 6.72, 4.4, 0.24, { fontSize: 11, color: "DFF7EA" });
}

function slideSitemap() {
  const slide = pptx.addSlide();
  addSlideTitle(slide, "STRUKTUR DESAIN", "Peta layar mengikuti alur laporan dari dibuat sampai selesai.", "Setiap role memiliki halaman yang berbeda agar hak akses tetap jelas.");
  const lanes = [
    ["Masyarakat", C.blue, C.blue2, ["Daftar / Login", "Dashboard laporan saya", "Form buat laporan", "Detail status laporan"]],
    ["Admin Dinas PU", C.green, C.green2, ["Dashboard semua laporan", "Verifikasi laporan", "Penugasan petugas", "Kelola pengguna"]],
    ["Petugas", C.amber, C.amber2, ["Daftar tugas", "Detail lokasi", "Update status", "Upload foto hasil"]],
  ];
  lanes.forEach((lane, idx) => {
    const y = 2.25 + idx * 1.35;
    addRound(slide, 0.72, y, 2.0, 0.72, lane[2], lane[2], 0.08);
    addText(slide, lane[0], 0.94, y + 0.24, 1.55, 0.17, { fontSize: 12, bold: true, color: lane[1], align: "center" });
    lane[3].forEach((label, j) => {
      const x = 3.08 + j * 2.32;
      addCard(slide, x, y - 0.05, 1.82, 0.82);
      addText(slide, label, x + 0.16, y + 0.2, 1.5, 0.2, { fontSize: 9.6, bold: true, color: C.dark, align: "center", fit: "shrink" });
      if (j < 3) slide.addShape(pptx.ShapeType.chevron, { x: x + 1.9, y: y + 0.25, w: 0.25, h: 0.22, fill: { color: lane[1] }, line: { color: lane[1] } });
    });
  });
}

function slideLogin() {
  const slide = pptx.addSlide();
  addTopBar(slide, "Login dan Registrasi", "Semua pengguna");
  addBrowser(slide, 0.75, 1.25, 11.85, 5.65);
  slide.addShape(pptx.ShapeType.rect, { x: 0.75, y: 1.67, w: 5.25, h: 5.23, fill: { color: "EAF7F0" }, line: { color: "EAF7F0" } });
  addText(slide, "Jalan rusak lebih cepat ditangani", 1.2, 2.14, 3.95, 0.68, { fontSize: 24, bold: true, color: C.dark, fit: "shrink" });
  addText(slide, "Masuk untuk membuat laporan, memeriksa status, atau memperbarui progres perbaikan.", 1.24, 2.95, 3.7, 0.56, { fontSize: 12, color: C.muted, fit: "shrink" });
  addRound(slide, 1.24, 3.88, 2.3, 0.45, C.green, C.green, 0.07);
  addText(slide, "Laporkan Sekarang", 1.56, 4.03, 1.68, 0.14, { fontSize: 10, bold: true, color: "FFFFFF", align: "center" });
  addCard(slide, 7.05, 2.0, 4.05, 4.1);
  addText(slide, "Masuk ke FixMyRoad", 7.45, 2.34, 2.8, 0.24, { fontSize: 18, bold: true, color: C.dark });
  addText(slide, "Email", 7.45, 2.9, 0.7, 0.14, { fontSize: 9, bold: true, color: C.muted });
  addRound(slide, 7.45, 3.13, 3.25, 0.45, "F8FAFC", C.line, 0.04);
  addText(slide, "nama@email.com", 7.62, 3.28, 1.45, 0.12, { fontSize: 8.8, color: "9AA4B2" });
  addText(slide, "Password", 7.45, 3.77, 0.8, 0.14, { fontSize: 9, bold: true, color: C.muted });
  addRound(slide, 7.45, 4.0, 3.25, 0.45, "F8FAFC", C.line, 0.04);
  addText(slide, "********", 7.62, 4.15, 1.0, 0.12, { fontSize: 8.8, color: "9AA4B2" });
  addRound(slide, 7.45, 4.73, 3.25, 0.48, C.green, C.green, 0.05);
  addText(slide, "Login", 8.72, 4.89, 0.75, 0.13, { fontSize: 10, bold: true, color: "FFFFFF", align: "center" });
  addText(slide, "Belum punya akun? Daftar sebagai masyarakat", 7.6, 5.48, 2.92, 0.14, { fontSize: 8.8, color: C.muted, align: "center" });
}

function slideCitizenDashboard() {
  const slide = pptx.addSlide();
  addTopBar(slide, "Dashboard Masyarakat", "Masyarakat");
  addBrowser(slide, 0.75, 1.18, 11.85, 5.85);
  slide.addShape(pptx.ShapeType.rect, { x: 0.75, y: 1.6, w: 2.18, h: 5.43, fill: { color: C.dark }, line: { color: C.dark } });
  addText(slide, "FIXMYROAD", 1.07, 1.95, 1.36, 0.16, { fontSize: 11, bold: true, color: "FFFFFF" });
  ["Dashboard", "Buat Laporan", "Riwayat", "Profil"].forEach((item, i) => {
    addText(slide, item, 1.08, 2.55 + i * 0.5, 1.2, 0.14, { fontSize: 9.4, color: i === 0 ? "FFFFFF" : "B7C2CE", bold: i === 0 });
  });
  addText(slide, "Halo, Rina", 3.28, 1.92, 1.9, 0.22, { fontSize: 18, bold: true, color: C.dark });
  addText(slide, "Pantau semua laporan jalan rusak yang pernah kamu kirim.", 3.3, 2.25, 4.4, 0.18, { fontSize: 10, color: C.muted });
  const stats = [["3", "Total laporan", C.blue, C.blue2], ["1", "Menunggu", C.amber, C.amber2], ["2", "Selesai", C.green, C.green2]];
  stats.forEach((s, i) => {
    addCard(slide, 3.3 + i * 2.35, 2.75, 1.95, 0.95);
    addText(slide, s[0], 3.55 + i * 2.35, 2.98, 0.45, 0.26, { fontSize: 22, bold: true, color: s[2] });
    addText(slide, s[1], 4.07 + i * 2.35, 3.08, 1.0, 0.13, { fontSize: 8.8, color: C.muted });
  });
  addRound(slide, 9.95, 1.9, 1.58, 0.46, C.green, C.green, 0.06);
  addText(slide, "+ Laporan", 10.3, 2.05, 0.85, 0.13, { fontSize: 9.5, bold: true, color: "FFFFFF", align: "center" });
  addText(slide, "Riwayat Laporan", 3.32, 4.16, 1.85, 0.18, { fontSize: 13, bold: true, color: C.dark });
  [["Jl. Merdeka KM 3", "Dalam Perbaikan", C.amber, C.amber2], ["Jl. Mawar No. 12", "Selesai", C.green, C.green2], ["Jl. Pasar Lama", "Menunggu Verifikasi", C.blue, C.blue2]].forEach((r, i) => {
    const y = 4.55 + i * 0.55;
    addCard(slide, 3.3, y, 7.95, 0.42);
    addText(slide, r[0], 3.55, y + 0.14, 2.0, 0.1, { fontSize: 8.5, bold: true, color: C.dark });
    addStatusPill(slide, r[1], 8.85, y + 0.07, 1.55, r[2], r[3]);
  });
}

function slideReportForm() {
  const slide = pptx.addSlide();
  addTopBar(slide, "Form Buat Laporan", "Masyarakat");
  addBrowser(slide, 0.75, 1.18, 11.85, 5.85);
  addText(slide, "Buat Laporan Jalan Rusak", 1.25, 1.92, 3.5, 0.3, { fontSize: 19, bold: true, color: C.dark });
  const fields = [["Judul laporan", "Contoh: Jalan berlubang dekat pasar"], ["Tingkat kerusakan", "Ringan / Sedang / Berat"], ["Alamat lokasi", "Masukkan alamat lengkap"], ["Deskripsi", "Jelaskan kondisi jalan"]];
  fields.forEach((f, i) => {
    const y = 2.45 + i * 0.83;
    addText(slide, f[0], 1.25, y, 1.5, 0.13, { fontSize: 8.7, bold: true, color: C.muted });
    addRound(slide, 1.25, y + 0.22, 4.65, 0.43, "F8FAFC", C.line, 0.04);
    addText(slide, f[1], 1.43, y + 0.36, 2.8, 0.1, { fontSize: 8.2, color: "9AA4B2" });
  });
  addCard(slide, 6.45, 2.45, 4.95, 2.2);
  addText(slide, "Pilih Lokasi", 6.75, 2.75, 1.3, 0.16, { fontSize: 11, bold: true, color: C.dark });
  slide.addShape(pptx.ShapeType.rect, { x: 6.75, y: 3.08, w: 4.35, h: 1.25, fill: { color: "E5EEF7" }, line: { color: "CFDAE6" } });
  slide.addShape(pptx.ShapeType.line, { x: 6.95, y: 3.32, w: 3.85, h: 0.65, line: { color: "94A3B8", width: 2, transparency: 20 } });
  slide.addShape(pptx.ShapeType.ellipse, { x: 8.55, y: 3.32, w: 0.38, h: 0.38, fill: { color: C.red }, line: { color: C.red } });
  slide.addShape(pptx.ShapeType.ellipse, { x: 8.68, y: 3.45, w: 0.12, h: 0.12, fill: { color: "FFFFFF" }, line: { color: "FFFFFF" } });
  addText(slide, "-3.3167, 114.5901", 6.78, 4.42, 1.55, 0.1, { fontSize: 8, color: C.muted });
  addCard(slide, 6.45, 4.9, 4.95, 0.86);
  addText(slide, "Upload Foto Kerusakan", 6.75, 5.18, 1.6, 0.14, { fontSize: 10, bold: true, color: C.dark });
  addText(slide, "JPG / PNG wajib diunggah sebagai bukti laporan.", 8.45, 5.18, 2.45, 0.14, { fontSize: 8.3, color: C.muted });
  addRound(slide, 9.95, 6.02, 1.42, 0.42, C.green, C.green, 0.05);
  addText(slide, "Kirim", 10.42, 6.16, 0.45, 0.1, { fontSize: 9, bold: true, color: "FFFFFF", align: "center" });
}

function slideAdmin() {
  const slide = pptx.addSlide();
  addTopBar(slide, "Dashboard dan Verifikasi Admin", "Admin Dinas PU");
  addBrowser(slide, 0.75, 1.18, 11.85, 5.85);
  addText(slide, "Ringkasan Laporan", 1.2, 1.9, 2.2, 0.23, { fontSize: 16, bold: true, color: C.dark });
  [["18", "Total", C.blue, C.blue2], ["6", "Menunggu", C.amber, C.amber2], ["9", "Diterima", C.green, C.green2], ["3", "Ditolak", C.red, C.red2]].forEach((s, i) => {
    addCard(slide, 1.2 + i * 2.03, 2.35, 1.68, 0.78);
    addText(slide, s[0], 1.42 + i * 2.03, 2.55, 0.5, 0.22, { fontSize: 18, bold: true, color: s[2] });
    addText(slide, s[1], 1.98 + i * 2.03, 2.63, 0.78, 0.1, { fontSize: 8.2, color: C.muted });
  });
  addCard(slide, 1.2, 3.55, 6.95, 2.62);
  addText(slide, "Daftar laporan masuk", 1.45, 3.82, 1.8, 0.14, { fontSize: 11, bold: true, color: C.dark });
  [["Jl. Melati, lubang besar", "Menunggu", C.amber, C.amber2], ["Jl. Merdeka KM 3", "Diterima", C.green, C.green2], ["Jl. Pasar Lama", "Ditolak", C.red, C.red2]].forEach((r, i) => {
    const y = 4.25 + i * 0.55;
    slide.addShape(pptx.ShapeType.line, { x: 1.45, y, w: 6.45, h: 0, line: { color: C.line, width: 1 } });
    addText(slide, r[0], 1.48, y + 0.17, 2.5, 0.1, { fontSize: 8.4, bold: true, color: C.dark });
    addStatusPill(slide, r[1], 5.25, y + 0.09, 1.0, r[2], r[3]);
    addText(slide, "Lihat", 7.25, y + 0.17, 0.35, 0.1, { fontSize: 8, bold: true, color: C.blue });
  });
  addCard(slide, 8.55, 3.55, 2.9, 2.62);
  addText(slide, "Verifikasi", 8.82, 3.86, 1.1, 0.18, { fontSize: 13, bold: true, color: C.dark });
  addText(slide, "Admin memeriksa foto, lokasi, dan duplikasi laporan sebelum diteruskan ke petugas.", 8.84, 4.25, 2.08, 0.56, { fontSize: 8.7, color: C.muted, fit: "shrink" });
  addRound(slide, 8.84, 5.14, 1.05, 0.38, C.green, C.green, 0.05);
  addText(slide, "Terima", 9.08, 5.27, 0.55, 0.1, { fontSize: 8, bold: true, color: "FFFFFF", align: "center" });
  addRound(slide, 10.08, 5.14, 1.05, 0.38, C.red, C.red, 0.05);
  addText(slide, "Tolak", 10.34, 5.27, 0.5, 0.1, { fontSize: 8, bold: true, color: "FFFFFF", align: "center" });
}

function slideOfficer() {
  const slide = pptx.addSlide();
  addTopBar(slide, "Halaman Petugas Lapangan", "Petugas");
  addBrowser(slide, 0.75, 1.18, 11.85, 5.85);
  addText(slide, "Tugas Hari Ini", 1.22, 1.92, 1.9, 0.22, { fontSize: 17, bold: true, color: C.dark });
  addCard(slide, 1.22, 2.35, 4.25, 3.78);
  [["Jl. Merdeka KM 3", "Dalam Perbaikan"], ["Jl. Melati", "Ditugaskan"], ["Jl. Sudirman", "Ditugaskan"]].forEach((r, i) => {
    const y = 2.75 + i * 0.84;
    addRound(slide, 1.52, y, 3.65, 0.58, i === 0 ? C.amber2 : "F8FAFC", i === 0 ? "F9D989" : C.line, 0.05);
    addText(slide, r[0], 1.72, y + 0.16, 1.7, 0.13, { fontSize: 9.5, bold: true, color: C.dark });
    addText(slide, r[1], 3.9, y + 0.17, 0.86, 0.1, { fontSize: 7.8, bold: true, color: i === 0 ? C.amber : C.blue, align: "right" });
  });
  addCard(slide, 6.02, 2.35, 5.25, 3.78);
  addText(slide, "Detail Pekerjaan", 6.35, 2.72, 1.55, 0.16, { fontSize: 12.5, bold: true, color: C.dark });
  addText(slide, "Jl. Merdeka KM 3 - kerusakan berat", 6.35, 3.08, 2.6, 0.13, { fontSize: 9.2, bold: true, color: C.dark });
  addText(slide, "Catatan: lubang besar di sisi kanan jalan, perlu perbaikan aspal.", 6.35, 3.42, 3.2, 0.3, { fontSize: 8.5, color: C.muted, fit: "shrink" });
  addRound(slide, 6.35, 4.0, 1.35, 0.38, C.amber2, C.amber2, 0.05);
  addText(slide, "Dalam Perbaikan", 6.5, 4.14, 1.03, 0.09, { fontSize: 7.6, bold: true, color: C.amber, align: "center" });
  addRound(slide, 7.9, 4.0, 1.15, 0.38, C.green2, C.green2, 0.05);
  addText(slide, "Selesai", 8.2, 4.14, 0.55, 0.09, { fontSize: 7.8, bold: true, color: C.green, align: "center" });
  addRound(slide, 6.35, 4.72, 4.45, 0.58, "F8FAFC", C.line, 0.05);
  addText(slide, "Upload foto hasil perbaikan", 6.58, 4.92, 1.7, 0.11, { fontSize: 8.5, color: C.muted });
}

function slideStatusFlow() {
  const slide = pptx.addSlide();
  addSlideTitle(slide, "STATUS LAPORAN", "Status dibuat bertahap agar proses perbaikan mudah dipantau.", "Status ini dipakai oleh masyarakat, admin, dan petugas pada halaman masing-masing.");
  const nodes = [
    ["Menunggu Verifikasi", C.blue, C.blue2],
    ["Diterima", C.green, C.green2],
    ["Ditugaskan", C.green, C.green2],
    ["Dalam Perbaikan", C.amber, C.amber2],
    ["Selesai", C.green, C.green2],
  ];
  nodes.forEach((n, i) => {
    const x = 0.8 + i * 2.35;
    addRound(slide, x, 3.05, 1.7, 0.82, n[2], n[2], 0.08);
    addText(slide, n[0], x + 0.14, 3.33, 1.42, 0.16, { fontSize: 9.5, bold: true, color: n[1], align: "center", fit: "shrink" });
    if (i < nodes.length - 1) slide.addShape(pptx.ShapeType.rightArrow, { x: x + 1.82, y: 3.32, w: 0.34, h: 0.22, fill: { color: C.muted }, line: { color: C.muted } });
  });
  addRound(slide, 1.25, 5.05, 2.8, 0.64, C.red2, C.red2, 0.08);
  addText(slide, "Cabang alternatif: Ditolak", 1.55, 5.27, 2.2, 0.13, { fontSize: 10, bold: true, color: C.red, align: "center" });
  slide.addShape(pptx.ShapeType.line, { x: 1.65, y: 4.0, w: 0.85, h: 0.9, line: { color: C.red, width: 1.5, beginArrowType: "none", endArrowType: "triangle" } });
  addText(slide, "Jika laporan tidak valid, duplikat, atau lokasi tidak jelas.", 4.45, 5.18, 5.2, 0.24, { fontSize: 11, color: C.muted });
}

function slideComponents() {
  const slide = pptx.addSlide();
  addSlideTitle(slide, "KOMPONEN VISUAL", "Komponen desain disiapkan agar tampilan konsisten saat diedit di Canva.", "Gunakan warna status yang sama pada halaman dashboard, detail, dan riwayat laporan.");
  addCard(slide, 0.8, 2.28, 3.1, 3.75);
  addText(slide, "Warna status", 1.08, 2.6, 1.4, 0.18, { fontSize: 13, bold: true, color: C.dark });
  [["Menunggu", C.blue, C.blue2], ["Diterima / Selesai", C.green, C.green2], ["Dalam Perbaikan", C.amber, C.amber2], ["Ditolak", C.red, C.red2]].forEach((s, i) => {
    addStatusPill(slide, s[0], 1.1, 3.04 + i * 0.5, 1.6, s[1], s[2]);
  });
  addCard(slide, 4.25, 2.28, 3.55, 3.75);
  addText(slide, "Form laporan", 4.55, 2.6, 1.3, 0.18, { fontSize: 13, bold: true, color: C.dark });
  ["Judul", "Lokasi", "Tingkat kerusakan", "Foto wajib"].forEach((s, i) => {
    addRound(slide, 4.55, 3.02 + i * 0.52, 2.85, 0.34, "F8FAFC", C.line, 0.04);
    addText(slide, s, 4.72, 3.14 + i * 0.52, 1.3, 0.08, { fontSize: 8, color: C.muted });
  });
  addCard(slide, 8.15, 2.28, 3.95, 3.75);
  addText(slide, "Teknologi", 8.45, 2.6, 1.1, 0.18, { fontSize: 13, bold: true, color: C.dark });
  [["Frontend", "HTML, CSS, Bootstrap"], ["Backend", "Laravel"], ["Database", "MySQL"], ["Lokasi", "Google Maps API / GPS"]].forEach((r, i) => {
    const y = 3.02 + i * 0.52;
    addText(slide, r[0], 8.45, y + 0.08, 1.0, 0.1, { fontSize: 8, bold: true, color: C.muted });
    addText(slide, r[1], 9.45, y + 0.08, 1.95, 0.1, { fontSize: 8, color: C.dark });
    slide.addShape(pptx.ShapeType.line, { x: 8.45, y: y + 0.38, w: 3.15, h: 0, line: { color: C.line, width: 1 } });
  });
}

[slideCover, slideSitemap, slideLogin, slideCitizenDashboard, slideReportForm, slideAdmin, slideOfficer, slideStatusFlow, slideComponents].forEach(fn => fn());

function esc(s) {
  return String(s).replace(/&/g, "&amp;").replace(/"/g, "&quot;").replace(/</g, "&lt;").replace(/>/g, "&gt;");
}

function cell(id, value, x, y, w, h, style, parent = "1") {
  return `<mxCell id="${id}" value="${esc(value)}" style="${style}" vertex="1" parent="${parent}"><mxGeometry x="${x}" y="${y}" width="${w}" height="${h}" as="geometry"/></mxCell>`;
}

function edge(id, source, target, label = "") {
  return `<mxCell id="${id}" value="${esc(label)}" style="edgeStyle=orthogonalEdgeStyle;rounded=0;orthogonalLoop=1;jettySize=auto;html=1;endArrow=block;endFill=1;strokeColor=#475569;fontColor=#334155;fontSize=11;" edge="1" parent="1" source="${source}" target="${target}"><mxGeometry relative="1" as="geometry"/></mxCell>`;
}

function page(name, cells) {
  return `<diagram id="${esc(name).replace(/\s/g, "-")}" name="${esc(name)}"><mxGraphModel dx="1120" dy="720" grid="1" gridSize="10" guides="1" tooltips="1" connect="1" arrows="1" fold="1" page="1" pageScale="1" pageWidth="1169" pageHeight="827" math="0" shadow="0"><root><mxCell id="0"/><mxCell id="1" parent="0"/>${cells.join("")}</root></mxGraphModel></diagram>`;
}

const entityStyle = "rounded=1;whiteSpace=wrap;html=1;fillColor=#E8F0FF;strokeColor=#2563EB;fontColor=#17202A;fontStyle=1;";
const processStyle = "rounded=1;whiteSpace=wrap;html=1;fillColor=#DDF5EA;strokeColor=#1F9D65;fontColor=#17202A;fontStyle=1;";
const dataStyle = "shape=partialRectangle;whiteSpace=wrap;html=1;left=0;right=0;fillColor=#FFF7ED;strokeColor=#F59E0B;fontColor=#17202A;fontStyle=1;";

const contextCells = [
  cell("ctx-title", "DFD Context Diagram - FixMyRoad", 370, 30, 420, 40, "text;html=1;strokeColor=none;fillColor=none;fontSize=20;fontStyle=1;fontColor=#17202A;"),
  cell("ctx-masyarakat", "Masyarakat", 70, 180, 160, 70, entityStyle),
  cell("ctx-admin", "Admin Dinas PU", 70, 430, 160, 70, entityStyle),
  cell("ctx-system", "Sistem FixMyRoad", 455, 275, 245, 130, processStyle + "fontSize=18;"),
  cell("ctx-petugas", "Petugas Lapangan", 875, 180, 170, 70, entityStyle),
  cell("ctx-pemda", "Pemerintah Daerah", 875, 430, 170, 70, entityStyle),
  edge("ctx-e1", "ctx-masyarakat", "ctx-system", "Registrasi, login, laporan, foto, lokasi"),
  edge("ctx-e2", "ctx-system", "ctx-masyarakat", "Status dan riwayat laporan"),
  edge("ctx-e3", "ctx-admin", "ctx-system", "Verifikasi, penolakan, penugasan"),
  edge("ctx-e4", "ctx-system", "ctx-admin", "Data laporan dan dashboard"),
  edge("ctx-e5", "ctx-petugas", "ctx-system", "Update status, catatan, foto hasil"),
  edge("ctx-e6", "ctx-system", "ctx-petugas", "Tugas dan detail lokasi"),
  edge("ctx-e7", "ctx-system", "ctx-pemda", "Rekap laporan dan progress perbaikan"),
];

const level1Cells = [
  cell("l1-title", "DFD Level 1 - FixMyRoad", 405, 25, 350, 38, "text;html=1;strokeColor=none;fillColor=none;fontSize=20;fontStyle=1;fontColor=#17202A;"),
  cell("e-masyarakat", "Masyarakat", 35, 115, 135, 58, entityStyle),
  cell("e-admin", "Admin", 35, 350, 135, 58, entityStyle),
  cell("e-petugas", "Petugas", 980, 350, 135, 58, entityStyle),
  cell("p1", "1.0 Kelola Akun", 275, 95, 170, 70, processStyle),
  cell("p2", "2.0 Buat Laporan", 275, 225, 170, 70, processStyle),
  cell("p3", "3.0 Verifikasi Laporan", 520, 225, 190, 70, processStyle),
  cell("p4", "4.0 Penugasan Petugas", 760, 225, 190, 70, processStyle),
  cell("p5", "5.0 Update Perbaikan", 760, 365, 190, 70, processStyle),
  cell("p6", "6.0 Monitoring Status", 520, 500, 190, 70, processStyle),
  cell("d1", "D1 Users", 515, 100, 180, 45, dataStyle),
  cell("d2", "D2 Reports", 300, 515, 180, 45, dataStyle),
  cell("d3", "D3 Report Photos", 300, 600, 180, 45, dataStyle),
  cell("d4", "D4 Status Histories", 750, 515, 190, 45, dataStyle),
  cell("d5", "D5 Assignments", 750, 600, 190, 45, dataStyle),
  edge("l1-e1", "e-masyarakat", "p1", "Data registrasi/login"),
  edge("l1-e2", "p1", "d1", "Simpan/cek akun"),
  edge("l1-e3", "e-masyarakat", "p2", "Deskripsi, foto, lokasi"),
  edge("l1-e4", "p2", "d2", "Data laporan"),
  edge("l1-e5", "p2", "d3", "Foto kerusakan"),
  edge("l1-e6", "d2", "p3", "Laporan menunggu verifikasi"),
  edge("l1-e7", "e-admin", "p3", "Keputusan valid/tolak"),
  edge("l1-e8", "p3", "d4", "Status diterima/ditolak"),
  edge("l1-e9", "p3", "p4", "Laporan valid"),
  edge("l1-e10", "e-admin", "p4", "Pilih petugas"),
  edge("l1-e11", "p4", "d5", "Data penugasan"),
  edge("l1-e12", "p4", "e-petugas", "Tugas dan lokasi"),
  edge("l1-e13", "e-petugas", "p5", "Progress, catatan, foto hasil"),
  edge("l1-e14", "p5", "d4", "Riwayat status"),
  edge("l1-e15", "p5", "d3", "Foto hasil perbaikan"),
  edge("l1-e16", "d2", "p6", "Data laporan"),
  edge("l1-e17", "d4", "p6", "Riwayat status"),
  edge("l1-e18", "p6", "e-masyarakat", "Status laporan sendiri"),
  edge("l1-e19", "p6", "e-admin", "Dashboard laporan"),
];

const drawio = `<?xml version="1.0" encoding="UTF-8"?><mxfile host="app.diagrams.net" modified="2026-06-10T00:00:00.000Z" agent="Codex" version="24.7.17" type="device">${page("DFD Context", contextCells)}${page("DFD Level 1", level1Cells)}</mxfile>`;

(async () => {
  await pptx.writeFile({ fileName: pptxPath });
  fs.writeFileSync(drawioPath, drawio, "utf8");
  console.log(pptxPath);
  console.log(drawioPath);
})();
