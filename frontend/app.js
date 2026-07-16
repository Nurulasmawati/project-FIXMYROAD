const API_BASE = `${window.location.origin}/api`;
const STORAGE_KEY = "fixmyroad_reports_v1";
const AUTH_KEY = "fixmyroad_current_user_v1";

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

const seedReports = [
  {
    id: "FMR-2401",
    title: "Jalan berlubang dekat Pasar Renteng",
    address: "Jl. Gajah Mada, Praya, Lombok Tengah",
    severity: "Berat",
    status: "Menunggu Verifikasi",
    reporter: "Warga Lain",
    reporterEmail: "warga@example.test",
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
    reporter: "Rina",
    reporterEmail: "rina@example.test",
    date: "20 Jun 2026",
    description: "Bahu jalan turun sekitar lima sentimeter dan mengganggu pengguna motor.",
    officer: "Tim Lapangan B",
    history: ["Laporan dibuat", "Diverifikasi admin", "Dikerjakan petugas", "Perbaikan selesai"]
  }
];

let reports = [];
let selectedId = "";
let currentUser = null;
let activeRole = "";
let activeFilter = "all";
let apiEnabled = window.location.protocol.startsWith("http");

const viewMap = {
  dashboard: document.querySelector("#dashboardView"),
  report: document.querySelector("#reportView"),
  admin: document.querySelector("#adminView"),
  officer: document.querySelector("#officerView"),
  master: document.querySelector("#masterView"),
  transaction: document.querySelector("#transactionView"),
  summary: document.querySelector("#summaryView")
};

const defaultViewByRole = {
  citizen: "dashboard",
  admin: "admin",
  officer: "officer"
};

const allowedViewsByRole = {
  citizen: ["dashboard", "report"],
  admin: ["dashboard", "admin", "master", "transaction", "summary"],
  officer: ["dashboard", "officer", "transaction"]
};

const masterData = {
  users: [
    ["Rina", "Masyarakat", "Aktif"],
    ["Warga Lain", "Masyarakat", "Aktif"],
    ["Admin Dinas PUPR Lombok Tengah", "Admin", "Aktif"],
    ["Tim Lapangan A", "Petugas", "Aktif"]
  ],
  officers: [
    ["Tim Lapangan A", "Praya", "2 tugas"],
    ["Tim Lapangan B", "Pujut", "1 tugas"],
    ["Tim Darurat", "Semua wilayah", "Siaga"]
  ],
  categories: [
    ["Ringan", "7 hari", "Normal"],
    ["Sedang", "3 hari", "Prioritas"],
    ["Berat", "1 hari", "Mendesak"]
  ],
  areas: [
    ["Praya", "UPT Jalan Tengah", "Aktif"],
    ["Pujut", "UPT Kawasan Selatan", "Aktif"],
    ["Kopang", "UPT Kawasan Utara", "Aktif"]
  ]
};

function fallbackReports() {
  const saved = localStorage.getItem(STORAGE_KEY);
  if (!saved) return [...seedReports];

  try {
    return JSON.parse(saved);
  } catch {
    return [...seedReports];
  }
}

function saveFallbackReports() {
  localStorage.setItem(STORAGE_KEY, JSON.stringify(reports));
}

function localAccounts() {
  const saved = localStorage.getItem("fixmyroad_registered_accounts_v1");
  if (!saved) return [...accounts];

  try {
    const registered = JSON.parse(saved);
    return [...accounts, ...registered];
  } catch {
    return [...accounts];
  }
}

function saveLocalAccount(account) {
  const saved = localStorage.getItem("fixmyroad_registered_accounts_v1");
  const registered = saved ? JSON.parse(saved) : [];
  registered.push(account);
  localStorage.setItem("fixmyroad_registered_accounts_v1", JSON.stringify(registered));
}

function addLoginOption(account) {
  const select = document.querySelector("#loginEmail");
  if ([...select.options].some((option) => option.value === account.email)) return;

  const option = document.createElement("option");
  option.value = account.email;
  option.textContent = `${account.roleLabel} - ${account.email}`;
  select.appendChild(option);
}

function refreshLoginOptions() {
  localAccounts().forEach(addLoginOption);
}

async function loadUsers() {
  if (!apiEnabled) {
    refreshLoginOptions();
    return;
  }

  try {
    const users = await apiRequest("/users");
    users.forEach(addLoginOption);
  } catch {
    refreshLoginOptions();
  }
}

function normalizeReports(items) {
  return items.map((report) => ({
    ...report,
    reporter: report.reporter === "Pengguna" ? "Warga Lain" : report.reporter,
    reporterEmail: report.reporterEmail || "warga@example.test"
  }));
}

