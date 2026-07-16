const fs = require("fs");
const { dataDir, dataFile } = require("../config");
const { accounts, reports } = require("./seeds");

function ensureDataFile() {
  if (!fs.existsSync(dataDir)) fs.mkdirSync(dataDir, { recursive: true });
  if (!fs.existsSync(dataFile)) {
    writeData({ reports, users: accounts });
  }
}

function normalizeReport(report) {
  return {
    ...report,
    reporter: report.reporter === "Pengguna" ? "Warga Lain" : report.reporter,
    reporterEmail: report.reporterEmail || "warga@example.test"
  };
}

function readData() {
  ensureDataFile();
  const data = JSON.parse(fs.readFileSync(dataFile, "utf8"));
  return {
    users: data.users || accounts,
    reports: (data.reports || reports).map(normalizeReport)
  };
}

function writeData(data) {
  fs.writeFileSync(dataFile, JSON.stringify(data, null, 2));
}

module.exports = {
  ensureDataFile,
  readData,
  writeData
};
