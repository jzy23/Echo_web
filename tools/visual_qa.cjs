const fs = require("node:fs");
const path = require("node:path");

function loadPlaywright() {
  const candidates = [
    process.env.PLAYWRIGHT_MODULE_PATH,
    "playwright",
    "playwright-core",
    path.resolve(process.cwd(), "frontend", "node_modules", "playwright-core"),
    path.resolve(path.dirname(process.execPath), "..", "node_modules", "playwright"),
    path.resolve(path.dirname(process.execPath), "..", "node_modules", "playwright-core"),
  ].filter(Boolean);

  for (const candidate of candidates) {
    try {
      return require(candidate);
    } catch (error) {
      if (error.code !== "MODULE_NOT_FOUND") throw error;
    }
  }

  throw new Error(
    "Playwright is unavailable. Run `pnpm install` in frontend/ before visual QA.",
  );
}

const { chromium } = loadPlaywright();


const previewUrl = process.argv[2] || "http://127.0.0.1:5173";
const outputDirectory = process.argv[3] || path.join(process.cwd(), "artifacts");

function assert(condition, message) {
  if (!condition) throw new Error(message);
}

async function assertInternalAnchorsResolve(page) {
  const missingTargets = await page.locator('a[href^="#"]').evaluateAll((links) =>
    links.flatMap((link) => {
      const href = link.getAttribute("href");
      const id = href ? decodeURIComponent(href.slice(1)) : "";
      return id && document.getElementById(id) ? [] : [href || "(empty href)"];
    }),
  );

  assert(
    missingTargets.length === 0,
    `Internal anchor targets are missing: ${missingTargets.join(", ")}`,
  );
}

async function assertPrimarySectionsExist(page) {
  const sectionIds = [
    "echosim",
    "workflow",
    "capabilities",
    "applications",
    "demo",
    "technology",
    "contact",
    "about",
  ];
  const missingSections = await page.evaluate(
    (ids) => ids.filter((id) => !document.getElementById(id)),
    sectionIds,
  );

  assert(
    missingSections.length === 0,
    `Main page sections are missing: ${missingSections.join(", ")}`,
  );
}

async function assertDemoExperience(page) {
  const demoSection = page.locator("#demo");
  await demoSection.scrollIntoViewIfNeeded();

  const mainCase = demoSection.locator(".main-case");
  assert((await mainCase.count()) === 1, "The featured demo card is missing");
  assert(
    (await mainCase.locator(".case-facts").textContent()).includes("12 款单车、带挂及多轴车型") &&
      (await mainCase.locator(".case-facts").textContent()).includes("跨平台仿真结果一致性验证") &&
      (await mainCase.locator(".case-facts").textContent()).includes("整车动力学模型对标"),
    "The featured demo metadata is incomplete",
  );

  const fullDemoButton = page.getByRole("button", { name: /观看对比报告/ });
  assert((await fullDemoButton.count()) === 1, "The complete demo action is missing");
  assert(
    await fullDemoButton.evaluate((button) => button.tabIndex >= 0),
    "The complete demo action is not keyboard focusable",
  );

  await fullDemoButton.focus();
  assert(
    await fullDemoButton.evaluate((button) => document.activeElement === button),
    "The complete demo action cannot receive focus",
  );
  const focusOutline = await fullDemoButton.evaluate((button) => {
    const styles = getComputedStyle(button);
    return { style: styles.outlineStyle, width: Number.parseFloat(styles.outlineWidth) };
  });
  assert(
    focusOutline.style !== "none" && focusOutline.width >= 2,
    "The complete demo action does not have a clear focus indicator",
  );

  await fullDemoButton.click();
  const mainVideo = mainCase.locator("video.main-video");
  await mainVideo.waitFor();
  const source = await mainVideo.getAttribute("src");
  assert(source === "/media/vehicle-comparison.mp4", `Unexpected featured video URL: ${source}`);
  assert(await mainVideo.evaluate((video) => video.controls), "The featured video has no controls");

  const response = await page.request.get(new URL(source, previewUrl).href);
  assert(response.ok(), `Featured demo video is unavailable: HTTP ${response.status()}`);
  await response.dispose();

  assert((await demoSection.locator(".case-card").count()) === 0, "Supporting cases should be on the independent cases page");
  assert((await demoSection.getByRole("link", { name: /查看更多演示案例/ }).getAttribute("href")) === "/cases/", "Cases entry is missing");
  assert((await demoSection.locator(".model-grid figure").count()) === 4, "Homepage model examples are incomplete");

  await page.reload({ waitUntil: "networkidle" });
  await page.locator("#hero-title").waitFor();
}

