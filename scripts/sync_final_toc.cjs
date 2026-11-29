const fs = require('fs'), path = require('path'), os = require('os');

const deps = process.env.NODE_PATH || [
  path.join(os.homedir(), '.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules'),
  'C:/Users/Ming/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules'
].find(p => fs.existsSync(p));

const { chromium } = require(path.join(deps, 'playwright'));

function findBrowserExecutable() {
  const candidates = [
    '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',
    '/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge',
    'C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe',
    'C:/Program Files/Microsoft/Edge/Application/msedge.exe',
    'C:/Program Files/Google/Chrome/Application/chrome.exe'
  ];
  return candidates.find(p => fs.existsSync(p));
}

(async () => {
  const root = path.resolve(__dirname, '..');
  const maps = JSON.parse(fs.readFileSync(path.join(root, '排版成品/page-map.json'), 'utf8'));
  for (const kind of ['理论', '练习']) {
    const title = `英语认知句法${kind}全书`;
    const file = path.resolve(root, `排版成品/${title}（排版版）.html`);
    const b = await chromium.launch({
      executablePath: findBrowserExecutable(),
      headless: true
    });
    const p = await b.newPage();
    await p.goto('file:///' + file.replace(/\\/g, '/').replace(/^\/+/, ''));
    const state = await p.evaluate(pages => {
      const links = [...document.querySelectorAll('.toc > a')];
      for (const a of links) {
        const key = a.getAttribute('href').replace('#sec-', '');
        if (!pages[key]) throw Error('Missing page ' + key);
        a.querySelector('.toc-pg').textContent = pages[key];
      }
      const subLinks = [...document.querySelectorAll('.chapter-index a')];
      let subFilled = 0;
      for (const a of subLinks) {
        const key = a.getAttribute('href').replace('#', '');
        const pgEl = a.querySelector('.toc-pg');
        if (pgEl && pages[key]) {
          pgEl.textContent = pages[key];
          subFilled++;
        }
      }
      return {
        parts: links.length,
        subsections: subLinks.length,
        subFilled,
        brokenLinks: [...document.querySelectorAll('a[href^="#"]')]
          .filter(a => !document.getElementById(a.hash.slice(1)))
          .map(a => a.hash)
      };
    }, maps[kind]);
    await p.evaluate(() => document.fonts.ready);
    const updatedHtml = await p.content();
    fs.writeFileSync(file, updatedHtml);
    fs.writeFileSync(path.resolve(root, `定稿打印版/多元配色修订版/${title}（排版版）.html`), updatedHtml);
    await p.emulateMedia({ media: 'print' });
    await p.pdf({
      path: path.resolve(root, `排版成品/${title}（排版版）.pdf`),
      format: 'A4',
      printBackground: true,
      displayHeaderFooter: true,
      headerTemplate: '<div></div>',
      footerTemplate: `<div style="width:100%;padding:0 17mm;font-size:8px;color:#667788;display:flex;justify-content:space-between"><span>${title}</span><span class="pageNumber"></span></div>`,
      preferCSSPageSize: true,
      timeout: 120000,
      outline: true
    });
    await b.close();
    console.log(kind, JSON.stringify(state));
  }
})().catch(e => {
  console.error(e);
  process.exit(1);
});
