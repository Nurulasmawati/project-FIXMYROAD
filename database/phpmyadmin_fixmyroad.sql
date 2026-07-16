CREATE DATABASE IF NOT EXISTS fixmyroad
  CHARACTER SET utf8mb4
  COLLATE utf8mb4_unicode_ci;

USE fixmyroad;

DROP TABLE IF EXISTS status_histories;
DROP TABLE IF EXISTS assignments;
DROP TABLE IF EXISTS report_photos;
DROP TABLE IF EXISTS reports;
DROP TABLE IF EXISTS damage_categories;
DROP TABLE IF EXISTS areas;
DROP TABLE IF EXISTS users;

CREATE TABLE users (
  id INT AUTO_INCREMENT PRIMARY KEY,
  name VARCHAR(100) NOT NULL,
  email VARCHAR(120) NOT NULL UNIQUE,
  password VARCHAR(255) NOT NULL,
  role ENUM('masyarakat', 'admin', 'petugas') NOT NULL,
  phone VARCHAR(30) NULL,
  address TEXT NULL,
  status ENUM('aktif', 'nonaktif') NOT NULL DEFAULT 'aktif',
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
);

CREATE TABLE areas (
  id INT AUTO_INCREMENT PRIMARY KEY,
  name VARCHAR(100) NOT NULL,
  coordinator VARCHAR(100) NOT NULL,
  status ENUM('aktif', 'nonaktif') NOT NULL DEFAULT 'aktif',
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
);

CREATE TABLE damage_categories (
  id INT AUTO_INCREMENT PRIMARY KEY,
  name ENUM('Ringan', 'Sedang', 'Berat') NOT NULL UNIQUE,
  priority VARCHAR(50) NOT NULL,
  sla_days INT NOT NULL,
  description TEXT NULL,
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
);

CREATE TABLE reports (
  id VARCHAR(20) PRIMARY KEY,
  user_id INT NULL,
  area_id INT NULL,
  category_id INT NULL,
  title VARCHAR(180) NOT NULL,
  address TEXT NOT NULL,
  latitude DECIMAL(10, 7) NULL,
  longitude DECIMAL(10, 7) NULL,
  severity ENUM('Ringan', 'Sedang', 'Berat') NOT NULL,
  status ENUM(
    'Menunggu Verifikasi',
    'Diterima',
    'Ditugaskan',
    'Dalam Perbaikan',
    'Selesai',
    'Ditolak'
  ) NOT NULL DEFAULT 'Menunggu Verifikasi',
  description TEXT NOT NULL,
  rejection_reason TEXT NULL,
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
  CONSTRAINT fk_reports_user FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE SET NULL,
  CONSTRAINT fk_reports_area FOREIGN KEY (area_id) REFERENCES areas(id) ON DELETE SET NULL,
  CONSTRAINT fk_reports_category FOREIGN KEY (category_id) REFERENCES damage_categories(id) ON DELETE SET NULL,
  INDEX idx_reports_status (status),
  INDEX idx_reports_severity (severity),
  INDEX idx_reports_created_at (created_at)
);

CREATE TABLE report_photos (
  id INT AUTO_INCREMENT PRIMARY KEY,
  report_id VARCHAR(20) NOT NULL,
  photo_path VARCHAR(255) NOT NULL,
  photo_type ENUM('kerusakan', 'hasil_perbaikan') NOT NULL DEFAULT 'kerusakan',
  uploaded_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  CONSTRAINT fk_report_photos_report FOREIGN KEY (report_id) REFERENCES reports(id) ON DELETE CASCADE
);

CREATE TABLE assignments (
  id INT AUTO_INCREMENT PRIMARY KEY,
  report_id VARCHAR(20) NOT NULL,
  officer_id INT NOT NULL,
  assigned_by INT NULL,
  note TEXT NULL,
  assigned_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  finished_at TIMESTAMP NULL,
  CONSTRAINT fk_assignments_report FOREIGN KEY (report_id) REFERENCES reports(id) ON DELETE CASCADE,
  CONSTRAINT fk_assignments_officer FOREIGN KEY (officer_id) REFERENCES users(id) ON DELETE CASCADE,
  CONSTRAINT fk_assignments_admin FOREIGN KEY (assigned_by) REFERENCES users(id) ON DELETE SET NULL
);

