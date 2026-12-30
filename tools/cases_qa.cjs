const fs = require('node:fs');
const path = require('node:path');
const assert = require('node:assert/strict');
const { createHash } = require('node:crypto');
const { chromium } = require('../frontend/node_modules/playwright-core');
const instances = require('../frontend/src/config/cases.json');
const base = process.argv[2] || 'http://127.0.0.1:5173';
const output = path.resolve(process.argv[3] || 'artifacts');
const root = path.resolve(__dirname, '..');
const manifest = require('./video-manifest.json');

async function readyVideo(video) {
  await video.evaluate(video => new Promise((resolve, reject) => {
    if (video.readyState >= 2) return resolve();
    const timer = setTimeout(() => reject(new Error(`Video timed out: ${video.currentSrc}`)), 15000);
    video.addEventListener('loadeddata', () => { clearTimeout(timer); resolve(); }, { once: true });
    video.addEventListener('error', () => { clearTimeout(timer); reject(new Error(`Video error: ${video.currentSrc}`)); }, { once: true });
  }));
  await video.evaluate(async video => { await video.play(); });
  await video.page().waitForFunction(() => [...document.querySelectorAll('video')].some(video => video.currentTime > 0 && !video.paused));
}

async function cards(page) {
  const buttons = page.locator('.demo-grid .case-card');
  assert.equal(await buttons.count(), 12);
  for (const grid of await page.locator('.demo-grid').all()) {
    const sizes = await grid.locator('.card-preview').evaluateAll(nodes => nodes.map(node => node.getBoundingClientRect()));
    assert(sizes.every(size => Math.abs(size.width / size.height - 16 / 9) < .01), 'Card previews must remain 16:9');
  }
  for (let i = 0; i < await buttons.count(); i++) {
    const button = buttons.nth(i);
    await button.click();
    const dialog = page.locator('dialog.case-dialog[open]');
    await readyVideo(dialog.locator('video'));
    const oldVideo = await dialog.locator('video').elementHandle();
    if (i % 2) await page.keyboard.press('Escape');
    else await dialog.getByRole('button', { name: '关闭视频' }).click();
    await page.waitForFunction(() => !document.querySelector('dialog.case-dialog[open]'));
    assert(await button.evaluate(node => document.activeElement === node), 'Focus was not restored');
    assert(await oldVideo.evaluate(video => video.paused), 'Closed video kept playing');
    assert.equal(await oldVideo.getAttribute('src'), null, 'Closed video retained its download source');
  }
}

async function screenshot(page, name) {
  // Load section images while leaving instance thumbnails lazy inside their scroll area.
  for (const section of ['.cases-hero', '#vehicle-cases', '#scenario-cases', '#structure-cases', '#agent-cases', '#instance-library', '.contact-footer']) {
    await page.locator(section).scrollIntoViewIfNeeded();
    await page.waitForTimeout(150);
  }
  await page.evaluate(() => window.scrollTo({ top: 0, behavior: 'instant' }));
  await page.waitForTimeout(200);
  assert(await page.locator('.hero-preview img, .card-preview img, .instance-poster img').evaluateAll(images => images.every(image => image.complete && image.naturalWidth > 0)), 'A visible cover failed to load');
  await page.screenshot({ path: path.join(output, name), fullPage: true });
}

