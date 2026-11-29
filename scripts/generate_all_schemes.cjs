const fs = require('fs');
const path = require('path');
const os = require('os');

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

const root = path.resolve(__dirname, '..');

const schemes = [
  {
    folder: '配色方案1_莫兰迪学术多色',
    palette: [
      ['青灰蓝', '#2b6cb0', '#edf4fb', '#b6d1ed'],
      ['鼠尾绿', '#2c7a7b', '#eef7f7', '#b2dcdb'],
      ['灰绿', '#2f855a', '#eff7f2', '#b3dec5'],
      ['淡靛', '#4c51bf', '#f1f2fb', '#c6c9f2'],
      ['松石暗', '#234e52', '#edf5f6', '#add1d4'],
      ['陶赭', '#975a16', '#faf4eb', '#ebd1af'],
      ['灰紫', '#553c9a', '#f5f1fa', '#d0c3eb'],
      ['暖驼', '#744210', '#faf3eb', '#e6caa6'],
      ['绛梅', '#7b345a', '#faf0f5', '#e2bfd1'],
      ['苍青', '#2e5773', '#eef5f9', '#b8cfe0'],
    ],
    mixedColors: [
      { accent: '#2b6cb0', wash: '#edf4fb', line: '#b6d1ed' },
      { accent: '#2c7a7b', wash: '#eef7f7', line: '#b2dcdb' },
      { accent: '#975a16', wash: '#faf4eb', line: '#ebd1af' },
      { accent: '#553c9a', wash: '#f5f1fa', line: '#d0c3eb' },
      { accent: '#2f855a', wash: '#eff7f2', line: '#b3dec5' },
      { accent: '#4c51bf', wash: '#f1f2fb', line: '#c6c9f2' },
      { accent: '#744210', wash: '#faf3eb', line: '#e6caa6' },
      { accent: '#234e52', wash: '#edf5f6', line: '#add1d4' },
      { accent: '#7b345a', wash: '#faf0f5', line: '#e2bfd1' }
    ],
    extraCss: `
      .cover h1 { background: linear-gradient(100deg, #f0f4f8 0%, #fbf8f2 60%, #fff 100%); border-left-color: #2b6cb0; }
      blockquote.theory { border-left-color: var(--accent); background: var(--wash); }
      blockquote.practice { background: #faf6ee; border-left-color: #975a16; }
      blockquote.answer { background: #eff7f2; border-left-color: #2f855a; }
    `
  },
  {
    folder: '配色方案2_东方四时矿物多色',
    palette: [
      ['霁蓝', '#225a70', '#eef5f8', '#bcd5e0'],
      ['竹青', '#2a6a58', '#eff6f3', '#bfdad0'],
      ['黛碧', '#1e6775', '#eff7f8', '#b9dbe2'],
      ['暮靛', '#355c7d', '#f0f4f8', '#c2d2e4'],
      ['紫蒲', '#5c527f', '#f4f2f8', '#d1cbe2'],
      ['秋葵褐', '#855828', '#faf5ed', '#dfcfa9'],
      ['苍翠', '#256660', '#eff7f6', '#bbd9d5'],
      ['烟墨蓝', '#3a506b', '#f1f4f7', '#c5d0dc'],
      ['胭脂褐', '#7a3e48', '#faf1f2', '#dfc0c5'],
      ['青黛', '#2c4f6b', '#eff4f8', '#baccd9'],
    ],
    mixedColors: [
      { accent: '#225a70', wash: '#eef5f8', line: '#bcd5e0' },
      { accent: '#2a6a58', wash: '#eff6f3', line: '#bfdad0' },
      { accent: '#855828', wash: '#faf5ed', line: '#dfcfa9' },
      { accent: '#5c527f', wash: '#f4f2f8', line: '#d1cbe2' },
      { accent: '#1e6775', wash: '#eff7f8', line: '#b9dbe2' },
      { accent: '#355c7d', wash: '#f0f4f8', line: '#c2d2e4' },
      { accent: '#256660', wash: '#eff7f6', line: '#bbd9d5' },
      { accent: '#3a506b', wash: '#f1f4f7', line: '#c5d0dc' },
      { accent: '#7a3e48', wash: '#faf1f2', line: '#dfc0c5' }
    ],
    extraCss: `
      .cover h1 { background: linear-gradient(100deg, #edf6f7 0%, #faf6ee 60%, #fff 100%); border-left-color: #225a70; }
      blockquote.theory { border-left-color: var(--accent); background: var(--wash); }
      blockquote.practice { background: #faf5ed; border-left-color: #855828; }
      blockquote.answer { background: #eff6f3; border-left-color: #2a6a58; }
    `
  },
  {
    folder: '配色方案3_科技极简双色对位',
    palette: [
      ['深海墨蓝', '#1d3557', '#f1f5f9', '#cbd5e1'],
      ['深海墨蓝', '#1d3557', '#f1f5f9', '#cbd5e1'],
      ['深海墨蓝', '#1d3557', '#f1f5f9', '#cbd5e1'],
      ['深海墨蓝', '#1d3557', '#f1f5f9', '#cbd5e1'],
      ['深海墨蓝', '#1d3557', '#f1f5f9', '#cbd5e1'],
      ['深海墨蓝', '#1d3557', '#f1f5f9', '#cbd5e1'],
      ['深海墨蓝', '#1d3557', '#f1f5f9', '#cbd5e1'],
      ['深海墨蓝', '#1d3557', '#f1f5f9', '#cbd5e1'],
      ['深海墨蓝', '#1d3557', '#f1f5f9', '#cbd5e1'],
    ],
    mixedColors: [
      { accent: '#1d3557', wash: '#f1f5f9', line: '#cbd5e1' },
      { accent: '#9c5b28', wash: '#fdf8f0', line: '#e7d3c0' },
      { accent: '#265a6e', wash: '#f0f6f9', line: '#b9d5e3' },
      { accent: '#3e6b48', wash: '#f0f7f3', line: '#bad5c3' }
    ],
    extraCss: `
      .cover h1 { background: linear-gradient(100deg, #edf2f7 0%, #fff 100%); border-left-color: #1d3557; }
      blockquote.theory { border-left-color: #1d3557; background: #f1f5f9; }
      blockquote.practice { background: #fdf8f0; border-left-color: #9c5b28; }
      blockquote.answer { background: #f0f7f3; border-left-color: #3e6b48; }
    `
  },
  {
    folder: '配色方案4_牛津典藏双色',
    palette: [
      ['勃艮第酒红', '#6b242b', '#faf6f0', '#dcc2c5'],
      ['勃艮第酒红', '#6b242b', '#faf6f0', '#dcc2c5'],
      ['勃艮第酒红', '#6b242b', '#faf6f0', '#dcc2c5'],
      ['勃艮第酒红', '#6b242b', '#faf6f0', '#dcc2c5'],
      ['勃艮第酒红', '#6b242b', '#faf6f0', '#dcc2c5'],
      ['勃艮第酒红', '#6b242b', '#faf6f0', '#dcc2c5'],
      ['勃艮第酒红', '#6b242b', '#faf6f0', '#dcc2c5'],
      ['勃艮第酒红', '#6b242b', '#faf6f0', '#dcc2c5'],
      ['勃艮第酒红', '#6b242b', '#faf6f0', '#dcc2c5'],
    ],
    mixedColors: [
      { accent: '#6b242b', wash: '#faf6f0', line: '#dcc2c5' },
      { accent: '#233d58', wash: '#f1f4f8', line: '#c2cedb' },
      { accent: '#8c5327', wash: '#faf4ed', line: '#e3cbb5' },
      { accent: '#285948', wash: '#eff6f3', line: '#bdd6cd' }
    ],
    extraCss: `
      .cover h1 { background: linear-gradient(100deg, #faf6f0 0%, #fff 100%); border-left-color: #6b242b; }
      blockquote.theory { border-left-color: #233d58; background: #f1f4f8; }
      blockquote.practice { background: #faf4ed; border-left-color: #8c5327; }
      blockquote.answer { background: #eff6f3; border-left-color: #285948; }
    `
  },
  {
    folder: '配色方案5_句法构成三原色',
    palette: [
      ['群青建筑蓝', '#224596', '#eff3fb', '#becbe8'],
      ['陶土朱', '#b8432b', '#fbf2ef', '#e7c4bc'],
      ['芥末赭', '#9c6b19', '#faf5ea', '#e4d2ad'],
      ['群青建筑蓝', '#224596', '#eff3fb', '#becbe8'],
      ['陶土朱', '#b8432b', '#fbf2ef', '#e7c4bc'],
      ['芥末赭', '#9c6b19', '#faf5ea', '#e4d2ad'],
      ['群青建筑蓝', '#224596', '#eff3fb', '#becbe8'],
      ['陶土朱', '#b8432b', '#fbf2ef', '#e7c4bc'],
      ['芥末赭', '#9c6b19', '#faf5ea', '#e4d2ad'],
    ],
    mixedColors: [
      { accent: '#224596', wash: '#eff3fb', line: '#becbe8' },
      { accent: '#b8432b', wash: '#fbf2ef', line: '#e7c4bc' },
      { accent: '#9c6b19', wash: '#faf5ea', line: '#e4d2ad' },
      { accent: '#2a5c4a', wash: '#eff6f3', line: '#bad4ca' }
    ],
    extraCss: `
      .cover h1 { background: linear-gradient(100deg, #eff3fb 0%, #fbf2ef 60%, #fff 100%); border-left-color: #224596; }
      blockquote.theory { border-left-color: #224596; background: #eff3fb; }
      blockquote.practice { background: #fbf2ef; border-left-color: #b8432b; }
      blockquote.answer { background: #eff6f3; border-left-color: #2a5c4a; }
    `
  },
  {
    folder: '配色方案6_博物志自然色谱',
    palette: [
      ['松针绿', '#2d5a43', '#eff6f2', '#bcd4c7'],
      ['苔藓绿', '#446a46', '#f1f7f1', '#c4d8c5'],
      ['鼠尾青', '#3b6e6c', '#eff6f6', '#bed6d5'],
      ['海松蓝', '#265466', '#eef4f7', '#bad0da'],
      ['银杏褐', '#8c6323', '#faf5ec', '#e1d0b3'],
      ['肉桂棕', '#7d4a31', '#f9f2ee', '#dcc4b8'],
      ['山楂红', '#843b3e', '#faf1f1', '#dfc0c1'],
      ['薰衣草灰', '#5c5373', '#f4f2f7', '#ccc7da'],
      ['橡木炭', '#3e454c', '#f2f4f5', '#c7cdd2'],
      ['靛青岩', '#2b4d63', '#eff4f7', '#b9cbd6'],
    ],
    mixedColors: [
      { accent: '#2d5a43', wash: '#eff6f2', line: '#bcd4c7' },
      { accent: '#446a46', wash: '#f1f7f1', line: '#c4d8c5' },
      { accent: '#3b6e6c', wash: '#eff6f6', line: '#bed6d5' },
      { accent: '#265466', wash: '#eef4f7', line: '#bad0da' },
      { accent: '#8c6323', wash: '#faf5ec', line: '#e1d0b3' },
      { accent: '#7d4a31', wash: '#f9f2ee', line: '#dcc4b8' },
      { accent: '#843b3e', wash: '#faf1f1', line: '#dfc0c1' },
      { accent: '#5c5373', wash: '#f4f2f7', line: '#ccc7da' },
      { accent: '#3e454c', wash: '#f2f4f5', line: '#c7cdd2' }
    ],
    extraCss: `
      .cover h1 { background: linear-gradient(100deg, #eff6f2 0%, #faf5ec 60%, #fff 100%); border-left-color: #2d5a43; }
      blockquote.theory { border-left-color: var(--accent); background: var(--wash); }
      blockquote.practice { background: #faf5ec; border-left-color: #8c6323; }
      blockquote.answer { background: #eff6f2; border-left-color: #2d5a43; }
    `
  },
  {
    folder: '配色方案7_黑白灰单点朱砂',
    palette: [
      ['炭黑', '#1f2428', '#f3f4f6', '#cbd5e1'],
      ['炭黑', '#1f2428', '#f3f4f6', '#cbd5e1'],
      ['炭黑', '#1f2428', '#f3f4f6', '#cbd5e1'],
      ['炭黑', '#1f2428', '#f3f4f6', '#cbd5e1'],
      ['炭黑', '#1f2428', '#f3f4f6', '#cbd5e1'],
      ['炭黑', '#1f2428', '#f3f4f6', '#cbd5e1'],
      ['炭黑', '#1f2428', '#f3f4f6', '#cbd5e1'],
      ['炭黑', '#1f2428', '#f3f4f6', '#cbd5e1'],
      ['炭黑', '#1f2428', '#f3f4f6', '#cbd5e1'],
    ],
    mixedColors: [
      { accent: '#1f2428', wash: '#f3f4f6', line: '#cbd5e1' },
      { accent: '#374151', wash: '#f5f6f8', line: '#d1d5db' },
      { accent: '#4b5563', wash: '#f8fafc', line: '#d8dee6' }
    ],
    extraCss: `
      .cover h1 { background: linear-gradient(100deg, #f3f4f6 0%, #fff 100%); border-left-color: #1f2428; }
      blockquote.theory { border-left-color: #374151; background: #f3f4f6; }
      blockquote.practice { background: #f8fafc; border-left-color: #1f2428; }
      blockquote.answer { background: #f3f4f6; border-left-color: #4b5563; }
      blockquote.warning { border-left-color: #9e2b25; border-color: #e9c6c4; background: #fdf5f5; }
      blockquote.warning .callout-label { color: #9e2b25; border-bottom-color: #e9c6c4; }
    `
  }
];

