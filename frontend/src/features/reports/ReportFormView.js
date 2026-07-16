export default {
  emits: ["create-report"],
  data() {
    return {
      successReport: null,
      form: {
        title: "",
        severity: "Sedang",
        address: "",
        description: "",
        photoUrl: "",
        photoName: "",
        photoSource: ""
      },
      photoError: "",
      cameraOpen: false,
      cameraStream: null
    };
  },
  beforeUnmount() {
    this.stopCamera();
  },
  methods: {
    async triggerCamera() {
      this.photoError = "";

      if (!navigator.mediaDevices?.getUserMedia) {
        this.photoError = "Kamera tidak tersedia di browser ini. Silakan pilih foto dari galeri.";
        this.$refs.uploadInput?.click();
        return;
      }

      try {
        this.stopCamera();
        const stream = await navigator.mediaDevices.getUserMedia({
          video: {
            facingMode: { ideal: "environment" }
          },
          audio: false
        });

        this.cameraStream = stream;
        this.cameraOpen = true;
        await this.$nextTick();
        this.$refs.cameraPreview.srcObject = stream;
        await this.$refs.cameraPreview.play();
      } catch {
        this.photoError = "Izin kamera belum aktif. Izinkan kamera, atau pilih foto dari galeri.";
        this.$refs.uploadInput?.click();
      }
    },
    triggerUpload() {
      this.stopCamera();
      this.$refs.uploadInput?.click();
    },
    takeCameraPhoto() {
      const video = this.$refs.cameraPreview;
      if (!video?.videoWidth) {
        this.photoError = "Kamera belum siap. Tunggu sebentar lalu coba lagi.";
        return;
      }

      const canvas = document.createElement("canvas");
      canvas.width = video.videoWidth;
      canvas.height = video.videoHeight;
      const context = canvas.getContext("2d");
      context.drawImage(video, 0, 0, canvas.width, canvas.height);
      this.setPhoto(canvas.toDataURL("image/jpeg", 0.82), "foto-kamera.jpg", "camera");
      this.stopCamera();
    },
    stopCamera() {
      if (this.cameraStream) {
        this.cameraStream.getTracks().forEach((track) => track.stop());
      }

      this.cameraStream = null;
      this.cameraOpen = false;
      if (this.$refs.cameraPreview) this.$refs.cameraPreview.srcObject = null;
    },
    async handlePhoto(event, source) {
      const [file] = event.target.files || [];
      if (!file) return;

      this.photoError = "";

      try {
        const photoUrl = await this.resizeImage(file);
        this.setPhoto(photoUrl, file.name || "foto-jalan.jpg", source);
      } catch {
        this.photoError = "Foto belum bisa dibaca. Coba ambil ulang atau pilih foto lain.";
      }
    },
    setPhoto(photoUrl, photoName, photoSource) {
      this.form.photoUrl = photoUrl;
      this.form.photoName = photoName;
      this.form.photoSource = photoSource;
      this.photoError = "";
    },
    resizeImage(file) {
      return new Promise((resolve, reject) => {
        const reader = new FileReader();

        reader.onerror = reject;
        reader.onload = () => {
          const image = new Image();

          image.onerror = reject;
          image.onload = () => {
            const maxSize = 1280;
            const scale = Math.min(1, maxSize / Math.max(image.width, image.height));
            const canvas = document.createElement("canvas");
            canvas.width = Math.max(1, Math.round(image.width * scale));
            canvas.height = Math.max(1, Math.round(image.height * scale));

            const context = canvas.getContext("2d");
            context.drawImage(image, 0, 0, canvas.width, canvas.height);
            resolve(canvas.toDataURL("image/jpeg", 0.82));
          };

          image.src = reader.result;
        };

        reader.readAsDataURL(file);
      });
    },
    clearPhoto() {
      this.stopCamera();
      this.form.photoUrl = "";
      this.form.photoName = "";
      this.form.photoSource = "";
      this.photoError = "";
      if (this.$refs.cameraInput) this.$refs.cameraInput.value = "";
      if (this.$refs.uploadInput) this.$refs.uploadInput.value = "";
    },
    submitReport() {
      if (!this.form.photoUrl) {
        this.photoError = "Foto kondisi jalan wajib ditambahkan.";
        return;
      }

      this.$emit("create-report", { ...this.form, onSuccess: this.showSuccess, onReset: this.resetForm });
    },
    resetForm() {
      this.form = {
        title: "",
        severity: "Sedang",
        address: "",
        description: "",
        photoUrl: "",
        photoName: "",
        photoSource: ""
      };
      this.clearPhoto();
    },
    showSuccess(report) {
      this.successReport = report;
      window.clearTimeout(this.successTimer);
      this.successTimer = window.setTimeout(() => {
        this.successReport = null;
      }, 7000);
    }
  },
  template: `
    <section class="view is-visible">
      <div class="section-header">
        <div>
          <p class="eyebrow">Form laporan</p>
          <h2>Buat laporan baru</h2>
        </div>
        <span class="required-note">Foto dan lokasi wajib diisi</span>
      </div>

      <div v-if="successReport" class="success-alert" role="status" aria-live="polite">
        Laporan berhasil dikirim.
        <small>Nomor laporan: {{ successReport.id }}. Status awal: {{ successReport.status }}.</small>
      </div>

      <form class="report-form" @submit.prevent="submitReport">
        <div class="form-grid">
          <label>
            Judul laporan
            <input v-model.trim="form.title" type="text" placeholder="Contoh: Jalan berlubang dekat pasar" required>
          </label>
          <label>
            Tingkat kerusakan
            <select v-model="form.severity" required>
              <option value="Ringan">Ringan</option>
              <option value="Sedang">Sedang</option>
              <option value="Berat">Berat</option>
            </select>
          </label>
          <label>
            Alamat lokasi
            <input v-model.trim="form.address" type="text" placeholder="Masukkan alamat lengkap" required>
          </label>
          <label class="wide">
            Foto bukti
            <div class="photo-capture">
              <div class="photo-actions">
                <button class="primary-btn" type="button" @click="triggerCamera">Ambil foto langsung</button>
                <button class="ghost-btn" type="button" @click="triggerUpload">Pilih dari galeri</button>
              </div>
              <input
                ref="uploadInput"
                class="sr-only"
                type="file"
                accept="image/*"
                @change="handlePhoto($event, 'upload')"
              >
              <div v-if="cameraOpen" class="camera-panel">
                <video ref="cameraPreview" playsinline muted></video>
                <div class="camera-actions">
                  <button class="primary-btn" type="button" @click="takeCameraPhoto">Gunakan foto</button>
                  <button class="ghost-btn" type="button" @click="stopCamera">Tutup kamera</button>
                </div>
              </div>
              <figure v-if="form.photoUrl" class="photo-preview">
                <img :src="form.photoUrl" alt="Pratinjau foto kondisi jalan">
                <figcaption>
                  <span>{{ form.photoSource === 'camera' ? 'Foto langsung dari kamera' : 'Foto dari galeri' }}</span>
                  <button class="ghost-btn" type="button" @click="clearPhoto">Ganti foto</button>
                </figcaption>
              </figure>
              <p v-else class="form-help">Gunakan kamera saat sedang melewati lokasi, atau pilih foto yang sudah tersimpan.</p>
              <p v-if="photoError" class="field-error">{{ photoError }}</p>
            </div>
          </label>
          <label class="wide">
            Deskripsi
            <textarea v-model.trim="form.description" rows="4" placeholder="Jelaskan kondisi jalan, perkiraan ukuran lubang, dan dampaknya" required></textarea>
          </label>
        </div>

        <div class="map-box" aria-label="Pratinjau lokasi">
          <div class="map-road"></div>
          <span class="pin"></span>
          <div class="map-caption">
            <strong>Lokasi GPS</strong>
            <small>-8.7052, 116.2706</small>
          </div>
        </div>

        <div class="form-actions">
          <button class="primary-btn" type="submit">Kirim laporan</button>
          <button class="ghost-btn" type="button" @click="resetForm">Bersihkan</button>
        </div>
      </form>
    </section>
  `
};
