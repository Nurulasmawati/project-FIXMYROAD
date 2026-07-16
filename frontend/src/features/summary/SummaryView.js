export default {
  props: {
    reports: {
      type: Array,
      required: true
    }
  },
  data() {
    return {
      statuses: ["Menunggu Verifikasi", "Diterima", "Ditugaskan", "Dalam Perbaikan", "Selesai", "Ditolak"],
      severities: ["Berat", "Sedang", "Ringan"]
    };
  },
  computed: {
    total() {
      return this.reports.length || 1;
    }
  },
  methods: {
    printReport() {
      window.print();
    },
    countStatus(status) {
      return this.reports.filter((report) => report.status === status).length;
    },
    countSeverity(severity) {
      return this.reports.filter((report) => report.severity === severity).length;
    },
    width(status) {
      return `${Math.max(4, Math.round((this.countStatus(status) / this.total) * 100))}%`;
    }
  },
  template: `
    <section class="view is-visible">
      <div class="section-header">
        <div>
          <p class="eyebrow">Laporan rekap</p>
          <h2>Ringkasan untuk pimpinan</h2>
        </div>
        <button class="ghost-btn" type="button" @click="printReport">Cetak laporan</button>
      </div>

      <div class="summary-layout">
        <article class="chart-panel">
          <header>
            <h3>Komposisi status</h3>
            <span>{{ reports.length }} laporan</span>
          </header>
          <div class="bar-chart">
            <div v-for="status in statuses" :key="status" class="bar-row">
              <strong>{{ status }}</strong>
              <div class="bar-track"><div class="bar-fill" :style="{ width: width(status) }"></div></div>
              <span>{{ countStatus(status) }}</span>
            </div>
          </div>
        </article>
        <article class="chart-panel">
          <header>
            <h3>Prioritas penanganan</h3>
            <span>berdasarkan tingkat</span>
          </header>
          <div class="priority-list">
            <div v-for="severity in severities" :key="severity" class="priority-item">
              <strong>{{ severity }}</strong>
              <span>{{ countSeverity(severity) }} laporan</span>
            </div>
          </div>
        </article>
      </div>
    </section>
  `
};
