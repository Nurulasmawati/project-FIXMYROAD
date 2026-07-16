import { roleLabels } from "../../data/seedData.js";

export default {
  props: {
    users: {
      type: Array,
      default: () => []
    }
  },
  emits: ["login", "register"],
  data() {
    return {
      activeTab: "login",
      loginForm: {
        email: "",
        password: ""
      },
      registerForm: {
        name: "",
        email: "",
        password: "",
        role: "citizen"
      }
    };
  },
  methods: {
    submitLogin() {
      this.$emit("login", { ...this.loginForm });
    },
    submitRegister() {
      this.$emit("register", {
        ...this.registerForm,
        roleLabel: roleLabels[this.registerForm.role]
      });
      this.registerForm = {
        name: "",
        email: "",
        password: "",
        role: "citizen"
      };
      this.activeTab = "login";
    }
  },
  template: `
    <section class="login-screen">
      <div class="login-visual">
        <p class="eyebrow">FixMyRoad Lombok Tengah</p>
        <h1>Sistem pelaporan jalan rusak FixMyRoad.</h1>
        <p>Masuk menggunakan email dan password yang sudah terdaftar untuk memantau proses laporan jalan rusak.</p>
      </div>

      <div class="auth-card">
        <div class="auth-tabs">
          <button class="auth-tab" :class="{ 'is-active': activeTab === 'login' }" type="button" @click="activeTab = 'login'">Login</button>
          <button class="auth-tab" :class="{ 'is-active': activeTab === 'register' }" type="button" @click="activeTab = 'register'">Daftar</button>
        </div>

        <form class="login-card auth-panel" :class="{ 'is-visible': activeTab === 'login' }" @submit.prevent="submitLogin">
          <div>
            <p class="eyebrow">Login aplikasi</p>
            <h2>Masuk ke FixMyRoad</h2>
            <p class="form-help">Ketik email dan password akun Anda secara manual.</p>
          </div>

          <label>
            Email
            <input v-model.trim="loginForm.email" type="email" placeholder="Masukkan email" autocomplete="email" required>
          </label>

          <label>
            Password
            <input v-model="loginForm.password" type="password" placeholder="Masukkan password" required>
          </label>

          <button class="primary-btn" type="submit">Login</button>
        </form>

        <form class="login-card auth-panel" :class="{ 'is-visible': activeTab === 'register' }" @submit.prevent="submitRegister">
          <div>
            <p class="eyebrow">Daftar akun</p>
            <h2>Buat akun baru</h2>
          </div>

          <label>
            Nama lengkap
            <input v-model.trim="registerForm.name" type="text" placeholder="Contoh: Ahmad Praya" required>
          </label>

          <label>
            Email
            <input v-model.trim="registerForm.email" type="email" placeholder="nama@email.com" required>
          </label>

          <label>
            Password
            <input v-model="registerForm.password" type="password" placeholder="Minimal 6 karakter" minlength="6" required>
          </label>

          <button class="primary-btn" type="submit">Daftar akun</button>
        </form>
      </div>
    </section>
  `
};
