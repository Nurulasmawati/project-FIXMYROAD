const accounts = [
  {
    name: "Rina",
    email: "rina@example.test",
    password: "123456",
    role: "citizen",
    roleLabel: "Masyarakat"
  },
  {
    name: "Warga Lain",
    email: "warga@example.test",
    password: "123456",
    role: "citizen",
    roleLabel: "Masyarakat"
  },
  {
    name: "Admin Dinas PUPR Lombok Tengah",
    email: "adminfixmyroad@gmail.com",
    password: "123456",
    role: "admin",
    roleLabel: "Admin"
  },
  {
    name: "Tim Lapangan A",
    email: "petugasfixmyroad@gmail.com",
    password: "123456",
    role: "officer",
    roleLabel: "Petugas"
  }
];

const roleLabels = {
  citizen: "Masyarakat",
  admin: "Admin",
  officer: "Petugas"
};

const reports = [
  {
    id: "FMR-2401",
    title: "Jalan berlubang dekat Pasar Renteng",
    address: "Jl. Gajah Mada, Praya, Lombok Tengah",
    severity: "Berat",
    status: "Menunggu Verifikasi",
    reporter: "Rina",
    reporterEmail: "rina@example.test",
    date: "23 Jun 2026",
    description: "Lubang cukup besar di sisi kiri jalan dan berbahaya saat hujan karena tertutup air.",
    officer: "-",
    history: ["Laporan dibuat oleh masyarakat"]
  },
  {
    id: "FMR-2402",
    title: "Aspal retak di jalur Kopang - Praya",
    address: "Jl. Raya Kopang - Praya, Lombok Tengah",
    severity: "Sedang",
    status: "Dalam Perbaikan",
    reporter: "Warga Lain",
    reporterEmail: "warga@example.test",
    date: "22 Jun 2026",
    description: "Aspal retak memanjang dan mulai membentuk lubang kecil di beberapa titik.",
    officer: "Tim Lapangan A",
    history: ["Laporan dibuat", "Diverifikasi admin", "Ditugaskan ke Tim Lapangan A", "Petugas mulai perbaikan"]
  },
  {
    id: "FMR-2403",
    title: "Bahu jalan amblas dekat akses Mandalika",
    address: "Jl. Pariwisata Kuta Mandalika, Pujut, Lombok Tengah",
    severity: "Ringan",
    status: "Selesai",
    reporter: "Warga Lain",
    reporterEmail: "warga@example.test",
    date: "20 Jun 2026",
    description: "Bahu jalan turun sekitar lima sentimeter dan mengganggu pengguna motor.",
    officer: "Tim Lapangan B",
    history: ["Laporan dibuat", "Diverifikasi admin", "Dikerjakan petugas", "Perbaikan selesai"]
  }
];

module.exports = {
  accounts,
  reports,
  roleLabels
};
