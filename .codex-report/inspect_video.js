const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');

const videoPath = 'C:\\Users\\HP LAPTOP\\Videos\\Screen Recordings\\Screen Recording 2026-07-16 213800.mp4';
const outDir = 'D:\\FIXMYROAD\\.codex-report\\video_frames';
fs.mkdirSync(outDir, { recursive: true });

(async () => {
  const browser = await chromium.launch({ headless: true, executablePath: 'C:\\Program Files (x86)\\Microsoft\\Edge\\Application\\msedge.exe' });
  const page = await browser.newPage({ viewport: { width: 1365, height: 900 } });
  const url = 'file:///' + videoPath.replace(/\\/g, '/').replace(/ /g, '%20');
  await page.goto(url, { waitUntil: 'domcontentloaded' });
  await page.waitForSelector('video');
  const duration = await page.locator('video').evaluate(async video => {
    if (Number.isFinite(video.duration)) return video.duration;
    await new Promise(resolve => video.addEventListener('loadedmetadata', resolve, { once: true }));
    return video.duration;
  });
  console.log(`duration=${duration}`);
  const interval = duration <= 300 ? 10 : 15;
  for (let t = 0; t < duration; t += interval) {
    await page.locator('video').evaluate(async (video, time) => {
      video.pause();
      video.currentTime = Math.min(time, video.duration - 0.1);
      await new Promise(resolve => video.addEventListener('seeked', resolve, { once: true }));
    }, t);
    const name = `${String(Math.floor(t / 60)).padStart(2, '0')}-${String(Math.floor(t % 60)).padStart(2, '0')}.png`;
    await page.locator('video').screenshot({ path: path.join(outDir, name) });
  }
  await browser.close();
})().catch(error => { console.error(error); process.exit(1); });