function reportsForCurrentRole() {
  if (activeRole === "citizen" && currentUser) {
    return reports.filter((report) => report.reporterEmail === currentUser.email);
  }

  if (activeRole === "officer" && currentUser) {
    return reports.filter((report) => report.officer === currentUser.name);
  }

  return reports;
}

async function apiRequest(path, options = {}) {
  const response = await fetch(`${API_BASE}${path}`, {
    headers: {
      "Content-Type": "application/json",
      ...options.headers
    },
    ...options
  });

  const payload = await response.json();
  if (!response.ok) throw new Error(payload.message || "Permintaan gagal.");
  return payload.data;
}

async function loadReports() {
  if (!apiEnabled) {
    reports = normalizeReports(fallbackReports());
    selectedId = reportsForCurrentRole()[0]?.id || "";
    renderAll();
    return;
  }

  try {
    const params = currentUser
      ? `?role=${encodeURIComponent(currentUser.role)}&email=${encodeURIComponent(currentUser.email)}&officer=${encodeURIComponent(currentUser.name)}`
      : "";
    reports = normalizeReports(await apiRequest(`/reports${params}`));
  } catch {
    apiEnabled = false;
    reports = normalizeReports(fallbackReports());
    showToast("Backend belum aktif, aplikasi memakai data lokal sementara.");
  }

  selectedId = reportsForCurrentRole()[0]?.id || "";
  renderAll();
}

function statusClass(status) {
  const map = {
    "Menunggu Verifikasi": "pending",
    Diterima: "accepted",
    Ditugaskan: "assigned",
    "Dalam Perbaikan": "progress",
    Selesai: "done",
    Ditolak: "rejected"
  };

  return map[status] || "pending";
}

function renderStats() {
  const scopedReports = reportsForCurrentRole();
  document.querySelector("#statTotal").textContent = scopedReports.length;
  document.querySelector("#statPending").textContent = scopedReports.filter((item) => item.status === "Menunggu Verifikasi").length;
  document.querySelector("#statProgress").textContent = scopedReports.filter((item) => ["Diterima", "Ditugaskan", "Dalam Perbaikan"].includes(item.status)).length;
  document.querySelector("#statDone").textContent = scopedReports.filter((item) => item.status === "Selesai").length;
}

function renderReportList() {
  const list = document.querySelector("#reportList");
  const scopedReports = reportsForCurrentRole();
  const visibleReports = activeFilter === "all"
    ? scopedReports
    : scopedReports.filter((item) => item.status === activeFilter);

  if (!visibleReports.length) {
    list.innerHTML = `<article class="report-card"><h3>Tidak ada laporan</h3><p class="meta-row">Coba pilih filter status lain.</p></article>`;
    renderDetail(null);
    return;
  }

  if (!visibleReports.some((item) => item.id === selectedId)) {
    selectedId = visibleReports[0].id;
  }

  list.innerHTML = visibleReports.map((report) => `
    <button class="report-card ${report.id === selectedId ? "is-selected" : ""}" data-select="${report.id}" type="button">
      <header>
        <div>
          <h3>${report.title}</h3>
          <div class="meta-row">
            <span>${report.id}</span>
            <span>${report.address}</span>
            <span>${report.severity}</span>
          </div>
        </div>
        <span class="pill ${statusClass(report.status)}">${report.status}</span>
      </header>
    </button>
  `).join("");

  renderDetail(scopedReports.find((item) => item.id === selectedId));
}

function renderDetail(report) {
  const detail = document.querySelector("#detailPanel");
  if (!report) {
    detail.innerHTML = `<h3>Belum ada detail</h3><p>Pilih laporan untuk melihat alur status.</p>`;
    return;
  }

  detail.innerHTML = `
    <header>
      <div>
        <h3>${report.title}</h3>
        <div class="meta-row">
          <span>${report.date}</span>
          <span>${report.address}</span>
        </div>
      </div>
      <span class="pill ${statusClass(report.status)}">${report.status}</span>
    </header>
    <p>${report.description}</p>
    <div class="meta-row">
      ${activeRole === "admin" ? `<span>Pelapor: ${report.reporter}</span>` : ""}
      <span>Petugas: ${report.officer}</span>
      <span>Tingkat: ${report.severity}</span>
    </div>
    <div class="timeline">
      ${report.history.map((step) => `
        <div class="timeline-item">
          <strong>${step}</strong>
          <small>${report.date}</small>
        </div>
      `).join("")}
    </div>
  `;
}

