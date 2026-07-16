export default {
  props: {
    message: {
      type: String,
      default: ""
    }
  },
  template: `
    <div class="toast" :class="{ 'is-visible': message }" role="status" aria-live="polite">
      {{ message }}
    </div>
  `
};