CREATE TABLE status_histories (
  id INT AUTO_INCREMENT PRIMARY KEY,
  report_id VARCHAR(20) NOT NULL,
  status VARCHAR(60) NOT NULL,
  status_note TEXT NOT NULL,
  changed_by INT NULL,
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  CONSTRAINT fk_status_histories_report FOREIGN KEY (report_id) REFERENCES reports(id) ON DELETE CASCADE,
  CONSTRAINT fk_status_histories_user FOREIGN KEY (changed_by) REFERENCES users(id) ON DELETE SET NULL,
  INDEX idx_status_histories_report_id (report_id)
);

INSERT INTO users (name, email, password, role, phone, address) VALUES
('Rina', 'rina@example.test', '$2y$10$contohpasswordhashmasyarakat', 'masyarakat', '081234567890', 'Praya, Lombok Tengah'),
('Admin Dinas PUPR Lombok Tengah', 'adminfixmyroad@gmail.com', '$2y$10$contohpasswordhashadmin', 'admin', '081111111111', 'Kantor Dinas PUPR Lombok Tengah'),
('Tim Lapangan A', 'petugasfixmyroad@gmail.com', '$2y$10$contohpasswordhashpetugas', 'petugas', '082222222222', 'Praya'),
('Tim Lapangan B', 'petugas-b@example.test', '$2y$10$contohpasswordhashpetugas', 'petugas', '083333333333', 'Pujut');

INSERT INTO areas (name, coordinator, status) VALUES
('Praya', 'UPT Jalan Tengah', 'aktif'),
('Pujut', 'UPT Kawasan Selatan', 'aktif'),
('Kopang', 'UPT Kawasan Utara', 'aktif'),
('Jonggat', 'UPT Kawasan Barat', 'aktif'),
('Batukliang', 'UPT Kawasan Utara', 'aktif');

INSERT INTO damage_categories (name, priority, sla_days, description) VALUES
('Ringan', 'Normal', 7, 'Kerusakan kecil yang belum menghambat lalu lintas.'),
('Sedang', 'Prioritas', 3, 'Kerusakan mulai mengganggu pengguna jalan.'),
('Berat', 'Mendesak', 1, 'Kerusakan berbahaya dan perlu penanganan cepat.');

INSERT INTO reports (
  id, user_id, area_id, category_id, title, address, latitude, longitude,
  severity, status, description
) VALUES
('FMR-2401', 1, 1, 3, 'Jalan berlubang dekat Pasar Renteng', 'Jl. Gajah Mada, Praya, Lombok Tengah', -8.7052000, 116.2706000, 'Berat', 'Menunggu Verifikasi', 'Lubang cukup besar di sisi kiri jalan dan berbahaya saat hujan karena tertutup air.'),
('FMR-2402', 1, 3, 2, 'Aspal retak di jalur Kopang - Praya', 'Jl. Raya Kopang - Praya, Lombok Tengah', -8.6339000, 116.3512000, 'Sedang', 'Dalam Perbaikan', 'Aspal retak memanjang dan mulai membentuk lubang kecil di beberapa titik.'),
('FMR-2403', 1, 2, 1, 'Bahu jalan amblas dekat akses Mandalika', 'Jl. Pariwisata Kuta Mandalika, Pujut, Lombok Tengah', -8.8952000, 116.2859000, 'Ringan', 'Selesai', 'Bahu jalan turun sekitar lima sentimeter dan mengganggu pengguna motor.');

INSERT INTO assignments (report_id, officer_id, assigned_by, note, finished_at) VALUES
('FMR-2402', 3, 2, 'Prioritaskan jalur utama.', NULL),
('FMR-2403', 4, 2, 'Perbaikan bahu jalan selesai.', CURRENT_TIMESTAMP);

INSERT INTO status_histories (report_id, status, status_note, changed_by) VALUES
('FMR-2401', 'Menunggu Verifikasi', 'Laporan dibuat oleh masyarakat', 1),
('FMR-2402', 'Menunggu Verifikasi', 'Laporan dibuat oleh masyarakat', 1),
('FMR-2402', 'Diterima', 'Laporan diterima admin', 2),
('FMR-2402', 'Ditugaskan', 'Laporan ditugaskan ke Tim Lapangan A', 2),
('FMR-2402', 'Dalam Perbaikan', 'Petugas mulai perbaikan', 3),
('FMR-2403', 'Menunggu Verifikasi', 'Laporan dibuat oleh masyarakat', 1),
('FMR-2403', 'Diterima', 'Laporan diterima admin', 2),
('FMR-2403', 'Ditugaskan', 'Laporan ditugaskan ke Tim Lapangan B', 2),
('FMR-2403', 'Selesai', 'Perbaikan selesai', 4);
