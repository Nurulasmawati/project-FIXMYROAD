import { apiRequest } from "./core/api.js";
import { AUTH_KEY, REGISTERED_ACCOUNTS_KEY, STORAGE_KEY, readJson, writeJson } from "./core/storage.js";
import { accounts, roleLabels, seedReports } from "./data/seedData.js";
import AuthScreen from "./features/auth/AuthScreen.js";
import AppLayout from "./features/layout/AppLayout.js";
import DashboardView from "./features/dashboard/DashboardView.js";
import ReportFormView from "./features/reports/ReportFormView.js";
import AdminView from "./features/admin/AdminView.js";
import OfficerView from "./features/officer/OfficerView.js";
import MasterDataView from "./features/master/MasterDataView.js";
import TransactionView from "./features/transactions/TransactionView.js";
import SummaryView from "./features/summary/SummaryView.js";
import ToastMessage from "./shared/ToastMessage.js";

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

const statusNotes = {
  Diterima: "Laporan diterima admin",
  Ditugaskan: "Laporan ditugaskan ke petugas",
  Ditolak: "Laporan ditolak admin",
  "Dalam Perbaikan": "Petugas mulai perbaikan",
  Selesai: "Perbaikan selesai"
};

export default {
  components: {
    AuthScreen,
    AppLayout,
    DashboardView,
    ReportFormView,
    AdminView,
    OfficerView,
    MasterDataView,
    TransactionView,
    SummaryView,
    ToastMessage
  },
  data() {
    return {
      currentUser: null,
      users: [],
      reports: [],
      selectedId: "",
      activeView: "dashboard",
      apiEnabled: window.location.protocol.startsWith("http"),
      toastMessage: ""
    };
  },
  computed: {
    localAccounts() {
      return [...accounts, ...readJson(REGISTERED_ACCOUNTS_KEY, [])];
    },
    scopedReports() {
      if (!this.currentUser) return this.reports;

      if (this.currentUser.role === "citizen") {
        return this.reports.filter((report) => report.reporterEmail === this.currentUser.email);
      }

      if (this.currentUser.role === "officer") {
        return this.reports.filter((report) => report.officer === this.currentUser.name);
      }

      return this.reports;
    },
    visibleReports() {
      return ["citizen", "officer"].includes(this.currentUser?.role)
        ? this.scopedReports
        : this.reports;
    },
    stats() {
      const reports = this.scopedReports;
      return {
        total: reports.length,
        pending: reports.filter((item) => item.status === "Menunggu Verifikasi").length,
        progress: reports.filter((item) => ["Diterima", "Ditugaskan", "Dalam Perbaikan"].includes(item.status)).length,
        done: reports.filter((item) => item.status === "Selesai").length
      };
    }
  },
  async mounted() {
    await this.loadUsers();
    this.restoreSession();
    await this.loadReports();
  },
  methods: {
    normalizeReports(items) {
      return items.map((report) => ({
        ...report,
        reporter: report.reporter === "Pengguna" ? "Warga Lain" : report.reporter,
        reporterEmail: report.reporterEmail || "warga@example.test"
      }));
    },
    fallbackReports() {
      return readJson(STORAGE_KEY, [...seedReports]);
    },
    saveFallbackReports() {
      writeJson(STORAGE_KEY, this.reports);
    },
    showToast(message) {
      this.toastMessage = message;
      window.clearTimeout(this.toastTimer);
      this.toastTimer = window.setTimeout(() => {
        this.toastMessage = "";
      }, 2300);
    },
    async loadUsers() {
      if (!this.apiEnabled) {
        this.users = this.localAccounts;
        return;
      }

      try {
        this.users = await apiRequest("/users");
      } catch {
        this.users = this.localAccounts;
      }
    },
    async loadReports() {
      if (!this.apiEnabled) {
        this.reports = this.normalizeReports(this.fallbackReports());
        this.selectedId = this.scopedReports[0]?.id || "";
        return;
      }

      try {
        const params = this.currentUser
          ? `?role=${encodeURIComponent(this.currentUser.role)}&email=${encodeURIComponent(this.currentUser.email)}&officer=${encodeURIComponent(this.currentUser.name)}`
          : "";
        this.reports = this.normalizeReports(await apiRequest(`/reports${params}`));
      } catch {
        this.apiEnabled = false;
        this.reports = this.normalizeReports(this.fallbackReports());
        this.showToast("Backend belum aktif, aplikasi memakai data lokal sementara.");
      }

      this.selectedId = this.scopedReports[0]?.id || "";
    },
    restoreSession() {
      const saved = readJson(AUTH_KEY, null);
      if (!saved) return;

      const exists = this.localAccounts.some((account) => account.email === saved.email && account.role === saved.role)
        || this.users.some((account) => account.email === saved.email && account.role === saved.role);

      if (exists) {
        this.currentUser = saved;
        this.activeView = defaultViewByRole[saved.role] || "dashboard";
      }
    },
    async login(payload) {
      let account = null;
      const normalizedPayload = {
        ...payload,
        email: payload.email.trim().toLowerCase()
      };

      if (this.apiEnabled) {
        try {
          account = await apiRequest("/auth/login", {
            method: "POST",
            body: JSON.stringify(normalizedPayload)
          });
        } catch {
          account = null;
        }
      }

      if (!account) {
        account = this.localAccounts.find((item) => (
          item.email.toLowerCase() === normalizedPayload.email
          && item.password === normalizedPayload.password
        ));
      }

      if (!account) {
        this.showToast("Email atau password salah.");
        return;
      }

      this.currentUser = {
        name: account.name,
        email: account.email,
        role: account.role,
        roleLabel: account.roleLabel
      };
      writeJson(AUTH_KEY, this.currentUser);
      this.activeView = defaultViewByRole[this.currentUser.role] || "dashboard";
      await this.loadReports();
      this.showToast(`Login sebagai ${account.roleLabel}.`);
    },
    async register(payload) {
      const normalizedPayload = {
        ...payload,
        email: payload.email.trim().toLowerCase()
      };

      if (this.localAccounts.some((item) => item.email === normalizedPayload.email)) {
        this.showToast("Email sudah terdaftar.");
        return;
      }

      if (normalizedPayload.role !== "citizen") {
        this.showToast("Pendaftaran hanya tersedia untuk warga pelapor.");
        return;
      }

      let account = null;
      if (this.apiEnabled) {
        try {
          account = await apiRequest("/auth/register", {
            method: "POST",
            body: JSON.stringify(normalizedPayload)
          });
        } catch (error) {
          this.showToast(error.message);
          return;
        }
      } else {
        account = {
          ...normalizedPayload,
          roleLabel: roleLabels[normalizedPayload.role]
        };
        const registered = readJson(REGISTERED_ACCOUNTS_KEY, []);
        writeJson(REGISTERED_ACCOUNTS_KEY, [...registered, account]);
      }

      this.users = [...this.users, account];
      this.showToast("Akun berhasil dibuat. Silakan login.");
    },
    logout() {
      this.currentUser = null;
      localStorage.removeItem(AUTH_KEY);
      this.activeView = "dashboard";
      this.showToast("Berhasil logout.");
    },
    canAccess(view) {
      return allowedViewsByRole[this.currentUser?.role]?.includes(view);
    },
    changeView(view) {
      if (!this.canAccess(view)) {
        this.showToast("Menu ini tidak tersedia untuk role yang sedang login.");
        this.activeView = defaultViewByRole[this.currentUser.role] || "dashboard";
        return;
      }

      this.activeView = view;
    },
    async createReport(payload) {
      if (!this.currentUser || this.currentUser.role !== "citizen") {
        this.showToast("Silakan login sebagai masyarakat untuk mengirim laporan.");
        return;
      }

      const { onSuccess, onReset, ...formData } = payload;
      const reportPayload = {
        ...formData,
        reporter: this.currentUser.name,
        reporterEmail: this.currentUser.email
      };
      let report = null;

      if (this.apiEnabled) {
        try {
          report = await apiRequest("/reports", {
            method: "POST",
            body: JSON.stringify(reportPayload)
          });
        } catch (error) {
          this.apiEnabled = false;
          this.showToast(error.message);
        }
      }

      if (!report) {
        report = {
          id: `FMR-${Math.floor(2500 + Math.random() * 7000)}`,
          ...reportPayload,
          status: "Menunggu Verifikasi",
          date: "23 Jun 2026",
          officer: "-",
          history: ["Laporan dibuat oleh masyarakat"]
        };
        this.reports = [report, ...this.reports];
        this.saveFallbackReports();
      } else {
        this.reports = [this.normalizeReports([report])[0], ...this.reports];
      }

      this.selectedId = report.id;
      onReset?.();
      onSuccess?.(report);
      this.activeView = "dashboard";
      this.showToast(`Laporan ${report.id} berhasil dikirim.`);
    },
    async updateReport(id, patch) {
      if (this.apiEnabled) {
        try {
          const updated = await apiRequest(`/reports/${id}`, {
            method: "PATCH",
            body: JSON.stringify(patch)
          });
          this.reports = this.reports.map((report) => report.id === id ? updated : report);
          this.showToast("Status laporan berhasil diperbarui.");
          return;
        } catch (error) {
          this.apiEnabled = false;
          this.showToast(error.message);
        }
      }

      this.reports = this.reports.map((report) => {
        if (report.id !== id) return report;
        return {
          ...report,
          ...patch,
          history: [...report.history, statusNotes[patch.status]]
        };
      });
      this.saveFallbackReports();
      this.showToast("Status laporan berhasil diperbarui.");
    }
  },
  template: `
    <AuthScreen
      v-if="!currentUser"
      :users="users"
      @login="login"
      @register="register"
    />

    <AppLayout
      v-else
      :current-user="currentUser"
      :active-view="activeView"
      :stats="stats"
      :total-reports-label="currentUser.role === 'citizen' ? 'Laporan milik saya' : 'Semua laporan masuk'"
      @change-view="changeView"
      @logout="logout"
    >
      <DashboardView
        v-if="activeView === 'dashboard'"
        :reports="visibleReports"
        :current-user="currentUser"
        :selected-id="selectedId"
        @select-report="selectedId = $event"
      />
      <ReportFormView
        v-else-if="activeView === 'report'"
        @create-report="createReport"
      />
      <AdminView
        v-else-if="activeView === 'admin'"
        :reports="reports"
        @update-report="updateReport"
      />
      <OfficerView
        v-else-if="activeView === 'officer'"
        :reports="reports"
        :current-user="currentUser"
        @update-report="updateReport"
      />
      <MasterDataView v-else-if="activeView === 'master'" />
      <TransactionView
        v-else-if="activeView === 'transaction'"
        :reports="reports"
      />
      <SummaryView
        v-else-if="activeView === 'summary'"
        :reports="reports"
      />
    </AppLayout>

    <ToastMessage :message="toastMessage" />
  `
};