function renderAdminBoard() {
  const board = document.querySelector("#adminBoard");
  board.innerHTML = reports.map((report) => `
    <article class="admin-item">
      <header>
        <div>
          <h3>${report.title}</h3>
          <div class="meta-row">
            <span>${report.id}</span>
            <span>${report.severity}</span>
          </div>
        </div>
        <span class="pill ${statusClass(report.status)}">${report.status}</span>
      </header>
      <p>${report.address}</p>
      <div class="action-row">
        <button class="small-btn" data-action="accept" data-id="${report.id}" type="button">Terima</button>
        <button class="small-btn" data-action="assign" data-id="${report.id}" type="button">Tugaskan</button>
        <button class="danger-btn" data-action="reject" data-id="${report.id}" type="button">Tolak</button>
      </div>
    </article>
  `).join("");
}

function renderOfficerBoard() {
  const board = document.querySelector("#officerBoard");
  const tasks = reports.filter((report) => (
    ["Ditugaskan", "Dalam Perbaikan", "Selesai"].includes(report.status)
    && (!currentUser || report.officer === currentUser.name)
  ));

  if (!tasks.length) {
    board.innerHTML = `<article class="task-item"><h3>Belum ada tugas</h3><p>Tugas muncul setelah admin menugaskan laporan.</p></article>`;
    return;
  }

  board.innerHTML = tasks.map((report) => `
    <article class="task-item">
      <header>
        <div>
          <h3>${report.title}</h3>
          <div class="meta-row">
            <span>${report.address}</span>
            <span>${report.officer}</span>
          </div>
        </div>
        <span class="pill ${statusClass(report.status)}">${report.status}</span>
      </header>
      <p>${report.description}</p>
      <div class="action-row">
        <button class="small-btn" data-action="progress" data-id="${report.id}" type="button">Mulai perbaikan</button>
        <button class="primary-btn" data-action="done" data-id="${report.id}" type="button">Selesai</button>
      </div>
    </article>
  `).join("");
}

function renderMasterData() {
  const renderRows = (selector, rows) => {
    document.querySelector(selector).innerHTML = rows.map((row) => `
      <tr>
        <td>${row[0]}</td>
        <td>${row[1]}</td>
        <td>${row[2]}</td>
      </tr>
    `).join("");
  };

  renderRows("#userRows", masterData.users);
  renderRows("#officerRows", masterData.officers);
  renderRows("#categoryRows", masterData.categories);
  renderRows("#areaRows", masterData.areas);
}

function renderTransactions() {
  const lanes = [
    "Menunggu Verifikasi",
    "Diterima",
    "Ditugaskan",
    "Dalam Perbaikan",
    "Selesai"
  ];

  document.querySelector("#transactionBoard").innerHTML = lanes.map((status) => {
    const laneReports = reports.filter((report) => report.status === status);
    return `
      <section class="transaction-lane">
        <h3>${status}</h3>
        ${laneReports.length ? laneReports.map((report) => `
          <article class="transaction-card">
            <strong>${report.title}</strong>
            <small>${report.id}</small>
            <small>${report.address}</small>
          </article>
        `).join("") : `<article class="transaction-card"><small>Belum ada data.</small></article>`}
      </section>
    `;
  }).join("");
}

function renderSummary() {
  const statuses = ["Menunggu Verifikasi", "Diterima", "Ditugaskan", "Dalam Perbaikan", "Selesai", "Ditolak"];
  const total = reports.length || 1;
  document.querySelector("#summaryTotal").textContent = `${reports.length} laporan`;
  document.querySelector("#statusChart").innerHTML = statuses.map((status) => {
    const count = reports.filter((report) => report.status === status).length;
    const width = Math.max(4, Math.round((count / total) * 100));
    return `
      <div class="bar-row">
        <strong>${status}</strong>
        <div class="bar-track"><div class="bar-fill" style="width:${width}%"></div></div>
        <span>${count}</span>
      </div>
    `;
  }).join("");

  const severities = ["Berat", "Sedang", "Ringan"];
  document.querySelector("#priorityList").innerHTML = severities.map((severity) => {
    const count = reports.filter((report) => report.severity === severity).length;
    return `
      <div class="priority-item">
        <strong>${severity}</strong>
        <span>${count} laporan</span>
      </div>
    `;
  }).join("");
}

function renderAll() {
  renderStats();
  renderReportList();
  renderAdminBoard();
  renderOfficerBoard();
  renderMasterData();
  renderTransactions();
  renderSummary();
}

function canAccess(view) {
  return allowedViewsByRole[activeRole]?.includes(view);
}

