const fs = require('fs');
const path = require('path');
const os = require('os');

const root = path.resolve(__dirname, '..');
const deps = process.env.NODE_PATH || [
  path.join(os.homedir(), '.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules'),
  'C:/Users/Ming/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules'
].find(p => fs.existsSync(p));

const { marked } = require(path.join(deps, 'marked'));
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

const css = `
@page{size:A4;margin:19mm 17mm 20mm}@page:left{margin:19mm 20mm 20mm 15mm}@page:right{margin:19mm 15mm 20mm 20mm}*{box-sizing:border-box}body{margin:0;color:#202b36;font:11pt/1.75 "Times New Roman","Microsoft YaHei",serif;background:#eef1f5;hyphens:auto;-webkit-hyphens:auto}main{max-width:900px;margin:30px auto;background:white;padding:60px;box-shadow:0 6px 30px #21344b15}h1,h2,h3,h4,h5,h6{font-family:"Microsoft YaHei",sans-serif;line-height:1.45;break-after:avoid;page-break-after:avoid;overflow-wrap:anywhere}h1{font-size:25pt;color:#153955}h2{font-size:17pt;margin:1.8em 0 .7em;color:#153955;border-bottom:1px solid #c6d5df;padding-bottom:.35em}h3{font-size:13.5pt;color:#205771;margin:1.6em 0 .6em}h4,h5,h6{font-size:11.5pt;margin:1.3em 0 .5em}.step-card{margin:0.85em 0;padding:12px 16px;background:#f4f8fb;border-left:4px solid #205775;border-radius:4px;break-inside:avoid;box-shadow:0 1px 3px rgba(0,0,0,0.02)}.step-title{font:700 11pt/1.5 "Microsoft YaHei";color:#153955;margin-bottom:6px}.step-body{font-size:11pt;line-height:1.75}.subtopic-lead{font-size:11pt;font-weight:700;color:#153955;margin:1.15em 0 .45em;line-height:1.5;break-after:avoid;page-break-after:avoid;display:flex;align-items:center;gap:6px}.subtopic-bar{color:#205775;font-size:10.5pt;line-height:1}p{margin:.6em 0;orphans:3;widows:3}li{margin:.3em 0;orphans:3;widows:3}ul,ol{padding-left:1.8em}strong{color:#153955}a{color:#225c78;text-decoration:none}blockquote{margin:1.1em 0;padding:12px 18px;border:1px solid #cbdde9;border-left:5px solid #205775;background:#f4f8fb;border-radius:4px;box-shadow:0 1px 3px rgba(0,0,0,0.02);orphans:3;widows:3}blockquote p{margin:.45em 0;line-height:1.68}blockquote p:first-of-type{margin-top:0}blockquote p:last-of-type{margin-bottom:0}blockquote.theory{border-left-color:#205775;border-color:#c8dce8;background:#f4f8fb}blockquote.example{border-left-color:#236965;border-color:#c4e2df;background:#f1f8f7}blockquote.practice{break-inside:avoid !important;page-break-inside:avoid !important;border-left-color:#96621f;border-color:#ebdcb8;background:#faf5eb}blockquote.warning{border-left-color:#b84e20;border-color:#f2d2c2;background:#fff5ef}blockquote.answer{border-left-color:#386f4a;border-color:#c6e4d0;background:#f1f8f3;break-inside:avoid}.callout-label{break-after:avoid !important;page-break-after:avoid !important;font:700 10.5pt "Microsoft YaHei";color:#1b4a63;margin-bottom:8px;padding-bottom:5px;border-bottom:1px dashed #cfdfe9;letter-spacing:0.02em}blockquote.theory .callout-label{color:#1b4a63;border-bottom-color:#cfdfe9}blockquote.example .callout-label{color:#1b5450;border-bottom-color:#c4dedb}blockquote.practice .callout-label{color:#794e18;border-bottom-color:#e4d3ab}blockquote.warning .callout-label{color:#9c3e16;border-bottom-color:#edd0c0}blockquote.answer .callout-label{color:#29593a;border-bottom-color:#c3dfcd}code{font-family:Consolas,"Microsoft YaHei",monospace;font-size:.92em;white-space:normal;overflow-wrap:anywhere;background:#f1f3f5;padding:.1em .25em}pre{white-space:pre-wrap;overflow-wrap:anywhere;border:1px solid #d9e2e8;background:#f6f8fa;padding:12px;line-height:1.55}pre code{padding:0;background:none}table{border-collapse:collapse;width:100%;font-size:9.5pt;margin:1em 0}th,td{border:1px solid #cbd5dd;padding:7px 9px;vertical-align:top;overflow-wrap:anywhere}th{background:#eaf0f5;color:#163c55}thead{display:table-header-group}tr{break-inside:avoid}hr{border:0;border-top:1px solid #d9e2e8;margin:1.5em 0}img{max-width:100%}.cover{min-height:680px;display:flex;flex-direction:column;justify-content:center;break-after:page}.cover .kicker{font:11pt "Microsoft YaHei";color:#54758c;letter-spacing:.25em}.cover h1{font-size:30pt;line-height:1.5;margin:25px 0;border-left:6px solid #234f6b;padding-left:24px}.sub{color:#657786;font-size:12pt}.meta{margin-top:65px;color:#657786;font-size:10pt}.toc{break-after:page}.toc a{display:flex;gap:10px;align-items:baseline;margin:14px 0;font-size:10.5pt;line-height:1.6}.toc-name{flex:0 1 auto}.toc-dots{flex:1;min-width:20px;border-bottom:1px dotted #9eb0bd}.toc-pg{flex:none;min-width:20px;text-align:right}.chapter{break-before:page;font-size:22pt;border-top:4px solid #234f6b;padding-top:20px;margin-top:0}.chapter+hr{display:none}.note{color:#6b7a86;font-size:9pt}@media print{body{background:white}main{max-width:none;padding:0;margin:0;box-shadow:none}.cover{min-height:235mm}a{color:inherit}blockquote,th{print-color-adjust:exact}}
`;

