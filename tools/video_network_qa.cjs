// Exercise the production build with a cold cache and a 3 Mbps download limit.
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const { chromium } = require('../frontend/node_modules/playwright-core');
const base = process.argv[2] || 'http://127.0.0.1:4183';
const output = path.resolve('artifacts/video-optimization');

(async () => {
  fs.mkdirSync(output, { recursive: true });
  const browser = await chromium.launch({ channel: 'msedge', headless: true });
  try {
    const page = await browser.newPage({ viewport: { width: 1440, height: 900 } });
    const session = await page.context().newCDPSession(page);
    await session.send('Network.enable');
    await session.send('Network.setCacheDisabled', { cacheDisabled: true });
    await session.send('Network.emulateNetworkConditions', {
      offline: false, latency: 80, downloadThroughput: 3_000_000 / 8,
      uploadThroughput: 1_000_000 / 8,
    });
    const requests = [];
    const errors = [];
    page.on('request', request => { if (new URL(request.url()).pathname.endsWith('.mp4')) requests.push(request.url()); });
    page.on('pageerror', error => errors.push(error.message));
    await page.goto(base, { waitUntil: 'networkidle' });
    await page.locator('#hero-title').waitFor();
    assert.equal(requests.length, 0, 'Homepage fetched video before a click');
    await page.goto(`${base}/cases/`, { waitUntil: 'networkidle' });
    await page.locator('.cases-hero h1').waitFor();
    assert.equal(requests.length, 0, 'Cases page fetched video before a click');

    // Formerly the largest/highest bitrate animation (10.49 MB / 6 seconds).
    await page.getByRole('searchbox').fill('15');
    await page.locator('.instance-list button').click();
    const started = Date.now();
    await page.getByRole('button', { name: '只看动画', exact: true }).click();
    await page.waitForFunction(() => {
      const video = document.querySelector('.instance-video');
      return video && video.currentTime > 0.1 && !video.paused;
    }, null, { timeout: 15000 });
    const startupMs = Date.now() - started;
    await page.locator('.instance-video').evaluate(video => {
      window.videoWaits = [];
      video.addEventListener('waiting', () => window.videoWaits.push(video.currentTime));
    });
    await page.waitForFunction(() => document.querySelector('.instance-video')?.ended, null, { timeout: 20000 });
    const waits = await page.evaluate(() => window.videoWaits);
    assert.equal(waits.length, 0, 'Video stalled after starting at 3 Mbps');
    await page.screenshot({ path: path.join(output, 'video-3mbps-desktop.png'), fullPage: true });

    await page.getByRole('button', { name: '完整操作', exact: true }).click();
    const oldVideo = await page.locator('.instance-video').elementHandle();
    const rangeResponse = await page.request.get(`${base}/media/mbds/15/motion.mp4`, {
      headers: { Range: 'bytes=0-1023' },
    });
    assert.equal(rangeResponse.status(), 206, 'Server did not support range requests');
    assert.equal((await rangeResponse.body()).length, 1024);
    await page.locator('.case-card').first().click();
    assert.equal(await page.locator('.instance-video').count(), 0, 'Background player was retained');
    assert.equal(await oldVideo.getAttribute('src'), null, 'Background download source was retained');
    await page.locator('dialog[open] video').waitFor();
    await page.keyboard.press('Escape');
    await page.waitForFunction(() => !document.querySelector('dialog[open]'));
    await page.setViewportSize({ width: 390, height: 844 });
    await page.locator('#instance-library').scrollIntoViewIfNeeded();
    await page.getByRole('button', { name: '只看动画', exact: true }).click();
    await page.waitForFunction(() => document.querySelector('.instance-video')?.currentTime > 0.1);
    await page.screenshot({ path: path.join(output, 'video-3mbps-mobile.png'), fullPage: true });
    assert.deepEqual(errors, []);
    const result = { downloadMbps: 3, latencyMs: 80, coldCache: true,
      tested: 'mbds/15/motion.mp4', startupMs, stallsAfterStartup: waits.length,
      rangeStatus: rangeResponse.status(), initialVideoRequests: 0,
      sourceCleanup: 'passed', mobilePlayback: 'passed' };
    fs.writeFileSync(path.join(output, 'network-results.json'), JSON.stringify(result, null, 2));
    console.log(JSON.stringify(result, null, 2));
  } finally { await browser.close(); }
})().catch(error => { console.error(error); process.exitCode = 1; });
