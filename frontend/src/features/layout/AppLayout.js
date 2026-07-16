export default {
  props: {
    currentUser: {
      type: Object,
      required: true
    },
    activeView: {
      type: String,
      required: true
    },
    stats: {
      type: Object,
      required: true
    },
    totalReportsLabel: {
      type: String,
      default: "Semua laporan masuk"
    }
  },
  emits: ["change-view", "logout"],
  data() {
    return {
      menuItems: [
        { view: "dashboard", label: "Dashboard", access: ["citizen", "admin", "officer"] },
        { view: "report", label: "Buat laporan", access: ["citizen"] },
        { view: "admin", label: "Admin", access: ["admin"] },
        { view: "officer", label: "Petugas", access: ["officer"] },
        { view: "master", label: "Data master", access: ["admin"] },
        { view: "transaction", label: "Transaksi", access: ["admin", "officer"] },
        { view: "summary", label: "Laporan", access: ["admin"] }
      ]
    };
  },
  computed: {
    visibleMenuItems() {
      return this.menuItems
        .filter((item) => item.access.includes(this.currentUser.role))
        .map((item, index) => ({
          ...item,
          icon: String(index + 1).padStart(2, "0")
        }));
    }
  },
  template: `
    <div class="app-shell">
      <aside class="sidebar">
        <a class="brand" href="#" aria-label="FixMyRoad" @click.prevent="$emit('change-view', 'dashboard')">
          <span class="brand-mark">FM</span>
          <span>
            <strong>FixMyRoad</strong>
            <small>Pelaporan jalan rusak</small>
          </span>
        </a>

        <nav class="nav-list" aria-label="Navigasi utama">
          <button
            v-for="item in visibleMenuItems"
            :key="item.view"
            class="nav-item"
            :class="{ 'is-active': activeView === item.view }"
            type="button"
            @click="$emit('change-view', item.view)"
          >
            <span class="icon">{{ item.icon }}</span>
            {{ item.label }}
          </button>
        </nav>

        <section class="side-panel" aria-label="Ringkasan cepat">
          <p class="eyebrow">Proses laporan</p>
          <ol class="mini-flow">
            <li>Lapor</li>
            <li>Verifikasi</li>
            <li>Penugasan</li>
            <li>Perbaikan</li>
          </ol>
        </section>
      </aside>

      <main class="content">
        <header class="topbar">
          <div>
            <p class="eyebrow">Aplikasi web responsif</p>
            <h1>Monitoring laporan jalan rusak</h1>
          </div>
          <div class="userbar">
            <div>
              <strong>{{ currentUser.name }}</strong>
              <span>{{ currentUser.roleLabel }}</span>
            </div>
            <button class="ghost-btn" type="button" @click="$emit('logout')">Logout</button>
          </div>
        </header>

        <section class="hero-strip" aria-label="Ringkasan kondisi">
          <div class="hero-copy">
            <p class="eyebrow">FixMyRoad</p>
            <h2>Laporkan kerusakan jalan dengan foto, lokasi, dan status yang bisa dipantau.</h2>
            <div class="hero-actions">
              <button v-if="currentUser.role === 'citizen'" class="primary-btn" type="button" @click="$emit('change-view', 'report')">Buat laporan</button>
              <button v-if="currentUser.role === 'admin'" class="ghost-btn" type="button" @click="$emit('change-view', 'admin')">Lihat verifikasi</button>
            </div>
          </div>
          <img src="assets/road-repair-hero.png" alt="Petugas memeriksa area jalan yang sedang diperbaiki">
        </section>

        <section class="stats-grid" aria-label="Statistik laporan">
          <article class="stat-card">
            <span>Total laporan</span>
            <strong>{{ stats.total }}</strong>
            <small>{{ totalReportsLabel }}</small>
          </article>
          <article class="stat-card">
            <span>Menunggu</span>
            <strong>{{ stats.pending }}</strong>
            <small>Perlu verifikasi admin</small>
          </article>
          <article class="stat-card">
            <span>Dalam proses</span>
            <strong>{{ stats.progress }}</strong>
            <small>Dikerjakan petugas</small>
          </article>
          <article class="stat-card">
            <span>Selesai</span>
            <strong>{{ stats.done }}</strong>
            <small>Sudah diperbaiki</small>
          </article>
        </section>

        <slot></slot>
      </main>
    </div>
  `
};
