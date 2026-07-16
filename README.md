# FixMyRoad

Aplikasi web pelaporan jalan rusak berbasis role. Frontend sekarang memakai Vue dan setiap fitur dipisah ke folder sendiri supaya kode lebih mudah dicari.

## Struktur Utama

- `frontend/index.html`: halaman utama Vue.
- `frontend/src/App.js`: pengatur login, role, data laporan, dan perpindahan menu.
- `frontend/src/core/`: helper API dan local storage.
- `frontend/src/data/`: data awal dan data master.
- `frontend/src/features/auth/`: tampilan login dan daftar.
- `frontend/src/features/dashboard/`: dashboard dan detail laporan.
- `frontend/src/features/reports/`: form buat laporan.
- `frontend/src/features/admin/`: verifikasi dan penugasan admin.
- `frontend/src/features/officer/`: tugas petugas lapangan.
- `frontend/src/features/master/`: data master.
- `frontend/src/features/transactions/`: alur transaksi laporan.
- `frontend/src/features/summary/`: rekap laporan.
- `frontend/src/shared/`: komponen yang dipakai banyak fitur.
- `backend/node/`: backend Node.js yang sudah dipisah per route, data, dan helper.

## Cara Menjalankan

Jalankan dari folder proyek:

```powershell
npm run dev
```

Lalu buka:

```text
http://127.0.0.1:8000
```

Backend tidak perlu `npm install` karena server memakai modul bawaan Node.js. Frontend memakai Vue dari CDN di `frontend/index.html`.

## Akun Login Demo

Gunakan salah satu akun ini:

```text
Masyarakat : rina@example.test / 123456
Admin      : adminfixmyroad@gmail.com / 123456
Petugas    : petugasfixmyroad@gmail.com / 123456
```

Setelah login, menu akan menyesuaikan role:

- Masyarakat: Dashboard dan Buat Laporan.
- Admin: Dashboard, Admin, Data Master, Transaksi, dan Laporan.
- Petugas: Dashboard, Petugas, dan Transaksi.

## Endpoint Backend

- `POST /api/auth/login` login akun.
- `POST /api/auth/register` daftar akun masyarakat.
- `GET /api/users` menampilkan user tanpa password.
- `GET /api/reports` menampilkan semua laporan.
- `POST /api/reports` membuat laporan baru.
- `PATCH /api/reports/{id}` mengubah status laporan.

Database otomatis dibuat di `database/fixmyroad.sqlite` saat server pertama kali dijalankan.

## Catatan Untuk XAMPP/phpMyAdmin

Kalau XAMPP sudah normal, import file:

```text
database/phpmyadmin_fixmyroad.sql
```

File itu sudah berisi struktur database MySQL lengkap untuk Data Master, Data Transaksi, dan Laporan.