(async () => {
  fs.mkdirSync(output, { recursive: true });
  assert.equal(instances.length, 41);
  assert.equal(new Set(instances.map(item => item.id)).size, 41);
  assert(!instances.some(item => item.project === 'BouncingBrick'));
  const additional = manifest.files.filter(entry => entry.path.startsWith('cases/'));
  assert.equal(additional.length, 6);
  for (const entry of additional) {
    assert(entry.faststart, `Missing faststart ${entry.path}`);
    assert.equal(createHash('sha256').update(fs.readFileSync(path.join(root, entry.source))).digest('hex'), entry.source_sha256);
    assert.equal(createHash('sha256').update(fs.readFileSync(path.join(root, 'frontend/public/media', entry.path))).digest('hex'), entry.sha256);
  }
  assert.deepEqual(instances.map(item => item.id), Array.from({ length: 41 }, (_, i) => String(i + 1).padStart(2, '0')));
  for (const item of instances) for (const file of ['poster.jpg', 'session.mp4', 'motion.mp4']) {
    const original = fs.readFileSync(path.join(root, '素材/视频文件/EchoMBDS-View-42', item.id, file));
    const web = fs.readFileSync(path.join(root, 'frontend/public/media/mbds', item.id, file));
    if (file.endsWith('.jpg')) assert(original.equals(web), `Poster mismatch ${item.id}`);
    else {
      const entry = manifest.files.find(entry => entry.path === `mbds/${item.id}/${file}`);
      assert(entry && entry.faststart, `Missing optimization record ${item.id}/${file}`);
      assert.equal(createHash('sha256').update(original).digest('hex'), entry.source_sha256);
      assert.equal(createHash('sha256').update(web).digest('hex'), entry.sha256);
    }
  }
  const browser = await chromium.launch({ channel: 'msedge', headless: true });
  try {
    for (const width of [1440, 390, 320, 1024]) {
      const page = await browser.newPage({ viewport: { width, height: 900 }, isMobile: width < 600, hasTouch: width < 600 });
      const errors = [];
      const mediaRequests = [];
      page.on('pageerror', error => errors.push(error.message));
      page.on('request', request => { if (request.url().endsWith('.mp4')) mediaRequests.push(request.url()); });
      await page.goto(`${base}/cases/`, { waitUntil: 'networkidle' });
      await page.locator('.cases-hero h1').waitFor();
      assert.equal(mediaRequests.length, 0, 'Initial load fetched videos');
      assert((await page.locator('.player-heading').textContent()).includes('13　双横臂悬架'));
      assert.equal(await page.locator('.instance-list button').count(), 41);
      assert.equal((await page.locator('.desktop-nav .active').textContent()).trim(), '案例演示');
      assert.equal(await page.locator('.desktop-nav a[href="/#capabilities"]').count(), 1);
      assert.equal(await page.locator('.section-nav a').count(), 5);
      for (const link of await page.locator('.section-nav a').all()) {
        const href = await link.getAttribute('href');
        assert.equal(await page.locator(href).count(), 1, `Missing section ${href}`);
      }
      assert(!(await page.evaluate(() => document.documentElement.scrollWidth > innerWidth)), `Overflow ${width}px`);
      if (width === 1440 || width === 390) {
        await page.reload({ waitUntil: 'networkidle' });
        await cards(page);
        const search = page.getByRole('searchbox');
        for (const term of ['13', '双横臂', 'CarSuspension']) {
          await search.fill(term);
          assert.equal(await page.locator('.instance-list button').count(), 1);
        }
        await search.fill('not-an-instance');
        assert(await page.locator('.empty-results').isVisible());
        await search.fill('');
        const seen = new Set();
        for (const category of ['车辆与悬架', '机构与传动', '机器人', '基础运动']) {
          await page.getByRole('button', { name: category, exact: true }).click();
          const ids = await page.locator('.instance-list button').allTextContents();
          for (const id of ids) seen.add(id.trim().slice(0, 2));
          assert.equal(ids.length, instances.filter(item => item.category === category).length);
        }
        assert.equal(seen.size, 41);
        await page.getByRole('button', { name: '全部实例', exact: true }).click();
        // Decode and play both files of every instance at desktop size.
        const toCheck = width === 1440 ? instances : [instances.find(item => item.project === 'CarSuspension'), instances[2]];
        for (const item of toCheck) {
          await search.fill(item.project);
          const entry = page.locator('.instance-list button').filter({ hasText: `${item.id}　${item.title}` });
          await entry.click();
          assert((await page.locator('.player-heading').textContent()).includes(item.project));
          assert.equal(await entry.getAttribute('aria-current'), 'true');
          await page.getByRole('button', { name: '完整操作', exact: true }).click();
          await readyVideo(page.locator('.instance-video'));
          assert((await page.locator('.instance-video').getAttribute('src')).endsWith(`/${item.id}/session.mp4`));
          await page.getByRole('button', { name: '只看动画', exact: true }).click();
          await readyVideo(page.locator('.instance-video'));
          assert((await page.locator('.instance-video').getAttribute('src')).endsWith(`/${item.id}/motion.mp4`));
        }
        await page.getByRole('combobox', { name: '播放速度' }).selectOption('1.5');
        assert.equal(await page.locator('.instance-video').evaluate(video => video.playbackRate), 1.5);
        await page.getByRole('button', { name: '下一例', exact: true }).click();
        assert.equal(await page.locator('.instance-list button[aria-current=true]').count(), 1);
        await page.getByRole('button', { name: '上一例', exact: true }).click();
        await search.fill('');
        await page.reload({ waitUntil: 'networkidle' });
        await screenshot(page, `echosim-cases-${width === 1440 ? 'desktop' : 'mobile'}.png`);
        if (width === 390) {
          await page.getByRole('button', { name: '打开导航菜单' }).click();
          assert(await page.locator('#mobile-menu').isVisible());
          assert.equal((await page.locator('#mobile-menu .active').textContent()).trim().replace('↗', '').trim(), '案例演示');
          await page.getByRole('button', { name: '关闭导航菜单' }).click();
        }
      }
      assert.deepEqual(errors, []);
      await page.close();
    }
    const home = await browser.newPage();
    let siteConfigRequests = 0;
    home.on('request', request => {
      if (new URL(request.url()).pathname === '/api/site-config/') siteConfigRequests++;
    });
    await home.goto(base, { waitUntil: 'networkidle' });
    const initialDocument = await home.evaluate(() => performance.timeOrigin);
    await home.getByRole('link', { name: /查看更多演示案例/ }).click();
    await home.locator('.cases-hero h1').waitFor();
    assert(home.url().endsWith('/cases/'));
    assert.equal(await home.evaluate(() => performance.timeOrigin), initialDocument);
    await home.goBack();
    await home.locator('#demo').waitFor();
    assert.equal(await home.evaluate(() => performance.timeOrigin), initialDocument);
    assert.equal(siteConfigRequests, 1, 'Internal navigation requested the site config again');
    console.log('Cases QA passed: responsive 1440/1024/390/320, five section anchors, direct access and refresh, homepage entry, all 12 dialogs and focus restoration on desktop/mobile, download cleanup, 41 source-verified optimized instances, all 82 videos decoded and played, search/categories, playback speed, modes, previous/next, contiguous numbering, lazy media and mobile navigation.');
  } finally { await browser.close(); }
})().catch(error => { console.error(error); process.exitCode = 1; });