function setView(view) {
  if (!canAccess(view)) {
    showToast("Menu ini tidak tersedia untuk role yang sedang login.");
    view = defaultViewByRole[activeRole] || "dashboard";
  }

  Object.entries(viewMap).forEach(([key, element]) => {
    element.classList.toggle("is-visible", key === view);
  });

  document.querySelectorAll(".nav-item").forEach((button) => {
    button.classList.toggle("is-active", button.dataset.view === view);
  });
}

function setRole(role) {
  activeRole = role;
  document.querySelectorAll(".nav-item").forEach((button) => {
    const access = button.dataset.access.split(",");
    button.classList.toggle("is-hidden", !access.includes(role));
  });

  setView(defaultViewByRole[role] || "dashboard");
}

function showApp(user) {
  currentUser = user;
  localStorage.setItem(AUTH_KEY, JSON.stringify(user));
  document.querySelector("#loginScreen").classList.add("is-hidden");
  document.querySelector("#appShell").classList.remove("is-hidden");
  document.querySelector("#currentUserName").textContent = user.name;
  document.querySelector("#currentUserRole").textContent = user.roleLabel;
  setRole(user.role);
  loadReports();
}

function showLogin() {
  currentUser = null;
  activeRole = "";
  localStorage.removeItem(AUTH_KEY);
  document.querySelector("#appShell").classList.add("is-hidden");
  document.querySelector("#loginScreen").classList.remove("is-hidden");
}

function initAuth() {
  const saved = localStorage.getItem(AUTH_KEY);
  if (!saved) {
    showLogin();
    return;
  }

  try {
    const user = JSON.parse(saved);
    if (!localAccounts().some((account) => account.email === user.email && account.role === user.role)) {
      showLogin();
      return;
    }
    showApp(user);
  } catch {
    showLogin();
  }
}

async function createReport(data) {
  if (!currentUser || activeRole !== "citizen") {
    showToast("Silakan login sebagai masyarakat untuk mengirim laporan.");
    return null;
  }

  const reportPayload = {
    ...data,
    reporter: currentUser.name,
    reporterEmail: currentUser.email
  };

  if (apiEnabled) {
    try {
      const report = await apiRequest("/reports", {
        method: "POST",
        body: JSON.stringify(reportPayload)
      });
      reports = [normalizeReports([report])[0], ...reports];
      return report;
    } catch (error) {
      apiEnabled = false;
      showToast(error.message);
    }
  }

  const report = {
    id: `FMR-${Math.floor(2500 + Math.random() * 7000)}`,
    ...reportPayload,
    status: "Menunggu Verifikasi",
    date: "23 Jun 2026",
    officer: "-",
    history: ["Laporan dibuat oleh masyarakat"]
  };
  reports = [report, ...reports];
  saveFallbackReports();
  return report;
}

async function updateReport(id, patch) {
  const statusNotes = {
    Diterima: "Laporan diterima admin",
    Ditugaskan: "Laporan ditugaskan ke petugas",
    Ditolak: "Laporan ditolak admin",
    "Dalam Perbaikan": "Petugas mulai perbaikan",
    Selesai: "Perbaikan selesai"
  };

  if (apiEnabled) {
    try {
      const updated = await apiRequest(`/reports/${id}`, {
        method: "PATCH",
        body: JSON.stringify(patch)
      });
      reports = reports.map((report) => report.id === id ? updated : report);
      renderAll();
      return;
    } catch (error) {
      apiEnabled = false;
      showToast(error.message);
    }
  }

  reports = reports.map((report) => {
    if (report.id !== id) return report;
    return {
      ...report,
      ...patch,
      history: [...report.history, statusNotes[patch.status]]
    };
  });
  saveFallbackReports();
  renderAll();
}

function showToast(message) {
  const toast = document.querySelector("#toast");
  toast.textContent = message;
  toast.classList.add("is-visible");
  window.clearTimeout(showToast.timer);
  showToast.timer = window.setTimeout(() => toast.classList.remove("is-visible"), 2300);
}

function showReportSuccess(report) {
  const alert = document.querySelector("#reportSuccessAlert");
  alert.innerHTML = `
    Laporan berhasil dikirim.
    <small>Nomor laporan: ${report.id}. Status awal: ${report.status}.</small>
  `;
  alert.classList.remove("is-hidden");
  window.clearTimeout(showReportSuccess.timer);
  showReportSuccess.timer = window.setTimeout(() => alert.classList.add("is-hidden"), 7000);
}

