// Internal Chromium worker used by rebuild_print.py. Exact page boxes are
// normalized by pypdf afterward because Chromium rounds custom paper sizes.
const fs = require('fs');
const path = require('path');
const os = require('os');
const {pathToFileURL} = require('url');
const {createRequire} = require('module');
const runtimeRequire = createRequire(path.join(os.homedir(), '.cache/codex-runtimes/codex-primary-runtime/dependencies/node/package.json'));
const {chromium} = runtimeRequire('playwright');
(async () => {
  const jobs = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
  const executablePath = process.env.COVER_BROWSER_PATH || '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
  const browser = await chromium.launch({executablePath, headless:true});
  try {
    for (const job of jobs) {
      const page = await browser.newPage({viewport:{width:job.width,height:1123}});
      await page.goto(pathToFileURL(job.html).href, {waitUntil:'networkidle'});
      await page.evaluate(() => document.fonts.ready);
      // All spine titles must explicitly center on both axes, and labels
      // must remain on one line with visible clearance from their rule.
      const check = await page.evaluate(() => {
        const vertical=[...document.querySelectorAll('div')].filter(e=>e.style.writingMode==='vertical-rl');
        const spines=vertical.map(e=>{
          const range=document.createRange();range.selectNodeContents(e);
          const ink=range.getBoundingClientRect(), box=e.getBoundingClientRect();
          return {text:e.textContent, display:getComputedStyle(e).display, align:getComputedStyle(e).alignItems,
            centerDelta:Math.abs((ink.left+ink.right-box.left-box.right)/2)};
        });
        const labels=[...document.querySelectorAll('div')].filter(e=>e.style.left==='120px'&&e.style.top==='130px');
        return {spines,labels:labels.map(e=>{
          const range=document.createRange();range.selectNodeContents(e);
          return {lines:range.getClientRects().length,bottom:range.getBoundingClientRect().bottom};
        })};
      });
      if(check.spines.some(x=>x.display!=='flex'||x.align!=='center'||x.centerDelta>3)) throw new Error('Spine centering failed: '+job.html);
      if(check.labels.some(x=>x.lines!==1||x.bottom>=156)) throw new Error('Back label wraps or touches rule: '+job.html);
      fs.writeFileSync(job.temp+'.layout.json',JSON.stringify(check,null,2));
      await page.addStyleTag({content:'@page { margin: 0; } * { -webkit-print-color-adjust: exact; print-color-adjust: exact; }'});
      if(!process.argv.includes('--check-only')) await page.pdf({path:job.temp,width:job.width+'px',height:'1123px',margin:{top:0,right:0,bottom:0,left:0},printBackground:true});
      console.log(path.basename(job.html));
      await page.close();
    }
  } finally { await browser.close(); }
})().catch(e=>{ console.error(e); process.exitCode=1; });