async function assertTechnicalFlow(page) {
  const flow = page.locator("section.adams-flow");
  await flow.scrollIntoViewIfNeeded();
  assert((await flow.count()) === 1, "The ADAMS workflow is missing");
  assert((await flow.locator("summary, .summary-action").count()) === 0, "The ADAMS workflow still has collapse controls");
  assert(await flow.locator(".adams-flow-grid").isVisible(), "The ADAMS workflow is not expanded by default");
  await flow.locator(".adams-flow-heading").click();
  assert(await flow.locator(".adams-flow-grid").isVisible(), "Clicking the heading collapsed the workflow");
  await flow.locator("img").evaluateAll((images) => Promise.all(images.map((image) => image.decode())));
  assert((await flow.locator(".adams-flow-grid > li").count()) === 6, "Expected six ADAMS workflow steps");

  const failedImages = await flow.locator("img").evaluateAll((images) =>
    images
      .filter((image) => !image.complete || image.naturalWidth === 0)
      .map((image) => image.getAttribute("src")),
  );
  assert(failedImages.length === 0, `ADAMS workflow images failed to load: ${failedImages.join(", ")}`);
}

async function assertContactExperience(page, screenshotName) {
  const consultButton = page.getByRole("button", { name: "联系咨询" });
  assert(await consultButton.isVisible(), "The contact consultation button is missing");

  await consultButton.click();
  const dialog = page.locator("dialog.contact-dialog[open]");
  await dialog.waitFor();
  assert(await dialog.isVisible(), "The contact consultation dialog did not open");
  assert(
    (await dialog.locator('a[href="mailto:ruiyuzongheng@163.com"]').count()) === 1,
    "The contact dialog email link is missing",
  );
  assert(
    (await dialog.locator('a[href="tel:13844222412"]').count()) === 1,
    "The contact dialog phone link is missing",
  );
  assert(
    await page.locator("body.dialog-open").count(),
    "The page did not lock while the contact dialog was open",
  );
  await page.screenshot({ path: path.join(outputDirectory, screenshotName), fullPage: false });

  await dialog.getByRole("button", { name: "关闭联系咨询" }).click();
  assert(!(await dialog.isVisible()), "The contact consultation dialog did not close");
  await page.waitForFunction(() => !document.body.classList.contains("dialog-open"));
  assert(
    (await page.locator("body.dialog-open").count()) === 0,
    "The page remained locked after closing the contact dialog",
  );

  const locationBefore = page.url();
  const heroContact = page.getByRole("button", { name: "联系技术团队", exact: true });
  await heroContact.click();
  await dialog.waitFor();
  assert(page.url() === locationBefore, "The hero contact action changed the URL");
  assert((await dialog.locator('a[href="mailto:ruiyuzongheng@163.com"]').count()) === 1, "Hero contact email is missing");
  assert((await dialog.locator('a[href="tel:13844222412"]').count()) === 1, "Hero contact phone is missing");
  await page.keyboard.press("Escape");
  await page.waitForFunction(() => !document.body.classList.contains("dialog-open"));
  assert(await heroContact.evaluate((button) => document.activeElement === button), "Hero contact focus was not restored");

  const footerPhone = page.locator('.footer-contact a[href="tel:13844222412"]');
  const icpLink = page.getByRole("link", { name: "吉ICP备2026012889号" });
  assert((await footerPhone.count()) === 1, "The footer phone link is missing");
  assert((await icpLink.count()) === 1, "The ICP record link is missing");
  assert(
    (await icpLink.getAttribute("href")) === "https://beian.miit.gov.cn/",
    "The ICP record link does not target the MIIT filing system",
  );
}

