// capture_app.cjs: the real elixiary.com hero at iPhone width (393 css px, DPR 3), logged out, cookies REJECTED (09 §6b).
// Types a mood into the "Describe the cocktail you want" box, one frame per typed character; never presses Generate.
//   NODE_PATH=<npx cache>/node_modules node tools/capture_app.cjs <outdir> "<mood>"
const puppeteer = require('puppeteer-core'); const fs = require('fs'); const path = require('path');
const [out, mood] = process.argv.slice(2); fs.mkdirSync(out, { recursive: true });
(async () => {
  const b = await puppeteer.launch({ executablePath: '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', headless: true });
  const p = await b.newPage();
  await p.setUserAgent('Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.0 Mobile/15E148 Safari/604.1');
  await p.setViewport({ width: 393, height: 852, deviceScaleFactor: 3, isMobile: true, hasTouch: true });
  await p.goto('https://elixiary.com/', { waitUntil: 'networkidle2', timeout: 60000 });
  const rej = await p.$$eval('button', bs => { const x = bs.find(b => /reject all/i.test(b.textContent)); if (x) { x.click(); return true; } return false; });
  await new Promise(r => setTimeout(r, 800));
  const box = await p.$('textarea, input[type="text"]');
  await box.evaluate(e => e.scrollIntoView({ block: 'center' })); await p.evaluate(() => window.scrollTo(0, 0));
  await p.screenshot({ path: path.join(out, 'hero_000.png') });
  await box.focus();
  for (let i = 0; i < mood.length; i++) { await p.keyboard.type(mood[i]); if (i % 2 === 1 || i === mood.length - 1) await p.screenshot({ path: path.join(out, `hero_${String(i + 1).padStart(3, '0')}.png`) }); }
  const r = await box.boundingBox(); fs.writeFileSync(path.join(out, 'box.json'), JSON.stringify({ rejected: rej, box: r }));
  console.log('cookies rejected:', rej, 'box', JSON.stringify(r)); await b.close();
})().catch(e => { console.error(e); process.exit(1); });
