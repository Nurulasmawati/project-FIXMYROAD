import StatusPill from "../../shared/StatusPill.js";

export default {
  components: {
    StatusPill
  },
  props: {
    reports: {
      type: Array,
      required: true
    }
  },
  emits: ["update-report"],
  template: `
    <section class="view is-visible">
      <div class="section-header">
        <div>
          <p class="eyebrow">Admin Dinas PUPR Lombok Tengah</p>
          <h2>Verifikasi dan penugasan</h2>
        </div>
        <span class="required-note">Klik aksi untuk mengubah status</span>
      </div>
      <div class="admin-board">
        <article v-for="report in reports" :key="report.id" class="admin-item">
          <header>
            <div>
              <h3>{{ report.title }}</h3>
              <div class="meta-row">
                <span>{{ report.id }}</span>
                <span>{{ report.severity }}</span>
              </div>
            </div>
            <StatusPill :status="report.status" />
          </header>
          <p>{{ report.address }}</p>
          <div class="action-row">
            <button class="small-btn" type="button" @click="$emit('update-report', report.id, { status: 'Diterima' })">Terima</button>
            <button class="small-btn" type="button" @click="$emit('update-report', report.id, { status: 'Ditugaskan', officer: 'Tim Lapangan A' })">Tugaskan</button>
            <button class="danger-btn" type="button" @click="$emit('update-report', report.id, { status: 'Ditolak', officer: '-' })">Tolak</button>
          </div>
        </article>
      </div>
    </section>
  `
};
