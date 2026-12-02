// Render a batch of HTML pages to JPEG screenshots with the preinstalled Chromium.
// Usage: node render_html.js jobs.json
// jobs.json: [{"html": "/abs/page.html", "out": "/abs/out.jpg", "width": 412, "height": 915, "dsf": 2.625, "quality": 90}]
const fs = require('fs');
const { chromium } = require('playwright');

(async () => {
  const jobs = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
  const browser = await chromium.launch();
  for (const j of jobs) {
    const context = await browser.newContext({
      viewport: { width: j.width || 412, height: j.height || 915 },
      deviceScaleFactor: j.dsf || 2.625,
    });
    const page = await context.newPage();
    await page.goto('file://' + j.html, { waitUntil: 'load' });
    await page.waitForTimeout(150);
    await page.screenshot({ path: j.out, type: 'jpeg', quality: j.quality || 90, fullPage: false });
    await context.close();
  }
  await browser.close();
})().catch((e) => { console.error(e); process.exit(1); });
