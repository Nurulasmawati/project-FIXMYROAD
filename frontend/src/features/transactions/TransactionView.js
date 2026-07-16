export default {
  props: {
    reports: {
      type: Array,
      required: true
    }
  },
  data() {
    return {
      lanes: ["Menunggu Verifikasi", "Diterima", "Ditugaskan", "Dalam Perbaikan", "Selesai"]
    };
  },
  methods: {
    reportsByStatus(status) {
      return this.reports.filter((report) => report.status === status);
    }
  },
  template: `
    <section class="view is-visible">
      <div class="section-header">
        <div>
          <p class="eyebrow">Data transaksi</p>
          <h2>Alur laporan masuk sampai selesai</h2>
        </div>
        <span class="required-note">Verifikasi, penugasan, progres</span>
      </div>

      <div class="transaction-board">
        <section v-for="status in lanes" :key="status" class="transaction-lane">
          <h3>{{ status }}</h3>
          <article v-for="report in reportsByStatus(status)" :key="report.id" class="transaction-card">
            <strong>{{ report.title }}</strong>
            <small>{{ report.id }}</small>
            <small>{{ report.address }}</small>
          </article>
          <article v-if="!reportsByStatus(status).length" class="transaction-card">
            <small>Belum ada data.</small>
          </article>
        </section>
      </div>
    </section>
  `
};
