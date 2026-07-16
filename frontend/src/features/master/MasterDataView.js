import { masterData } from "../../data/masterData.js";

const DataTable = {
  props: {
    title: {
      type: String,
      required: true
    },
    note: {
      type: String,
      required: true
    },
    headers: {
      type: Array,
      required: true
    },
    rows: {
      type: Array,
      required: true
    }
  },
  template: `
    <article class="data-table">
      <header>
        <h3>{{ title }}</h3>
        <span>{{ note }}</span>
      </header>
      <table>
        <thead>
          <tr>
            <th v-for="header in headers" :key="header">{{ header }}</th>
          </tr>
        </thead>
        <tbody>
          <tr v-for="row in rows" :key="row.join('-')">
            <td v-for="cell in row" :key="cell">{{ cell }}</td>
          </tr>
        </tbody>
      </table>
    </article>
  `
};

export default {
  components: {
    DataTable
  },
  data() {
    return {
      masterData
    };
  },
  template: `
    <section class="view is-visible">
      <div class="section-header">
        <div>
          <p class="eyebrow">Data master</p>
          <h2>Pengguna, petugas, kategori, dan wilayah</h2>
        </div>
        <span class="required-note">Data referensi sistem</span>
      </div>

      <div class="master-grid">
        <DataTable title="User role" note="3 role" :headers="['Nama', 'Role', 'Status']" :rows="masterData.users" />
        <DataTable title="Petugas lapangan" note="Tim aktif" :headers="['Tim', 'Wilayah', 'Beban']" :rows="masterData.officers" />
        <DataTable title="Kategori kerusakan" note="Prioritas" :headers="['Kategori', 'SLA', 'Prioritas']" :rows="masterData.categories" />
        <DataTable title="Wilayah layanan" note="Area" :headers="['Wilayah', 'Koordinator', 'Status']" :rows="masterData.areas" />
      </div>
    </section>
  `
};
