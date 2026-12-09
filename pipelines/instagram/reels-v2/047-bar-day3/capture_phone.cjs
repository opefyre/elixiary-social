// capture_phone.cjs (047): the REAL elixiary.com/the-bar page at phone width (390x844 CSS px, DPR 2), read-only (non-GET aborted,
// nothing submitted, Enter never pressed). Handle tags (.bar3d-overlay), the handle suggestion list (.find-list: it listed real handles) and the drawer are hidden.
// 1) load: screenshots every ~100 ms from navigation until the bar is drawn → <out>/load/l%04d.jpg (CDP screencast, + times.json)
// usage: node capture_phone.cjs <out>
const puppeteer = require('/Users/aboshifb/Desktop/Personal/Projects/elixiary-social/.tools/node_modules/puppeteer-core');
const fs = require('fs'), path = require('path'); const OUT = process.argv[2];
const HIDE = '.bar3d-overlay, .find-list, .find-miss, .drawer, .drawer-backdrop, .toast, .event-toast {display:none!important}';
(async () => {
  for (const d of ['load']) fs.mkdirSync(path.join(OUT, d), {recursive: true});
  const b = await puppeteer.launch({executablePath: '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', headless: 'new', args: ['--use-angle=metal', '--enable-gpu', '--ignore-gpu-blocklist']});
  const p = await b.newPage(); await p.setViewport({width: 390, height: 844, deviceScaleFactor: 2, isMobile: true, hasTouch: true});
  await p.setUserAgent('Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.0 Mobile/15E148 Safari/604.1');
  const blocked = []; await p.setRequestInterception(true);
  p.on('request', r => { if (r.method() !== 'GET') { blocked.push(r.method() + ' ' + r.url()); r.abort(); } else r.continue(); });
  await p.evaluateOnNewDocument(css => { const add = () => { const s = document.createElement('style'); s.textContent = css; (document.head || document.documentElement).appendChild(s); };
    if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', add); else add(); }, HIDE);
  const cdp = await p.target().createCDPSession(), t0 = Date.now(), times = []; let i = 0;   // CDP screencast: frames stream during navigation
  cdp.on('Page.screencastFrame', async f => { const k = i++; fs.writeFileSync(path.join(OUT, 'load', `l${String(k).padStart(4, '0')}.jpg`), Buffer.from(f.data, 'base64'));
    times.push([k, f.metadata.timestamp]); cdp.send('Page.screencastFrameAck', {sessionId: f.sessionId}).catch(() => {}); });
  await cdp.send('Page.startScreencast', {format: 'jpeg', quality: 95, maxWidth: 780, maxHeight: 1688, everyNthFrame: 1});
  await p.goto('https://elixiary.com/the-bar', {waitUntil: 'networkidle2', timeout: 120000});
  await new Promise(r => setTimeout(r, 6000)); await cdp.send('Page.stopScreencast');
  fs.writeFileSync(path.join(OUT, 'load', 'times.json'), JSON.stringify(times));
  console.log('load frames', i, 'blocked', JSON.stringify(blocked));
  await b.close();
})();
