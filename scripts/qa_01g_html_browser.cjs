const fs = require("node:fs/promises");
const path = require("node:path");
const puppeteer = require("puppeteer");

async function main() {
  const root = path.resolve(process.argv[2]);
  const candidate = path.resolve(process.argv[3]);
  const edge = process.argv[4] || "C:\\Program Files (x86)\\Microsoft\\Edge\\Application\\msedge.exe";
  const pages = ["index.html", "教材.html", "课后练习.html", "self-check.html"];
  const viewports = [
    { name: "desktop", width: 1440, height: 1000, isMobile: false, hasTouch: false },
    { name: "mobile", width: 390, height: 844, isMobile: true, hasTouch: true },
  ];
  const screenshotDir = path.join(candidate, "qa", "browser-puppeteer");
  await fs.mkdir(screenshotDir, { recursive: true });
  const browser = await puppeteer.launch({
    headless: true,
    executablePath: edge,
    args: ["--no-sandbox", "--allow-file-access-from-files"],
  });
  const results = [];
  const failures = [];
  let version;
  try {
    version = await browser.version();
    for (const file of pages) {
      for (const viewport of viewports) {
        const page = await browser.newPage();
        const pageErrors = [];
        page.on("pageerror", e => pageErrors.push(String(e)));
        page.on("console", msg => { if (msg.type() === "error") pageErrors.push(msg.text()); });
        await page.setViewport({
          width: viewport.width,
          height: viewport.height,
          deviceScaleFactor: viewport.isMobile ? 2 : 1,
          isMobile: viewport.isMobile,
          hasTouch: viewport.hasTouch,
        });
        const url = "file:///" + path.join(candidate, file).replace(/\\/g, "/");
        const response = await page.goto(url, { waitUntil: "networkidle0" });
        await page.evaluate(async () => {
          const imgs = [...document.images];
          for (const img of imgs) img.loading = "eager";
          await Promise.all(imgs.map(img => img.decode().catch(() => null)));
        });
        const metrics = await page.evaluate(() => {
          const root = document.documentElement;
          const main = document.querySelector("main");
          return {
            title: document.title,
            viewportWidth: window.innerWidth,
            clientWidth: root.clientWidth,
            documentScrollWidth: root.scrollWidth,
            bodyScrollWidth: document.body.scrollWidth,
            mainWidth: main ? Math.round(main.getBoundingClientRect().width) : null,
            h1Count: document.querySelectorAll("h1").length,
            brokenImages: [...document.images].filter(x => !x.complete || x.naturalWidth === 0).map(x => x.src),
          };
        });
        const screenshot = path.join(screenshotDir, file.replace(".html", "") + "-" + viewport.name + ".png");
        await page.screenshot({ path: screenshot, fullPage: false });
        if (file === "教材.html") {
          const images = await page.$$("img");
          for (let i = 0; i < images.length; i++) {
            await images[i].evaluate(el => el.scrollIntoView({ block: "center" }));
            await new Promise(resolve => setTimeout(resolve, 250));
            await page.screenshot({ path: path.join(screenshotDir, `教材-figure-${i + 1}-${viewport.name}.png`), fullPage: false });
          }
        }
        const overflow = metrics.documentScrollWidth > metrics.clientWidth + 1 || metrics.bodyScrollWidth > metrics.clientWidth + 1;
        const ok = (!response || response.status() === 200) && !overflow && metrics.h1Count === 1 && !metrics.brokenImages.length && !pageErrors.length;
        if (!ok) failures.push({ file, viewport: viewport.name, status: response?.status(), overflow, metrics, pageErrors });
        results.push({ file, viewport: viewport.name, status: response?.status(), overflow, metrics, pageErrors, screenshot });
        await page.close();
      }
    }
  } finally {
    await browser.close();
  }
  const result = { browser: "Microsoft Edge via Puppeteer", version, status: failures.length ? "fail" : "pass", failures, results };
  console.log(JSON.stringify(result, null, 2));
  if (failures.length) process.exit(1);
}
main().catch(e => { console.error(e); process.exit(1); });