document.addEventListener("click", async (event) => {
  const authTab = event.target.closest("[data-auth-tab]");
  if (authTab) {
    const target = authTab.dataset.authTab;
    document.querySelectorAll(".auth-tab").forEach((button) => {
      button.classList.toggle("is-active", button.dataset.authTab === target);
    });
    document.querySelector("#loginForm").classList.toggle("is-visible", target === "login");
    document.querySelector("#registerForm").classList.toggle("is-visible", target === "register");
  }

  const nav = event.target.closest("[data-view]");
  if (nav) setView(nav.dataset.view);

  const jump = event.target.closest("[data-jump]");
  if (jump) setView(jump.dataset.jump);

  const role = event.target.closest("[data-role]");
  if (role) setRole(role.dataset.role);

  const filter = event.target.closest("[data-filter]");
  if (filter) {
    activeFilter = filter.dataset.filter;
    document.querySelectorAll(".filter-btn").forEach((button) => {
      button.classList.toggle("is-active", button.dataset.filter === activeFilter);
    });
    renderReportList();
  }

  const selected = event.target.closest("[data-select]");
  if (selected) {
    selectedId = selected.dataset.select;
    renderReportList();
  }

  const action = event.target.closest("[data-action]");
  if (!action) return;

  const id = action.dataset.id;
  const type = action.dataset.action;
  const patches = {
    accept: { status: "Diterima" },
    assign: { status: "Ditugaskan", officer: "Tim Lapangan A" },
    reject: { status: "Ditolak", officer: "-" },
    progress: { status: "Dalam Perbaikan" },
    done: { status: "Selesai" }
  };

  await updateReport(id, patches[type]);
  showToast("Status laporan berhasil diperbarui.");
});

document.querySelector("#loginForm").addEventListener("submit", async (event) => {
  event.preventDefault();
  const data = new FormData(event.currentTarget);
  const email = data.get("email").trim().toLowerCase();
  const password = data.get("password");
  let account = null;

  if (apiEnabled) {
    try {
      account = await apiRequest("/auth/login", {
        method: "POST",
        body: JSON.stringify({ email, password })
      });
    } catch {
      account = null;
    }
  }

  if (!account) {
    account = localAccounts().find((item) => item.email === email && item.password === password);
  }

  if (!account) {
    showToast("Email atau password salah.");
    return;
  }

  showApp({
    name: account.name,
    email: account.email,
    role: account.role,
    roleLabel: account.roleLabel
  });
  showToast(`Login sebagai ${account.roleLabel}.`);
});

document.querySelector("#registerForm").addEventListener("submit", async (event) => {
  event.preventDefault();
  const data = new FormData(event.currentTarget);
  const payload = {
    name: data.get("name").trim(),
    email: data.get("email").trim().toLowerCase(),
    password: data.get("password"),
    role: data.get("role")
  };
  let account = null;

  if (localAccounts().some((item) => item.email === payload.email)) {
    showToast("Email sudah terdaftar.");
    return;
  }

  if (payload.role !== "citizen") {
    showToast("Pendaftaran hanya tersedia untuk warga pelapor.");
    return;
  }

  if (apiEnabled) {
    try {
      account = await apiRequest("/auth/register", {
        method: "POST",
        body: JSON.stringify(payload)
      });
    } catch (error) {
      showToast(error.message);
      return;
    }
  } else {
    account = {
      ...payload,
      roleLabel: roleLabels[payload.role]
    };
    saveLocalAccount(account);
  }

  addLoginOption(account);
  document.querySelector("#loginEmail").value = account.email;
  document.querySelectorAll(".auth-tab").forEach((button) => {
    button.classList.toggle("is-active", button.dataset.authTab === "login");
  });
  document.querySelector("#loginForm").classList.add("is-visible");
  document.querySelector("#registerForm").classList.remove("is-visible");
  event.currentTarget.reset();
  showToast("Akun berhasil dibuat. Silakan login.");
});

document.querySelector("#logoutBtn").addEventListener("click", () => {
  showLogin();
  showToast("Berhasil logout.");
});

document.querySelector("#reportForm").addEventListener("submit", async (event) => {
  event.preventDefault();
  const data = new FormData(event.currentTarget);
  const report = await createReport({
    title: data.get("title"),
    address: data.get("address"),
    severity: data.get("severity"),
    description: data.get("description")
  });

  if (!report) return;

  selectedId = report.id;
  event.currentTarget.reset();
  showReportSuccess(report);
  activeFilter = "all";
  document.querySelectorAll(".filter-btn").forEach((button) => {
    button.classList.toggle("is-active", button.dataset.filter === "all");
  });
  renderAll();
  setView("dashboard");
  showToast(`Laporan ${report.id} berhasil dikirim.`);
});

document.querySelector("#printReportBtn").addEventListener("click", () => {
  window.print();
});

loadReports();
loadUsers();
initAuth();