const worksheetCss = `.exercise-item{break-inside:avoid;page-break-inside:avoid;margin:1.1em 0 1.4em;scroll-margin-top:24px}.exercise-item>ol{margin:0;padding-left:1.8em}.answer-space{margin-top:.7em;border:1px dashed #cbd5dd;border-radius:4px;background:#fcfdfe;padding:8px 10px 10px}.answer-label{font:700 8.5pt "Microsoft YaHei";color:#54758c;margin-bottom:6px;letter-spacing:.08em}.writing-line{height:24px;border-bottom:1px solid #d9e2e8}`;

const extraPrintCss = `mjx-container svg{max-width:100%;height:auto} mjx-container[display="true"]{overflow-wrap:normal;max-width:100%;font-size:90%;break-inside:avoid} h2{margin:1.35em 0 .55em} blockquote{break-inside:auto;orphans:3;widows:3;margin:0.85em 0;padding:10px 16px} hr{margin:1.1em 0} li{margin:.25em 0} .callout-label{break-after:avoid} .exercise-lead{break-inside:avoid;page-break-inside:avoid} .training-plan-list{columns:2;column-gap:8mm;break-inside:avoid} .training-plan-list li{break-inside:avoid} blockquote.practice,blockquote.example{break-inside:avoid} li:has(blockquote){break-inside:avoid} blockquote.theory:has(+.exercise-item),blockquote.theory:has(+.exercise-lead){break-after:avoid;page-break-after:avoid} p:has(+table),h2+p:has(+table,+ul,+ol),h3+p:has(+table,+ul,+ol){break-after:avoid;page-break-after:avoid} table{margin:0.75em 0} th,td{padding:5px 8px;font-size:9pt;line-height:1.52} h2,h3,h4{scroll-margin-top:20px} .toc>a{font-weight:700;margin:12px 0 4px} .chapter-index{padding:0 0 6px 16px;color:#3d5666;font-size:9.5pt} .chapter-index a{display:flex;gap:8px;align-items:baseline;margin:3.5px 0;padding-left:6px;font-size:9.5pt;line-height:1.45;color:#3d5666} .chapter-index summary{cursor:pointer;color:#54758c;font-size:9pt;margin-bottom:4px} .volume-navigation{font-size:10pt} @media screen and (max-width:650px){.training-plan-list{columns:1}} @media print{.chapter-index{display:block !important}.chapter-index summary,.volume-navigation,.toc .note{display:none !important}}`;

