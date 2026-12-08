// Renders a support document's HTML source to a one-page A4 PDF beside it.
//   node support/render.js "support/PG Builder Commands - Cheat Sheet.html"
// Needs Playwright with Chromium, and DM Sans installed (tools/install_fonts.sh).
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const src = path.resolve(process.argv[2]);
  const out = src.replace(/\.html$/, '.pdf');
  const browser = await chromium.launch();
  const page = await browser.newPage();
  await page.goto('file://' + src);
  await page.evaluate(() => document.fonts.ready);
  const over = await page.evaluate(() => { const e = document.querySelector('.page'); return e ? e.scrollHeight - e.clientHeight : 0; });
  if (over > 0) console.warn('Warning: the content is ' + over + 'px taller than the page and is cut off. Shorten it first.');
  await page.pdf({ path: out, format: 'A4', printBackground: true, margin: { top: 0, right: 0, bottom: 0, left: 0 } });
  await browser.close();
  console.log('Wrote ' + out);
})();
