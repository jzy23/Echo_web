// Extract actual recording frames; requires the local Vite server.
const { chromium } = require('../frontend/node_modules/playwright-core');
const fs = require('node:fs');
const path = require('node:path');
(async () => {
  const browser = await chromium.launch({ channel: 'msedge', headless: true });
  try {
    const page = await browser.newPage();
    await page.goto('http://127.0.0.1:5173');
    for (const [name, time] of [['wheel-travel', 28], ['suspension-tuning', 42], ['shell-statics', 30]]) {
      const frame = await page.evaluate(async ({ name, time }) => {
        const video = document.createElement('video');
        video.src = `/media/agent/${name}.mp4`;
        await new Promise((resolve, reject) => { video.onloadedmetadata = resolve; video.onerror = reject; });
        video.currentTime = Math.min(time, video.duration * .8);
        await new Promise(resolve => video.onseeked = resolve);
        const canvas = document.createElement('canvas');
        canvas.width = 960; canvas.height = 960 * video.videoHeight / video.videoWidth;
        canvas.getContext('2d').drawImage(video, 0, 0, canvas.width, canvas.height);
        return canvas.toDataURL('image/jpeg', .86).split(',')[1];
      }, { name, time });
      fs.writeFileSync(path.join(__dirname, `../frontend/public/media/agent/${name}.jpg`), Buffer.from(frame, 'base64'));
    }
  } finally { await browser.close(); }
})().catch(error => { console.error(error); process.exitCode = 1; });
