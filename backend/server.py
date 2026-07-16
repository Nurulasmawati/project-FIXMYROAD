from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlparse
import json
import mimetypes
import sqlite3
import time


ROOT = Path(__file__).resolve().parents[1]
FRONTEND_ROOT = ROOT / "frontend"
DB_PATH = ROOT / "database" / "fixmyroad.sqlite"
SCHEMA_PATH = ROOT / "database" / "schema.sql"


SEED_REPORTS = [
    {
        "id": "FMR-2401",
        "title": "Jalan berlubang dekat Pasar Renteng",
        "address": "Jl. Gajah Mada, Praya, Lombok Tengah",
        "severity": "Berat",
        "status": "Menunggu Verifikasi",
        "reporter": "Rina",
        "officer": "-",
        "description": "Lubang cukup besar di sisi kiri jalan dan berbahaya saat hujan karena tertutup air.",
        "history": ["Laporan dibuat oleh masyarakat"],
    },
    {
        "id": "FMR-2402",
        "title": "Aspal retak di jalur Kopang - Praya",
        "address": "Jl. Raya Kopang - Praya, Lombok Tengah",
        "severity": "Sedang",
        "status": "Dalam Perbaikan",
        "reporter": "Rina",
        "officer": "Tim Lapangan A",
        "description": "Aspal retak memanjang dan mulai membentuk lubang kecil di beberapa titik.",
        "history": [
            "Laporan dibuat",
            "Diverifikasi admin",
            "Ditugaskan ke Tim Lapangan A",
            "Petugas mulai perbaikan",
        ],
    },
    {
        "id": "FMR-2403",
        "title": "Bahu jalan amblas dekat akses Mandalika",
        "address": "Jl. Pariwisata Kuta Mandalika, Pujut, Lombok Tengah",
        "severity": "Ringan",
        "status": "Selesai",
        "reporter": "Rina",
        "officer": "Tim Lapangan B",
        "description": "Bahu jalan turun sekitar lima sentimeter dan mengganggu pengguna motor.",
        "history": ["Laporan dibuat", "Diverifikasi admin", "Dikerjakan petugas", "Perbaikan selesai"],
    },
]


def connect():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


