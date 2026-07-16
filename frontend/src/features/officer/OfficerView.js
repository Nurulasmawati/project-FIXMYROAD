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
    }
  },
  emits: ["update-report"],
  computed: {
    tasks() {
      return this.reports.filter((report) => (
        ["Ditugaskan", "Dalam Perbaikan", "Selesai"].includes(report.status)
        && report.officer === this.currentUser.name
      ));
    }
  },
  template: `
    <section class="view is-visible">
      <div class="section-header">
        <div>
          <p class="eyebrow">Petugas lapangan</p>
          <h2>Tugas perbaikan</h2>
        </div>
        <span class="required-note">Update progres pekerjaan</span>
      </div>
      <div class="officer-board">
        <article v-if="!tasks.length" class="task-item">
          <h3>Belum ada tugas</h3>
          <p>Tugas muncul setelah admin menugaskan laporan.</p>
        </article>
        <article v-for="report in tasks" :key="report.id" class="task-item">
          <header>
            <div>
              <h3>{{ report.title }}</h3>
              <div class="meta-row">
                <span>{{ report.address }}</span>
                <span>{{ report.officer }}</span>
              </div>
            </div>
            <StatusPill :status="report.status" />
          </header>
          <p>{{ report.description }}</p>
          <div class="action-row">
            <button class="small-btn" type="button" @click="$emit('update-report', report.id, { status: 'Dalam Perbaikan' })">Mulai perbaikan</button>
            <button class="primary-btn" type="button" @click="$emit('update-report', report.id, { status: 'Selesai' })">Selesai</button>
          </div>
        </article>
      </div>
    </section>
  `
};
