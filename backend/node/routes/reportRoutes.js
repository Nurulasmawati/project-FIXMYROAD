const { readBody, sendJson } = require("../utils/http");
const { readData, writeData } = require("../data/store");
const { statusNotes } = require("../data/reportStatus");

async function handleReportRoutes(request, response, url) {
  if (request.method === "GET" && url.pathname === "/api/reports") {
    const role = url.searchParams.get("role");
    const email = url.searchParams.get("email");
    const officer = url.searchParams.get("officer");
    let reports = readData().reports;

    if (role === "citizen") {
      reports = email
        ? reports.filter((report) => report.reporterEmail === email)
        : [];
    }

    if (role === "officer" && officer) {
      reports = reports.filter((report) => report.officer === officer);
    }

    sendJson(response, 200, { data: reports });
    return true;
  }

  if (request.method === "POST" && url.pathname === "/api/reports") {
    const payload = await readBody(request);
    const required = ["title", "address", "severity", "description", "photoUrl"];
    const missing = required.some((field) => !String(payload[field] || "").trim());

    if (missing) {
      sendJson(response, 422, { message: "Data laporan belum lengkap." });
      return true;
    }

    const data = readData();
    const report = {
      id: `FMR-${Date.now().toString().slice(-5)}`,
      title: payload.title.trim(),
      address: payload.address.trim(),
      severity: payload.severity,
      status: "Menunggu Verifikasi",
      reporter: payload.reporter || "Pengguna",
      reporterEmail: payload.reporterEmail || "",
      date: "23 Jun 2026",
      description: payload.description.trim(),
      photoUrl: payload.photoUrl || "",
      photoName: payload.photoName || "",
      photoSource: payload.photoSource || "",
      officer: "-",
      history: ["Laporan dibuat oleh masyarakat"]
    };

    data.reports.unshift(report);
    writeData(data);
    sendJson(response, 201, { data: report });
    return true;
  }

  if (request.method === "PATCH" && url.pathname.startsWith("/api/reports/")) {
    const reportId = decodeURIComponent(url.pathname.split("/").pop());
    const payload = await readBody(request);
    const data = readData();
    const index = data.reports.findIndex((report) => report.id === reportId);

    if (index === -1) {
      sendJson(response, 404, { message: "Laporan tidak ditemukan." });
      return true;
    }

    if (!statusNotes[payload.status]) {
      sendJson(response, 422, { message: "Status tidak valid." });
      return true;
    }

    data.reports[index] = {
      ...data.reports[index],
      ...payload,
      history: [...data.reports[index].history, statusNotes[payload.status]]
    };
    writeData(data);
    sendJson(response, 200, { data: data.reports[index] });
    return true;
  }

  return false;
}

module.exports = {
  handleReportRoutes
};