const baseCss = `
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

(async () => {
  const browser = await chromium.launch({ executablePath: findBrowserExecutable(), headless: true });

  for (const s of schemes) {
    const destDir = path.join(root, '定稿打印版', s.folder);
    fs.mkdirSync(destDir, { recursive: true });

    for (const kind of ['理论', '练习']) {
      const name = `英语认知句法${kind}全书（排版版）`;
      const srcHtml = path.join(root, '排版成品', name + '.html');
      const destHtml = path.join(destDir, name + '.html');
      const destPdf = path.join(destDir, name + '.pdf');

      fs.copyFileSync(srcHtml, destHtml);

      const page = await browser.newPage();
      await page.goto('file:///' + destHtml.replace(/\\/g, '/').replace(/^\/+/, ''));
      await page.emulateMedia({ media: 'print' });
      await page.evaluate(() => document.fonts.ready);

      const before = await page.evaluate(() => ({
        text: document.querySelector('main').innerText.replace(/\s+/g, ''),
        items: document.querySelectorAll('.exercise-item').length,
        spaces: document.querySelectorAll('.answer-space').length,
        lines: document.querySelectorAll('.writing-line').length
      }));

      await page.evaluate(({ palette, mixedColors }) => {
        let chapter = 0;
        for (const el of document.querySelector('main').children) {
          if (el.matches('.chapter')) chapter = Number(el.id.replace('sec-', ''));
          if (chapter) {
            const [label, accent, wash, line] = palette[(chapter - 1) % palette.length];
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

        // Apply diversified multi-color hierarchy within sections:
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
      }, { palette: s.palette, mixedColors: s.mixedColors });

      await page.addStyleTag({ content: baseCss + '\n' + s.extraCss });

      const after = await page.evaluate(() => ({
        text: document.querySelector('main').innerText.replace(/\s+/g, ''),
        items: document.querySelectorAll('.exercise-item').length,
        spaces: document.querySelectorAll('.answer-space').length,
        lines: document.querySelectorAll('.writing-line').length,
        overflow: [...document.querySelectorAll('table,pre,blockquote')].filter(e => e.scrollWidth > e.clientWidth + 3).length
      }));

      if (before.text !== after.text || before.items !== after.items || before.spaces !== after.spaces || before.lines !== after.lines || after.overflow) {
        throw Error(`Mismatch in ${s.folder} ${kind}`);
      }

      fs.writeFileSync(destHtml, await page.content());
      await page.pdf({
        path: destPdf,
        format: 'A4',
        printBackground: true,
        displayHeaderFooter: true,
        headerTemplate: '<div></div>',
        footerTemplate: `<div style="width:100%;padding:0 17mm;font-size:8px;color:#667788;display:flex;justify-content:space-between"><span>英语认知句法${kind}全书</span><span class="pageNumber"></span></div>`,
        preferCSSPageSize: true,
        timeout: 120000,
        outline: true
      });

      await page.close();
      console.log(`Generated: ${s.folder} - ${kind}`);
    }
  }

  await browser.close();
  console.log(`All ${schemes.length} schemes generated successfully.`);
})().catch(e => {
  console.error(e);
  process.exit(1);
});