async function loadLazyImagesForScreenshot(page) {
  await page.evaluate(async () => {
    document.querySelectorAll("details:not([open])").forEach((details) => {
      details.dataset.qaOpened = "true";
      details.open = true;
    });

    const step = Math.max(Math.floor(window.innerHeight * 0.75), 300);
    const bottom = document.documentElement.scrollHeight - window.innerHeight;
    const previousScrollBehavior = document.documentElement.style.scrollBehavior;
    document.documentElement.style.scrollBehavior = "auto";

    for (let offset = 0; offset <= bottom; offset += step) {
      window.scrollTo(0, offset);
      await new Promise((resolve) => setTimeout(resolve, 80));
    }

    window.scrollTo(0, 0);
    document.documentElement.style.scrollBehavior = previousScrollBehavior;
  });

  await page.waitForTimeout(500);
  const unloadedImages = await page.locator('img[loading="lazy"]').evaluateAll((images) =>
    images
      .filter((image) => !image.complete || image.naturalWidth === 0)
      .map((image) => image.currentSrc || image.getAttribute("src")),
  );
  assert(
    unloadedImages.length === 0,
    `Lazy-loaded images failed to load: ${unloadedImages.join(", ")}`,
  );

  await page.evaluate(() => {
    document.querySelectorAll('details[data-qa-opened="true"]').forEach((details) => {
      details.open = false;
      delete details.dataset.qaOpened;
    });
  });
}

async function inspectPage(page, screenshotName) {
  await page.goto(previewUrl, { waitUntil: "networkidle" });
  await page.locator("#hero-title").waitFor();
  await assertInternalAnchorsResolve(page);
  await assertPrimarySectionsExist(page);
  const headerLabels = await page.locator(".desktop-nav a").allTextContents();
  assert(!headerLabels.some((label) => ["EchoSim", "应用场景", "技术支持", "关于我们"].includes(label.trim())), "Removed header navigation labels are still present");

  const slideCount = await page.locator(".image-stage img").count();
  const firstCaption = await page.locator(".visual-caption strong").textContent();
  const titleBefore = await page.locator("#hero-title").boundingBox();

  assert(slideCount === 3, `Expected 3 slides, found ${slideCount}`);
  assert(firstCaption?.includes("整车动力学"), "The first slide is not active");
  assert((await page.locator('[role="tab"]').count()) === 0, "Carousel uses incomplete tab semantics");
  assert(
    (await page.getByRole("button", { name: /显示第 1 张/ }).getAttribute("aria-current")) ===
      "true",
    "Active carousel indicator is not exposed",
  );

  await page.getByRole("button", { name: "下一张" }).click();
  await page.waitForTimeout(750);

  const secondCaption = await page.locator(".visual-caption strong").textContent();
  const titleAfter = await page.locator("#hero-title").boundingBox();
  const overflow = await page.evaluate(
    () => document.documentElement.scrollWidth > document.documentElement.clientWidth,
  );
  const alignment = await page.evaluate(() => {
    const header = document.querySelector(".header-inner").getBoundingClientRect();
    const hero = document.querySelector(".hero-carousel").getBoundingClientRect();
    return {
      leftDifference: Math.abs(header.left - hero.left),
      rightDifference: Math.abs(
        document.documentElement.clientWidth - header.right -
          (document.documentElement.clientWidth - hero.right),
      ),
    };
  });

  assert(secondCaption?.includes("底盘系统建模"), "Next-slide control did not update the image");
  assert(titleBefore?.x === titleAfter?.x, "Fixed hero copy moved when the slide changed");
  assert(!overflow, "The page has horizontal overflow");
  assert(alignment.leftDifference < 1, "Hero does not align with the logo-side header edge");
  assert(alignment.rightDifference < 1, "Hero left and right margins are not symmetrical");

  await page.screenshot({ path: path.join(outputDirectory, screenshotName), fullPage: false });

  if (screenshotName.includes("desktop")) {
    await page.getByRole("button", { name: /显示第 3 张/ }).click();
    await page.waitForTimeout(750);
    const thirdCaption = await page.locator(".visual-caption strong").textContent();
    assert(thirdCaption?.includes("场景与工况"), "Third slide did not render");
    await page.screenshot({
      path: path.join(outputDirectory, "echosim-hero-desktop-third-slide.png"),
      fullPage: false,
    });

    await page.getByRole("button", { name: /显示第 1 张/ }).click();
    await page.locator("#hero-gallery").dispatchEvent("pointerdown", {
      isPrimary: true,
      clientX: 240,
    });
    await page.locator("#hero-gallery").dispatchEvent("pointercancel", { isPrimary: true });
    await page.waitForTimeout(5900);
    const captionAfterCancel = await page.locator(".visual-caption strong").textContent();
    assert(captionAfterCancel?.includes("底盘系统建模"), "Autoplay did not recover after pointer cancel");

    await page.locator("#echosim").hover();
    await page.waitForTimeout(4300);
    const captionWhileHovered = await page.locator(".visual-caption strong").textContent();
    assert(captionWhileHovered?.includes("场景与工况"), "Autoplay paused while the carousel was hovered");
  }
}