def init_database():
    DB_PATH.parent.mkdir(exist_ok=True)
    with connect() as conn:
        conn.executescript(SCHEMA_PATH.read_text(encoding="utf-8"))
        columns = {row["name"] for row in conn.execute("PRAGMA table_info(reports)").fetchall()}
        if "photo_url" not in columns:
            conn.execute("ALTER TABLE reports ADD COLUMN photo_url TEXT NOT NULL DEFAULT ''")
        if "photo_name" not in columns:
            conn.execute("ALTER TABLE reports ADD COLUMN photo_name TEXT NOT NULL DEFAULT ''")
        if "photo_source" not in columns:
            conn.execute("ALTER TABLE reports ADD COLUMN photo_source TEXT NOT NULL DEFAULT ''")
        count = conn.execute("SELECT COUNT(*) FROM reports").fetchone()[0]
        if count:
            return

        users = [
            ("Rina", "rina@example.test", "masyarakat"),
            ("Admin Dinas PU", "adminfixmyroad@gmail.com", "admin"),
            ("Tim Lapangan A", "petugasfixmyroad@gmail.com", "petugas"),
        ]
        conn.executemany("INSERT OR IGNORE INTO users (name, email, role) VALUES (?, ?, ?)", users)

        for report in SEED_REPORTS:
            conn.execute(
                """
                INSERT INTO reports (id, title, address, severity, status, reporter, officer, description)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    report["id"],
                    report["title"],
                    report["address"],
                    report["severity"],
                    report["status"],
                    report["reporter"],
                    report["officer"],
                    report["description"],
                ),
            )
            conn.executemany(
                "INSERT INTO status_histories (report_id, status_note) VALUES (?, ?)",
                [(report["id"], note) for note in report["history"]],
            )


def report_rows():
    with connect() as conn:
        reports = conn.execute(
            """
            SELECT id, title, address, severity, status, reporter, officer, description,
                   photo_url AS photoUrl, photo_name AS photoName, photo_source AS photoSource,
                   strftime('%d-%m-%Y', created_at) AS date
            FROM reports
            ORDER BY created_at DESC, id DESC
            """
        ).fetchall()
        histories = conn.execute(
            """
            SELECT report_id, status_note
            FROM status_histories
            ORDER BY id ASC
            """
        ).fetchall()

    history_map = {}
    for row in histories:
        history_map.setdefault(row["report_id"], []).append(row["status_note"])

    return [
        {
            **dict(row),
            "date": format_date(row["date"]),
            "history": history_map.get(row["id"], []),
        }
        for row in reports
    ]


def format_date(value):
    if not value:
        return "23 Jun 2026"
    day, month, year = value.split("-")
    month_names = {
        "01": "Jan",
        "02": "Feb",
        "03": "Mar",
        "04": "Apr",
        "05": "Mei",
        "06": "Jun",
        "07": "Jul",
        "08": "Agu",
        "09": "Sep",
        "10": "Okt",
        "11": "Nov",
        "12": "Des",
    }
    return f"{int(day)} {month_names.get(month, month)} {year}"


def create_report(payload):
    required = ["title", "address", "severity", "description", "photoUrl"]
    missing = [field for field in required if not str(payload.get(field, "")).strip()]
    if missing:
        raise ValueError("Data laporan belum lengkap.")

    report_id = f"FMR-{int(time.time() * 1000) % 100000}"
    with connect() as conn:
        conn.execute(
            """
            INSERT INTO reports (
                id, title, address, severity, status, reporter, officer, description,
                photo_url, photo_name, photo_source
            )
            VALUES (?, ?, ?, ?, 'Menunggu Verifikasi', ?, '-', ?, ?, ?, ?)
            """,
            (
                report_id,
                payload["title"].strip(),
                payload["address"].strip(),
                payload["severity"],
                payload.get("reporter", "Pengguna").strip() or "Pengguna",
                payload["description"].strip(),
                payload.get("photoUrl", ""),
                payload.get("photoName", ""),
                payload.get("photoSource", ""),
            ),
        )
        conn.execute(
            "INSERT INTO status_histories (report_id, status_note) VALUES (?, ?)",
            (report_id, "Laporan dibuat oleh masyarakat"),
        )

    return next(report for report in report_rows() if report["id"] == report_id)


def update_report(report_id, payload):
    allowed_statuses = {
        "Diterima": "Laporan diterima admin",
        "Ditugaskan": "Laporan ditugaskan ke petugas",
        "Ditolak": "Laporan ditolak admin",
        "Dalam Perbaikan": "Petugas mulai perbaikan",
        "Selesai": "Perbaikan selesai",
    }
    status = payload.get("status")
    if status not in allowed_statuses:
        raise ValueError("Status tidak valid.")

    officer = payload.get("officer")
    with connect() as conn:
        current = conn.execute("SELECT id FROM reports WHERE id = ?", (report_id,)).fetchone()
        if not current:
            raise LookupError("Laporan tidak ditemukan.")

        if officer is None:
            conn.execute("UPDATE reports SET status = ? WHERE id = ?", (status, report_id))
        else:
            conn.execute("UPDATE reports SET status = ?, officer = ? WHERE id = ?", (status, officer, report_id))

        conn.execute(
            "INSERT INTO status_histories (report_id, status_note) VALUES (?, ?)",
            (report_id, allowed_statuses[status]),
        )

    return next(report for report in report_rows() if report["id"] == report_id)


class FixMyRoadHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        parsed = urlparse(self.path)
        if parsed.path == "/api/reports":
            self.send_json({"data": report_rows()})
            return
        self.serve_static(parsed.path)

    def do_POST(self):
        if self.path != "/api/reports":
            self.send_error_json(404, "Endpoint tidak ditemukan.")
            return
        try:
            report = create_report(self.read_json())
            self.send_json({"data": report}, status=201)
        except ValueError as error:
            self.send_error_json(422, str(error))

    def do_PATCH(self):
        parts = self.path.strip("/").split("/")
        if len(parts) != 3 or parts[:2] != ["api", "reports"]:
            self.send_error_json(404, "Endpoint tidak ditemukan.")
            return
        try:
            report = update_report(parts[2], self.read_json())
            self.send_json({"data": report})
        except LookupError as error:
            self.send_error_json(404, str(error))
        except ValueError as error:
            self.send_error_json(422, str(error))

    def read_json(self):
        length = int(self.headers.get("Content-Length", 0))
        raw = self.rfile.read(length).decode("utf-8") if length else "{}"
        return json.loads(raw)

    def send_json(self, payload, status=200):
        body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def send_error_json(self, status, message):
        self.send_json({"message": message}, status=status)

    def serve_static(self, url_path):
        safe_path = "index.html" if url_path in ("", "/") else url_path.lstrip("/")
        file_path = (FRONTEND_ROOT / safe_path).resolve()
        if FRONTEND_ROOT not in file_path.parents and file_path != FRONTEND_ROOT:
            self.send_error(403)
            return
        if not file_path.exists() or file_path.is_dir():
            self.send_error(404)
            return

        content_type = mimetypes.guess_type(file_path.name)[0] or "application/octet-stream"
        body = file_path.read_bytes()
        self.send_response(200)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, format, *args):
        return


if __name__ == "__main__":
    init_database()
    server = ThreadingHTTPServer(("127.0.0.1", 8000), FixMyRoadHandler)
    print("FixMyRoad berjalan di http://127.0.0.1:8000")
    server.serve_forever()
