// node render.js in.html out.png  (Playwright, 1280x720)
const { chromium } = require('playwright');
const path = require('path'), url = require('url');
(async () => {
  const [inp, out] = process.argv.slice(2);
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1280, height: 720 }, deviceScaleFactor: 1 });
  await p.goto(url.pathToFileURL(path.resolve(inp)).href);
  await p.evaluate(() => document.fonts.ready);
  await p.waitForTimeout(300);
  await p.screenshot({ path: out });
  await b.close();
})();