async function main() {
  fs.mkdirSync(outputDirectory, { recursive: true });
  const browser = await chromium.launch({ channel: "msedge", headless: true });

  try {
    const desktop = await browser.newPage({ viewport: { width: 1440, height: 900 } });
    await inspectPage(desktop, "echosim-hero-desktop.png");
    await assertContactExperience(desktop, "echo-web-contact-dialog-desktop.png");
    await assertDemoExperience(desktop);
    await assertTechnicalFlow(desktop);
    await loadLazyImagesForScreenshot(desktop);
    await desktop.screenshot({
      path: path.join(outputDirectory, "echosim-homepage-desktop-full.png"),
      fullPage: true,
    });
    await desktop.locator('.desktop-nav').getByRole('link', { name: '案例演示', exact: true }).click();
    await desktop.locator('.cases-hero h1').waitFor();
    assert(new URL(desktop.url()).pathname === '/cases/', 'Desktop cases navigation did not open the cases page');

    const mobile = await browser.newPage({
      viewport: { width: 390, height: 844 },
      isMobile: true,
      hasTouch: true,
    });
    await inspectPage(mobile, "echosim-hero-mobile.png");
    await assertContactExperience(mobile, "echo-web-contact-dialog-mobile.png");
    await assertTechnicalFlow(mobile);
    await loadLazyImagesForScreenshot(mobile);
    await mobile.screenshot({
      path: path.join(outputDirectory, "echosim-homepage-mobile-full.png"),
      fullPage: true,
    });

    await mobile.getByRole("button", { name: "打开导航菜单" }).click();
    assert(await mobile.locator("#mobile-menu").isVisible(), "Mobile navigation did not open");
    await assertInternalAnchorsResolve(mobile);
    const mobileLabels = await mobile.locator("#mobile-menu a").allTextContents();
    assert(!mobileLabels.some((label) => /EchoSim|应用场景|技术支持|关于我们/.test(label)), "Removed mobile navigation labels are still present");

    await mobile.locator('#mobile-menu').getByRole('link', { name: /案例演示/ }).click();
    await mobile.locator('.cases-hero h1').waitFor();
    assert(new URL(mobile.url()).pathname === '/cases/', 'Mobile cases navigation did not open the cases page');

    for (const width of [1440, 1024, 390]) {
      const careers = await browser.newPage({ viewport: { width, height: 900 } });
      await careers.goto(new URL("/careers/", previewUrl).href, { waitUntil: "networkidle" });
      await careers.locator("#careers-title").waitFor();
      const jobTitles = await careers.locator(".position-item summary").allTextContents();
      assert(jobTitles.length === 4, `Expected four positions at ${width}px`);
      assert((await careers.locator(".work-icon").count()) === 3 && (await careers.locator(".work-number").count()) === 0, "Work icons did not replace numeric labels");
      assert((await careers.locator(".positions-email a").textContent()).trim() === "ruiyuzongheng@163.com", "Application email is missing beside open positions");
      assert(jobTitles[0].includes("软件研发人员") && jobTitles[3].includes("行政秘书"), "Job titles do not match the source document");
      const activeLink = careers.locator(".desktop-nav a.active");
      assert((await activeLink.count()) === 1 && (await activeLink.textContent()).trim() === "加入我们", "Careers navigation state is incorrect");
      assert(!(await careers.evaluate(() => document.documentElement.scrollWidth > document.documentElement.clientWidth)), `Careers page overflows at ${width}px`);
      const firstJob = careers.locator(".position-item").first();
      await firstJob.locator("summary").click();
      assert(await firstJob.evaluate((node) => node.open), "Job requirements did not expand");
      assert((await firstJob.locator("li").count()) === 5, "Job requirements are incomplete");
      assert((await firstJob.locator("a").getAttribute("href")).startsWith("mailto:ruiyuzongheng@163.com"), "Application email is incorrect");
      assert(await careers.locator(".contact-cta").count() === 0, "Homepage contact banner appears on careers page");
      assert((await careers.locator(".desktop-nav a").first().getAttribute("href")) === "/#top", "Home navigation does not return to the homepage");
      await careers.evaluate(() => window.scrollTo(0, 0));
      await careers.waitForTimeout(100);
      await careers.screenshot({ path: path.join(outputDirectory, `echosim-careers-${width}.png`), fullPage: true });
      await careers.close();
    }

    const loadingPage = await browser.newPage({ viewport: { width: 1280, height: 800 } });
    await loadingPage.route("**/api/site-config/", async (route) => {
      await new Promise((resolve) => setTimeout(resolve, 700));
      await route.continue();
    });
    await loadingPage.goto(previewUrl, { waitUntil: "domcontentloaded" });
    assert(await loadingPage.locator('[aria-busy="true"]').isVisible(), "Loading skeleton was not shown");
    await loadingPage.screenshot({
      path: path.join(outputDirectory, "echosim-config-loading.png"),
      fullPage: false,
    });
    await loadingPage.locator("#hero-title").waitFor();

    const errorPage = await browser.newPage({ viewport: { width: 1280, height: 800 } });
    await errorPage.route("**/api/site-config/", (route) =>
      route.fulfill({ status: 503, contentType: "application/json", body: "{}" }),
    );
    await errorPage.goto(previewUrl, { waitUntil: "networkidle" });
    assert(await errorPage.getByRole("alert").isVisible(), "Configuration error state was not shown");
    assert(
      await errorPage.getByRole("button", { name: "重新加载" }).isVisible(),
      "Configuration error state has no retry action",
    );
    await errorPage.screenshot({
      path: path.join(outputDirectory, "echosim-config-error.png"),
      fullPage: false,
    });

    console.log(
      "Visual QA passed: homepage and careers responsive layouts, career positions and email, contact dialog and filing link, internal anchors, featured case playback, independent cases entry, ADAMS workflow, model gallery, carousel semantics, loading and error states, and mobile menu.",
    );
  } finally {
    await browser.close();
  }
}

main().catch((error) => {
  console.error(error);
  process.exitCode = 1;
});
