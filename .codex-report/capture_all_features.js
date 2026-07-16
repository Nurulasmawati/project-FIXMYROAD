const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');

const root = 'D:\\FIXMYROAD';
const out = path.join(root, '.codex-report', 'all_feature_screenshots');
const dataFile = path.join(root, 'database', 'fixmyroad-data.json');
const backup = fs.readFileSync(dataFile);
fs.mkdirSync(out, { recursive: true });

async function shot(page, name, selector = 'body') {
  await page.waitForTimeout(300);
  const locator = page.locator(selector).first();
  await locator.scrollIntoViewIfNeeded();
  await locator.screenshot({ path: path.join(out, name), animations: 'disabled' });
}

async function login(page, email) {
  await page.goto('http://127.0.0.1:8000/', { waitUntil: 'networkidle' });
  await page.locator('form.is-visible input[type="email"]').fill(email);
  await page.locator('form.is-visible input[type="password"]').fill('123456');
  await page.locator('form.is-visible button[type="submit"]').click();
  await page.waitForSelector('.app-shell');
}

(async () => {
  const browser = await chromium.launch({
    headless: true,
    executablePath: 'C:\\Program Files (x86)\\Microsoft\\Edge\\Application\\msedge.exe'
  });
  const page = await browser.newPage({ viewport: { width: 1440, height: 980 }, deviceScaleFactor: 1 });
  try {
    await page.goto('http://127.0.0.1:8000/', { waitUntil: 'networkidle' });
    await shot(page, '01-login.png', '.login-screen');

    await page.getByRole('button', { name: 'Daftar', exact: true }).click();
    await shot(page, '02-registrasi.png', '.auth-card');

    await page.getByRole('button', { name: 'Login', exact: true }).click();
    await page.locator('form.is-visible input[type="email"]').fill('salah@example.test');
    await page.locator('form.is-visible input[type="password"]').fill('salah123');
    await page.locator('form.is-visible button[type="submit"]').click();
    await shot(page, '03-validasi-login.png', 'body');

    await login(page, 'rina@example.test');
    await shot(page, '04-dashboard-masyarakat.png', '.app-shell');
    await shot(page, '05-daftar-filter-detail-laporan.png', '.view.is-visible');

    await page.getByRole('button', { name: /Buat laporan/ }).first().click();
    await shot(page, '06-form-laporan.png', '.view.is-visible');
    await page.locator('form.report-form input[type="text"]').nth(0).fill('Jalan berlubang untuk dokumentasi');
    await page.locator('form.report-form input[type="text"]').nth(1).fill('Jalan Contoh, Praya');
    await page.locator('form.report-form textarea').fill('Lubang cukup besar dan mengganggu pengguna jalan.');
    await page.getByRole('button', { name: 'Kirim laporan' }).click();
    await shot(page, '07-validasi-foto-wajib.png', '.view.is-visible');

    await page.locator('input[type="file"]').setInputFiles(path.join(root, 'frontend', 'assets', 'road-repair-hero.png'));
    await page.waitForSelector('.photo-preview');
    await shot(page, '08-preview-foto-galeri.png', '.photo-capture');
    await page.getByRole('button', { name: 'Kirim laporan' }).click();
    try {
      await page.waitForSelector('.success-alert', { timeout: 8000 });
      await shot(page, '09-sukses-kirim-laporan.png', '.view.is-visible');
    } catch {
      await shot(page, '09-respons-kirim-laporan.png', '.view.is-visible');
    }

    await page.getByRole('button', { name: 'Logout' }).click();
    await login(page, 'adminfixmyroad@gmail.com');
    await shot(page, '10-dashboard-admin.png', '.app-shell');
    await page.getByRole('button', { name: /Admin/ }).click();
    await shot(page, '11-verifikasi-penugasan-admin.png', '.view.is-visible');
    await page.getByRole('button', { name: 'Data master' }).click();
    await shot(page, '12-data-master.png', '.view.is-visible');
    await page.getByRole('button', { name: 'Transaksi' }).click();
    await shot(page, '13-board-transaksi.png', '.view.is-visible');
    await page.getByRole('button', { name: /^\s*\d*\s*Laporan\s*$/ }).click();
    await shot(page, '14-rekap-laporan.png', '.view.is-visible');

    await page.getByRole('button', { name: 'Logout' }).click();
    await login(page, 'petugasfixmyroad@gmail.com');
    await shot(page, '15-dashboard-petugas.png', '.app-shell');
    await page.getByRole('button', { name: /Petugas/ }).click();
    await shot(page, '16-tugas-dan-update-petugas.png', '.view.is-visible');
    await page.getByRole('button', { name: 'Transaksi' }).click();
    await shot(page, '17-transaksi-petugas.png', '.view.is-visible');

    console.log(`captured=${fs.readdirSync(out).filter(f => f.endsWith('.png')).length}`);
  } finally {
    fs.writeFileSync(dataFile, backup);
    await browser.close();
  }
})().catch(error => {
  fs.writeFileSync(dataFile, backup);
  console.error(error);
  process.exit(1);
});