async function renderOne(cfg) {
  const { mdPath, outHtml, outPdf, title, kicker, sub, meta, pageMap, withWorksheet } = cfg;
  const src = fs.readFileSync(mdPath, 'utf8');
  const names = [...src.matchAll(/<h1 id="sec-(\d+)">([^<]+)<\/h1>/g)];

  let body = src.slice(src.indexOf('<h1 id="sec-1">')).replace(/<h1 id="sec-(\d+)">/g, '<h1 class="chapter" id="sec-$1">');
  body = body.replace(/(\|[^|\r\n]+(?:\|[^|\r\n]+)*\|)[ \t]*(?:\r?\n[ \t]*)+(?=\|)/g, '$1\n');
  body = body.replace(/\n>[ \t]*\r?\n(?=>[ \t]*\[!)/g, '\n\n<!-- callout-sep -->\n\n');
  body = body.replace(/(\n>[^\n\r]*\r?\n)(?:[ \t]*\r?\n)+(?=>[ \t]*\[!)/g, '$1\n<!-- callout-sep -->\n\n');
  while (/(\n>[^\n\r]*)\r?\n(?:[ \t]*\r?\n)+(?=>)/.test(body)) {
    body = body.replace(/(\n>[^\n\r]*)\r?\n(?:[ \t]*\r?\n)+(?=>)/g, '$1\n');
  }

  const maths = [];
  body = body.replace(/\$\$[\s\S]*?\$\$|(?<!\$)\$[^\n$]+\$(?!\$)/g, m => {
    maths.push(m);
    return 'MATHPLACEHOLDER' + (maths.length - 1) + 'END';
  });

  let rendered = marked.parse(body, { gfm: true });
  rendered = rendered.replace(/MATHPLACEHOLDER(\d+)END/g, (_, i) => maths[i].replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;'));
  rendered = rendered.replace(/<blockquote>\s*<p>\[!([^\]]+)\](?:<br>|\n)?/g, (_, t) => {
    const type = /example/i.test(t) ? 'example' : /practice/i.test(t) ? 'practice' : /warning|danger/i.test(t) ? 'warning' : /answer/i.test(t) ? 'answer' : 'theory';
    const icon = type === 'example' ? '🔍 经典例句与场景' : type === 'practice' ? '📝 专项练习与记录' : type === 'warning' ? '⚠️ 易错陷阱与预警' : type === 'answer' ? '💡 参考答案与解析' : '📌 核心要点与体系提示';
    return `<blockquote class="${type}"><div class="callout-label">${icon}</div><p>`;
  });

  const toc = names.map(m => `<a href="#sec-${m[1]}"><span class="toc-name">${m[2]}</span><span class="toc-dots"></span><span class="toc-pg">${pageMap?.chapters?.[m[1]] || ''}</span></a>`).join('');
  const fullHtml = `<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>${title}</title><style>${css}</style></head><body><main><section class="cover"><div class="kicker">${kicker}</div><h1>${title}</h1><div class="sub">${sub}</div><div class="meta">${meta}</div></section><nav class="toc"><h2>目录</h2>${toc}<p class="note">点击篇名可跳转；页码对应配套 PDF。</p></nav>${rendered}</main></body></html>`;

  fs.mkdirSync(path.dirname(outHtml), { recursive: true });
  fs.writeFileSync(outHtml, fullHtml);

  const browser = await chromium.launch({ executablePath: findBrowserExecutable(), headless: true });
  const page = await browser.newPage();
  const mathjaxPath = path.resolve(root, 'tmp/pdfs/mathjax.js');
  await page.goto('file:///' + outHtml.replace(/\\/g, '/').replace(/^\/+/, ''));
  await page.addStyleTag({ content: extraPrintCss + (withWorksheet ? (' ' + worksheetCss) : '') });
  if (fs.existsSync(mathjaxPath)) {
    await page.addScriptTag({ path: mathjaxPath });
    await page.waitForFunction(() => !!window.MathJax?.startup?.promise);
    await page.evaluate(() => window.MathJax.startup.promise);
  }

  // Assign stable IDs to headings and build chapter-index under .toc
  await page.evaluate((subPages) => {
    const usedIds = new Set([...document.querySelectorAll('[id]')].map(e => e.id));
    for (const h of document.querySelectorAll('main h2, main h3, main h4')) {
      if (h.closest('.toc')) continue;
      if (!h.id) {
        const clean = h.textContent.trim().replace(/[^\u4e00-\u9fa5A-Za-z0-9]+/g, '-').replace(/^-|-$/g, '').slice(0, 48) || 'sec';
        let cid = 'h-' + clean, n = 2;
        while (usedIds.has(cid)) { cid = 'h-' + clean + '-' + (n++); }
        h.id = cid;
        usedIds.add(cid);
      }
    }
    for (const a of document.querySelectorAll('.toc > a')) {
      const id = a.getAttribute('href').slice(1);
      const h1 = document.getElementById(id);
      if (!h1) continue;
      const subs = [];
      let el = h1.nextElementSibling;
      while (el && !el.matches('h1.chapter')) {
        if (el.matches('h2')) subs.push(el);
        el = el.nextElementSibling;
      }
      if (subs.length) {
        const details = document.createElement('details');
        details.className = 'chapter-index';
        const sum = document.createElement('summary');
        sum.textContent = `展开本篇 ${subs.length} 节目录`;
        details.append(sum);
        for (const h2 of subs) {
          const link = document.createElement('a');
          link.href = '#' + h2.id;
          const n = document.createElement('span'); n.className = 'toc-name'; n.textContent = h2.textContent.trim();
          const d = document.createElement('span'); d.className = 'toc-dots';
          const p = document.createElement('span'); p.className = 'toc-pg'; p.textContent = subPages?.[h2.textContent.trim()] || '';
          link.append(n, d, p);
          details.append(link);
        }
        a.after(details);
      }
    }
  }, pageMap?.h2 || {});

  if (withWorksheet) {
    await page.evaluate(() => {
      for (const start of [...document.querySelectorAll('.question-start')]) {
        const item = document.createElement('section');
        item.className = 'exercise-item';
        item.id = start.dataset.question;
        item.dataset.question = start.dataset.question;
        start.before(item);
        let node = start;
        const nodes = [];
        while (node) {
          nodes.push(node);
          if (node.classList?.contains('answer-space')) break;
          node = node.nextElementSibling;
        }
        for (const element of nodes) item.append(element);
      }
    });
  }

  await page.evaluate(() => {
    for (const p of document.querySelectorAll('blockquote p')) {
      if (!p.innerHTML.trim()) p.remove();
    }
    for (const heading of document.querySelectorAll('h2,h3')) {
      if (!/训练安排|建议练习安排|练习自检清单/.test(heading.textContent)) continue;
      let node = heading.nextElementSibling;
      while (node && !node.matches('h1,h2,h3,hr')) {
        if (node.matches('ul')) node.classList.add('training-plan-list');
        node = node.nextElementSibling;
      }
    }
    if (document.querySelector('.exercise-item')) {
      for (const item of [...document.querySelectorAll('.exercise-item')]) {
        const nodes = [];
        let node = item.previousElementSibling;
        while (node && !node.matches('.exercise-item,.exercise-lead,h1,hr')) {
          nodes.unshift(node);
          if (node.matches('h2,h3,h4,h5,h6')) break;
          node = node.previousElementSibling;
        }
        if (!nodes.length || !nodes[0].matches('h2,h3,h4,h5,h6')) continue;
        while (nodes[0].previousElementSibling?.matches('h2,h3,h4,h5,h6')) {
          nodes.unshift(nodes[0].previousElementSibling);
        }
        const height = item.getBoundingClientRect().bottom - nodes[0].getBoundingClientRect().top;
        if (height > 920) continue;
        const group = document.createElement('div');
        group.className = 'exercise-lead';
        nodes[0].before(group);
        for (const element of [...nodes, item]) group.append(element);
      }
    }
  });

  await page.evaluate(() => document.querySelectorAll('script').forEach(e => e.remove()));
  const finalContent = await page.content();
  fs.writeFileSync(outHtml, finalContent);

  await page.emulateMedia({ media: 'print' });
  await page.pdf({
    path: outPdf,
    format: 'A4',
    printBackground: true,
    displayHeaderFooter: true,
    headerTemplate: '<div></div>',
    footerTemplate: `<div style="width:100%;padding:0 17mm;font-size:8px;color:#667788;display:flex;justify-content:space-between"><span>${title}</span><span class="pageNumber"></span></div>`,
    preferCSSPageSize: true,
    timeout: 120000,
    outline: true
  });

  await browser.close();
  console.log(`Rendered: ${path.basename(outPdf)}`);
}

const baseThemeCss = `
  :root{--accent:#205775;--wash:#edf5fa;--line:#b8d5e5}
  body{color:#25313d;background:#edf2f4}
  h1,h2,h3,h4,h5,h6{color:var(--accent)}.step-card{background:var(--wash);border-left-color:var(--accent)}.step-title{color:var(--accent)}.subtopic-lead{color:var(--accent)}.subtopic-lead strong{color:var(--accent)}.subtopic-bar{color:var(--accent)}
  h2{border-bottom-color:var(--line)}
  .chapter{border-top-color:var(--accent)}
  strong{color:var(--accent)}
  a{color:var(--accent)}
  .cover .kicker{color:var(--accent)}.cover h1{color:var(--accent);border-left-color:var(--accent);background:linear-gradient(90deg,var(--wash) 0%,#ffffff 85%)}
  .cover .sub{color:#576d7e}.cover .meta{color:#6e7782}
  .toc h2{color:var(--accent);border-bottom-color:var(--line)}
  .toc a{color:var(--accent)}
  blockquote{border-color:#cbdde9;border-left-color:var(--accent);background:var(--wash)}
  .callout-label{color:var(--accent);border-bottom-color:var(--line)}
  blockquote.theory{border-left-color:var(--accent);background:var(--wash)}
  blockquote.example{border-left-color:#236965;border-color:#c4e2df;background:#f1f8f7}
  blockquote.example .callout-label{color:#1b5450;border-bottom-color:#c4dedb}
  blockquote.practice{break-inside:avoid !important;page-break-inside:avoid !important;background:#faf5eb;border-left-color:#96621f;border-color:#ebdcb8}
  blockquote.practice .callout-label{color:#794e18;border-bottom-color:#e4d3ab}
  blockquote.warning{border-left-color:#b84e20;border-color:#f2d2c2;background:#fff5ef}
  blockquote.warning .callout-label{color:#9c3e16;border-bottom-color:#edd0c0}
  blockquote.answer{break-inside:avoid !important;page-break-inside:avoid !important;background:#f1f8f3;border-left-color:#386f4a;border-color:#c6e4d0}
  blockquote.answer .callout-label{color:#29593a;border-bottom-color:#c3dfcd}
  blockquote strong{color:var(--accent)}
  code{background:#eff2f6;color:#30465a}
  pre{background:var(--wash);border-color:var(--line)}
  pre code{color:#25313d;background:none}
  th,td{border-color:var(--line)}
  th{background:var(--accent);color:white}th strong,th code{color:white;background:none}
  tbody tr:nth-child(even) td{background:var(--wash)}
  .classification-heading{background:var(--accent);color:white}
  .classification-card{border-color:var(--line);background:#fff}
  .classification-title{color:var(--accent)}
  .writing-line{border-bottom-color:#acb8c2}
  @media print{body{background:white}a{color:var(--accent)}*{-webkit-print-color-adjust:exact;print-color-adjust:exact}}
`;

async function applySchemes(jobs) {
  const browser = await chromium.launch({ executablePath: findBrowserExecutable(), headless: true });
  for (const job of jobs) {
    const { srcHtml, outHtml, outPdf, title, footerColor, palette, mixedColors, extraCss } = job;
    fs.mkdirSync(path.dirname(outHtml), { recursive: true });
    fs.mkdirSync(path.dirname(outPdf), { recursive: true });
    fs.copyFileSync(srcHtml, outHtml);

    const page = await browser.newPage();
    await page.goto('file:///' + outHtml.replace(/\\/g, '/').replace(/^\/+/, ''));
    await page.emulateMedia({ media: 'print' });
    await page.evaluate(() => document.fonts.ready);

    const before = await page.evaluate(() => ({
      text: document.querySelector('main').innerText.replace(/\s+/g, ''),
      items: document.querySelectorAll('.exercise-item').length,
      spaces: document.querySelectorAll('.answer-space').length,
      lines: document.querySelectorAll('.writing-line').length,
      overflow: [...document.querySelectorAll('table,pre,blockquote')].filter(e => e.scrollWidth > e.clientWidth + 3).length
    }));

    await page.evaluate(({ palette, mixedColors }) => {
      let chapter = 0;
      for (const el of document.querySelector('main').children) {
        if (el.matches('.chapter')) chapter = Number(el.id.replace('sec-', ''));
        if (chapter) {
          const [, accent, wash, line] = palette[(chapter - 1) % palette.length];
          el.style.setProperty('--accent', accent);
          el.style.setProperty('--wash', wash);
          el.style.setProperty('--line', line);
          el.dataset.colorChapter = chapter;
        }
      }
      for (const a of document.querySelectorAll('.toc > a')) {
        const n = Number(a.hash.replace('#sec-', ''));
        if (n) a.style.setProperty('--accent', palette[(n - 1) % palette.length][1]);
      }
      let h2Idx = 0;
      for (const h2 of document.querySelectorAll('main h2')) {
        if (h2.closest('.toc')) continue;
        const c = mixedColors[h2Idx % mixedColors.length];
        h2.style.setProperty('--accent', c.accent);
        h2.style.setProperty('--line', c.line);
        h2Idx++;
      }
      let h3Idx = 0;
      for (const h3 of document.querySelectorAll('main h3')) {
        const c = mixedColors[(h3Idx + 2) % mixedColors.length];
        h3.style.setProperty('--accent', c.accent);
        h3Idx++;
      }
      let bqIdx = 0;
      for (const bq of document.querySelectorAll('blockquote.theory')) {
        const c = mixedColors[(bqIdx + 1) % mixedColors.length];
        bq.style.setProperty('--accent', c.accent);
        bq.style.setProperty('--wash', c.wash);
        bqIdx++;
      }
      let tblIdx = 0;
      for (const tbl of document.querySelectorAll('table')) {
        const c = mixedColors[(tblIdx + 3) % mixedColors.length];
        tbl.style.setProperty('--accent', c.accent);
        tbl.style.setProperty('--wash', c.wash);
        tbl.style.setProperty('--line', c.line);
        tblIdx++;
      }
      let stepIdx = 0;
      for (const step of document.querySelectorAll('.step-card')) {
        const c = mixedColors[(stepIdx + 2) % mixedColors.length];
        step.style.setProperty('--accent', c.accent);
        step.style.setProperty('--wash', c.wash);
        stepIdx++;
      }
      let subIdx = 0;
      for (const sub of document.querySelectorAll('.subtopic-lead')) {
        const c = mixedColors[(subIdx + 4) % mixedColors.length];
        sub.style.setProperty('--accent', c.accent);
        subIdx++;
      }
    }, { palette, mixedColors });

    await page.addStyleTag({ content: baseThemeCss + '\n' + (extraCss || '') });

    const after = await page.evaluate(() => ({
      text: document.querySelector('main').innerText.replace(/\s+/g, ''),
      items: document.querySelectorAll('.exercise-item').length,
      spaces: document.querySelectorAll('.answer-space').length,
      lines: document.querySelectorAll('.writing-line').length,
      overflow: [...document.querySelectorAll('table,pre,blockquote')].filter(e => e.scrollWidth > e.clientWidth + 3).length
    }));

    if (before.text !== after.text || before.items !== after.items || before.spaces !== after.spaces || before.lines !== after.lines || after.overflow > before.overflow) {
      throw Error(`Theme mismatch in ${path.basename(outPdf)}: ${JSON.stringify({ before, after })}`);
    }

    fs.writeFileSync(outHtml, await page.content());
    await page.pdf({
      path: outPdf,
      format: 'A4',
      printBackground: true,
      displayHeaderFooter: true,
      headerTemplate: '<div></div>',
      footerTemplate: `<div style="width:100%;padding:0 17mm;font-size:8px;color:${footerColor || '#667788'};display:flex;justify-content:space-between"><span>${title}</span><span class="pageNumber"></span></div>`,
      preferCSSPageSize: true,
      timeout: 120000,
      outline: true
    });
    await page.close();
    console.log(`Themed PDF generated: ${outPdf}`);
  }
  await browser.close();
}

(async () => {
  if (process.argv[2] === '--schemes') {
    const jobs = JSON.parse(fs.readFileSync(process.argv[3], 'utf8'));
    await applySchemes(jobs);
    return;
  }
  const cfgPath = process.argv[2];
  const configs = JSON.parse(fs.readFileSync(cfgPath, 'utf8'));
  for (const cfg of configs) {
    await renderOne(cfg);
  }
})().catch(e => {
  console.error(e);
  process.exit(1);
});
