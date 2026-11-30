"""Rebuild the six alternative spreads offline, preserving master page sizes.
Run using the bundled Python. Front-only files are deliberately left untouched.
"""
from pathlib import Path
import json, subprocess, sys, shutil
from pypdf import PdfReader, PdfWriter
from PIL import Image, ImageDraw, ImageFont

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[1]
TMP=ROOT/'tmp/pdfs/cover-sets-v2';TMP.mkdir(parents=True,exist_ok=True)
ASSETS=HERE/'assets';ASSETS.mkdir(exist_ok=True)
node=Path.home()/'.cache/codex-runtimes/codex-primary-runtime/dependencies/node/bin/node'
families=['01_东方文心_纸墨','02_瑞士编辑_网格','03_档案标本_纸本']
jobs=[]
for i,family in enumerate(families,1):
    for book,kind in [('theory','理论'),('practice','练习')]:
        pdf=ROOT/'三套封面套_打印用'/family/kind/'三面展开_打印.pdf'
        asset=ASSETS/f's{i}_{book}.jpg'
        if not asset.exists():
            images=list(PdfReader(pdf).pages[0].images)
            biggest=max(images,key=lambda x:x.image.width*x.image.height)
            asset.write_bytes(biggest.data)
        spine_mm = 21.0 if book == 'practice' else 19.8
        spine_px = 79 if book == 'practice' else 75
        total_mm = 420.0 + spine_mm
        pt_per_mm = 72.0 / 25.4
        jobs.append({
            'html': str(HERE/'html'/f'{family[:2]}_{family.split("_")[1]}_{kind}_三面展开.html'),
            'temp': str(TMP/f's{i}_{book}.pdf'),
            'pdf': str(pdf),
            'width': 1588 + spine_px,
            'spine_px': spine_px,
            'total_mm': total_mm,
            'target': [total_mm * pt_per_mm, 297.0 * pt_per_mm],
        })
subprocess.run([sys.executable,str(HERE/'gen_html.py')],check=True,stdout=subprocess.DEVNULL)
manifest=TMP/'jobs.json';manifest.write_text(json.dumps(jobs,ensure_ascii=False),encoding='utf-8')
if '--reuse-rendered' not in sys.argv:
    subprocess.run([str(node),str(HERE/'render_print.cjs'),str(manifest)],check=True)
audit=[]
for job in jobs:
    reader=PdfReader(job['temp']);assert len(reader.pages)==1
    page=reader.pages[0];page.scale_to(*job['target'])
    writer=PdfWriter();writer.add_page(page)
    writer.add_metadata({'/Title':Path(job['html']).stem,'/Subject':'Rebuilt with centered spine and 80g calibrated width'})
    normalized=Path(job['temp']).with_name(Path(job['temp']).stem+'_normalized.pdf')
    with open(normalized,'wb') as f:writer.write(f)
    pdf=Path(job['pdf']);prefix=normalized.with_suffix('')
    import pypdfium2 as pdfium
    doc=pdfium.PdfDocument(str(normalized))
    png_im=doc[0].render(scale=300/72).to_pil()
    target_w = round(job['total_mm'] * 300 / 25.4)
    target_h = round(297.0 * 300 / 25.4)
    if png_im.size != (target_w, target_h):
        png_im = png_im.resize((target_w, target_h), Image.Resampling.LANCZOS)
    png_out = prefix.with_suffix('.png')
    png_im.save(png_out, dpi=(300, 300))
    shutil.copy2(normalized,pdf)
    shutil.copy2(png_out,pdf.parent/'三面展开_300dpi.png')
    actual=PdfReader(pdf).pages[0]
    assert abs(float(actual.mediabox.width)-job['target'][0])<.001
    assert abs(float(actual.mediabox.height)-job['target'][1])<.001
    text=actual.extract_text().replace('\n','')
    assert '英语认知句法' in text
    audit.append({'file':str(pdf.relative_to(ROOT)),'points':job['target'],'mm':[round(v*25.4/72,4) for v in job['target']]})
# Enlarged spine strips and Swiss back labels, extracted from final PNGs.
sheet=Image.new('RGB',(1440,900),'#EEECE6');draw=ImageDraw.Draw(sheet)
font=ImageFont.truetype('/System/Library/Fonts/STHeiti Light.ttc',20,index=1)
for j,job in enumerate(jobs):
    im=Image.open(Path(job['pdf']).parent/'三面展开_300dpi.png')
    # The source HTML defines a 794px back, then spine_px spine.
    scale=im.width/job['width'];left=int(794*scale);right=int((794+job['spine_px'])*scale)
    strip=im.crop((left,0,right,im.height));strip.thumbnail((150,790))
    x=20+j*195;sheet.paste(strip,(x,66));draw.text((x,20),f'{j//2+1:02} '+('练习' if j%2 else '理论'),font=font,fill='#333333')
    if j//2==1:
        label=im.crop((int(110*scale),int(110*scale),int(510*scale),int(185*scale)))
        label.thumbnail((235,110));sheet.paste(label,(1180,100+(j%2)*170))
sheet.save(TMP/'书脊与标签核对.jpg',quality=95)
(TMP/'导出核验.json').write_text(json.dumps(audit,ensure_ascii=False,indent=2),encoding='utf-8')
print('Rebuilt all 6 spreads; exact master page boxes verified.',flush=True)
