const { createServer } = require("./backend/node/app");

const PORT = 8000;

createServer().listen(PORT, "127.0.0.1", () => {
  console.log(`FixMyRoad berjalan di http://127.0.0.1:${PORT}`);
  console.log("Tekan Ctrl + C untuk menghentikan server.");
});
