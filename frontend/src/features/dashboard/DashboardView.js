import StatusPill from "../../shared/StatusPill.js";

export default {
  components: {
    StatusPill
  },
  props: {
    reports: {
      type: Array,
      required: true
    },
    currentUser: {
      type: Object,
      required: true
    },
    selectedId: {
      type: String,
      default: ""
    }
  },
  emits: ["select-report"],
  data() {
    return {
      activeFilter: "all",
      filters: [
        ["all", "Semua"],
        ["Menunggu Verifikasi", "Menunggu"],
        ["Dalam Perbaikan", "Proses"],
        ["Selesai", "Selesai"]
      ]
    };
  },
  computed: {
    visibleReports() {
      return this.activeFilter === "all"
        ? this.reports
        : this.reports.filter((report) => report.status === this.activeFilter);
    },
    activeReport() {
      return this.reports.find((report) => report.id === this.selectedId) || this.visibleReports[0] || null;
    }
  },
  watch: {
    visibleReports: {
      immediate: true,
      handler(items) {
        if (items.length && !items.some((item) => item.id === this.selectedId)) {
          this.$emit("select-report", items[0].id);
        }
      }
    }
  },
  template: `
    <section class="view is-visible">
      <div class="section-header">
        <div>
          <p class="eyebrow">Dashboard masyarakat</p>
          <h2>Laporan saya</h2>
        </div>
        <div class="filter-row" aria-label="Filter status">
          <button
            v-for="[value, label] in filters"
            :key="value"
            class="filter-btn"
            :class="{ 'is-active': activeFilter === value }"
            type="button"
            @click="activeFilter = value"
          >
            {{ label }}
          </button>
        </div>
      </div>

      <div class="dashboard-layout">
        <div class="report-list" aria-live="polite">
          <button
            v-for="report in visibleReports"
            :key="report.id"
            class="report-card"
            :class="{ 'is-selected': report.id === selectedId }"
            type="button"
            @click="$emit('select-report', report.id)"
          >
            <header>
              <div>
                <h3>{{ report.title }}</h3>
                <div class="meta-row">
                  <span>{{ report.id }}</span>
                  <span>{{ report.address }}</span>
                  <span>{{ report.severity }}</span>
                </div>
              </div>
              <StatusPill :status="report.status" />
            </header>
          </button>

          <article v-if="!visibleReports.length" class="report-card">
            <h3>Tidak ada laporan</h3>
            <p class="meta-row">Coba pilih filter status lain.</p>
          </article>
        </div>

        <article class="detail-panel">
          <template v-if="activeReport">
            <header>
              <div>
                <h3>{{ activeReport.title }}</h3>
                <div class="meta-row">
                  <span>{{ activeReport.date }}</span>
                  <span>{{ activeReport.address }}</span>
                </div>
              </div>
              <StatusPill :status="activeReport.status" />
            </header>
            <figure v-if="activeReport.photoUrl" class="report-photo">
              <img :src="activeReport.photoUrl" alt="Foto kondisi jalan pada laporan">
              <figcaption>{{ activeReport.photoSource === 'camera' ? 'Diambil langsung dari kamera' : 'Foto bukti laporan' }}</figcaption>
            </figure>
            <p>{{ activeReport.description }}</p>
            <div class="meta-row">
              <span v-if="currentUser.role === 'admin'">Pelapor: {{ activeReport.reporter }}</span>
              <span>Petugas: {{ activeReport.officer }}</span>
              <span>Tingkat: {{ activeReport.severity }}</span>
            </div>
            <div class="timeline">
              <div v-for="step in activeReport.history" :key="step" class="timeline-item">
                <strong>{{ step }}</strong>
                <small>{{ activeReport.date }}</small>
              </div>
            </div>
          </template>
          <template v-else>
            <h3>Belum ada detail</h3>
            <p>Pilih laporan untuk melihat alur status.</p>
          </template>
        </article>
      </div>
    </section>
  `
};
