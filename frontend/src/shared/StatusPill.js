export function statusClass(status) {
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

export default {
  props: {
    status: {
      type: String,
      required: true
    }
  },
  computed: {
    className() {
      return statusClass(this.status);
    }
  },
  template: `<span class="pill" :class="className">{{ status }}</span>`
};
