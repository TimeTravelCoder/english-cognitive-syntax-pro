"""Four vector cover families, editable ReportLab source. All geometry in mm.
Run with bundled Python; Poppler exports actual 300dpi PNGs from each PDF.
"""
from pathlib import Path
import math, json, subprocess
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor, Color
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from pypdf import PdfReader
import pypdfium2 as pdfium
from PIL import Image, ImageOps, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / 'output/pdf/四套新封面_2026-11-16'
OUT.mkdir(parents=True, exist_ok=True)
for name, path, ix in [
    ('Song', '/System/Library/Fonts/Supplemental/Songti.ttc', 4),
    ('SongBold', '/System/Library/Fonts/Supplemental/Songti.ttc', 1),
    ('Hei', '/System/Library/Fonts/STHeiti Medium.ttc', 1),
    ('Light', '/System/Library/Fonts/STHeiti Light.ttc', 1),
    ('Roman', '/System/Library/Fonts/Supplemental/Times New Roman.ttf', 0),
    ('Italic', '/System/Library/Fonts/Supplemental/Times New Roman Italic.ttf', 0),
]:
    pdfmetrics.registerFont(TTFont(name, path, subfontIndex=ix))

H = 297
PAPER = '#F5F1E7'
FAMILIES = [
    ('04_深色典藏', ['#142E3C', '#243E36'], ['#D2B57D', '#D6BB87']),
    ('05_句法构成', ['#2448AD', '#BE482F'], ['#D26043', '#234DAD']),
    ('06_朱砂书签', ['#94382F', '#284E64'], ['#94382F', '#284E64']),
    ('07_认知地形', ['#DCE8DF', '#E8DFC9'], ['#2B5C50', '#795137']),
]

class Page:
    def __init__(self, c): self.c = c
    def rect(self, x,y,w,h,col,stroke=None,lw=.25):
        c=self.c; c.setFillColor(HexColor(col)); c.setStrokeColor(HexColor(stroke or col)); c.setLineWidth(lw*mm)
        c.rect(x*mm,(H-y-h)*mm,w*mm,h*mm,fill=1,stroke=bool(stroke))
    def line(self,x1,y1,x2,y2,col,lw=.25):
        c=self.c; c.setStrokeColor(HexColor(col)); c.setLineWidth(lw*mm); c.line(x1*mm,(H-y1)*mm,x2*mm,(H-y2)*mm)
    def text(self,s,x,y,size,col,font='Hei',align='left',spacing=0):
        c=self.c; c.setFillColor(HexColor(col)); c.setFont(font,size*mm)
        if spacing:
            width=pdfmetrics.stringWidth(s,font,size*mm)/mm+spacing*(len(s)-1)
            if align=='center': x-=width/2
            for ch in s:
                c.drawString(x*mm,(H-y)*mm,ch); x+=pdfmetrics.stringWidth(ch,font,size*mm)/mm+spacing
        elif align=='center': c.drawCentredString(x*mm,(H-y)*mm,s)
        elif align=='right': c.drawRightString(x*mm,(H-y)*mm,s)
        else: c.drawString(x*mm,(H-y)*mm,s)
    def circle(self,x,y,r,col,lw=.25,fill=None):
        c=self.c; c.setStrokeColor(HexColor(col)); c.setLineWidth(lw*mm)
        if fill: c.setFillColor(HexColor(fill))
        c.circle(x*mm,(H-y)*mm,r*mm,stroke=1,fill=bool(fill))
    def polygon(self,pts,col):
        c=self.c; p=c.beginPath(); p.moveTo(pts[0][0]*mm,(H-pts[0][1])*mm)
        for x,y in pts[1:]: p.lineTo(x*mm,(H-y)*mm)
        p.close(); c.setFillColor(HexColor(col)); c.drawPath(p,fill=1,stroke=0)
    def lines(self,s,x,y,width,size,col,font='Light',leading=8):
        line=''
        for ch in s:
            if ch=='\n':
                self.text(line,x,y,size,col,font); line=''; y+=leading
            elif pdfmetrics.stringWidth(line+ch,font,size*mm)>width*mm:
                self.text(line,x,y,size,col,font); line=ch; y+=leading
            else: line+=ch
        if line:self.text(line,x,y,size,col,font)
        return y

def ring_art(p,accent,bg):
    for r in (19,32,46,61,77): p.circle(153,211,r,accent,.18)
    p.line(91,231,190,172,accent,.35)
    for j in range(9):
        x=104+j*10; y=224-j*5.9
        p.circle(x,y,1.5,accent,.2,accent if j in (0,4,8) else bg)

def contour_art(p,col,practice):
    c=p.c
    for k in range(22):
        pts=[]
        for j in range(241):
            a=j*2*math.pi/240; r=14+k*3.8
            wobble=1+.10*math.sin(a*3+.4)+.045*math.sin(a*5+k*.13)
            pts.append((148+math.cos(a)*r*wobble,218+math.sin(a)*r*.82*wobble))
        path=c.beginPath(); path.moveTo(pts[0][0]*mm,(H-pts[0][1])*mm)
        for x,y in pts[1:]: path.lineTo(x*mm,(H-y)*mm)
        path.close(); c.setStrokeColor(HexColor(col)); c.setLineWidth((.16 if k%4 else .35)*mm); c.drawPath(path)
    p.circle(148,218,1.7,col,.3,col)

def front(p,style,book):
    practice=book==1; vol='练习全书' if practice else '理论全书'; en='PRACTICE VOLUME' if practice else 'THEORY VOLUME'
    fam,colors,accents=FAMILIES[style]; base=colors[book]; a=accents[book]
    p.c.saveState()
    clip=p.c.beginPath();clip.rect(0,0,210*mm,H*mm);p.c.clipPath(clip,stroke=0,fill=0)
    if style==0:
        p.rect(0,0,210,H,base)
        p.rect(12,12,186,273,base,a,.28)
        p.text('ENGLISH COGNITIVE SYNTAX',24,29,2.65,a,'Roman',spacing=.38)
        p.text('英语认知',24,80,16,PAPER,'SongBold',spacing=1.1)
        p.text('句法',24,110,23,PAPER,'SongBold',spacing=3)
        p.line(24,126,48,126,a,.6)
        p.text(vol,24,145,6,a,'Song',spacing=1.4)
        p.text(en,24,157,2.7,a,'Roman',spacing=.3)
        ring_art(p,a,base)
        p.text('结构 · 意义 · 运用',24,268,3.3,a,'Song',spacing=.5)
        p.text('II' if practice else 'I',186,268,5,a,'Roman',align='right')
    elif style==1:
        p.rect(0,0,210,H,'#F4F0E7')
        p.text('ENGLISH COGNITIVE SYNTAX',19,22,2.7,'#292D30','Helvetica',spacing=.25)
        p.text('02' if practice else '01',191,23,4.2,base,'Helvetica',align='right')
        p.line(19,30,191,30,'#292D30',.25)
        p.text('英语认知',18,67,16,'#242A2D','Hei',spacing=.5)
        p.text('句法',18,98,23,'#242A2D','Hei',spacing=1)
        p.text(vol,20,122,7,base,'Hei',spacing=1.1)
        p.text(en,20,134,2.8,base,'Helvetica',spacing=.3)
        # Three nested phrase blocks, held together by an open bracket.
        p.rect(20,167,71,67,base)
        p.rect(98,167,92,30,a)
        p.rect(98,204,57,30,base)
        p.circle(175,219,15,a,.4,a)
        p.line(20,246,190,246,base,.7)
        p.line(20,240,20,246,base,.7);p.line(190,240,190,246,base,.7)
        p.text('从组块到句子，从句子到语篇',20,266,3.4,'#34383B','Light')
        p.text('FORM / MEANING / USE',20,279,2.4,base,'Helvetica',spacing=.25)
    elif style==2:
        p.rect(0,0,210,H,'#F6F2E9')
        p.polygon([(22,0),(53,0),(53,97),(37.5,86),(22,97)],base)
        p.text('II' if practice else 'I',37.5,48,9,'#F6F2E9','Roman',align='center')
        p.text(en,68,23,2.6,base,'Roman',spacing=.3)
        for i,ch in enumerate('英语认知句法'):
            p.text(ch,128,65+i*19,15,'#252B2D','SongBold',align='center')
        for i,ch in enumerate(vol):
            p.text(ch,165,66+i*10,6,base,'Song',align='center')
        p.line(148,52,148,173,base,.22)
        p.text('English',22,195,10.5,'#292E30','Italic')
        p.text('Cognitive',22,211,10.5,'#292E30','Roman')
        p.text('Syntax',22,227,10.5,'#292E30','Roman')
        p.line(22,248,188,248,base,.3)
        p.text('在结构中理解，在运用中掌握。',22,265,3.8,base,'Song')
        p.text('理论与练习 · 九篇对照',22,280,2.8,'#77736B','Song')
    else:
        p.rect(0,0,210,H,base)
        # Contours stay in the lower field, leaving the title quiet.
        c=p.c; c.saveState()
        clip=c.beginPath();clip.rect(0,0,210*mm,174*mm);c.clipPath(clip,stroke=0,fill=0)
        contour_art(p,a,practice); c.restoreState()
        p.rect(0,0,210,125,base)
        p.text('ENGLISH COGNITIVE SYNTAX',20,23,2.6,a,'Helvetica',spacing=.3)
        p.text('英语认知',19,62,16,a,'SongBold',spacing=.5)
        p.text('句法',19,91,23,a,'SongBold',spacing=1.5)
        p.text(vol,21,112,6,a,'Song',spacing=1.2)
        p.rect(0,257,210,40,base)
        p.text('语言的结构，也是理解的路径。',21,267,3.5,a,'Song')
        p.text(en,21,279,2.5,a,'Helvetica',spacing=.3)
        p.text('02' if practice else '01',188,279,3.2,a,'Helvetica',align='right')
    p.c.restoreState()

def back(p,style,book):
    _,colors,accents=FAMILIES[style]; base=colors[book]; a=accents[book]
    bg=base if style in (0,3) else ('#F4F0E7' if style==1 else '#F6F2E9')
    ink=PAPER if style==0 else (a if style==3 else '#292E30')
    p.rect(0,0,210,H,bg)
    p.text('从理解结构，到自主运用。',23,56,7,ink,'SongBold')
    p.line(23,69,187,69,a,.35)
    para=(
        '与理论全书九篇对照，从句法基础、介词修饰链到写作编码、阅读解码，再延伸至高考应用、听说训练与中英互译。通过分层训练、作答记录与参考解析，将结构理解转化为实际表达。'
        if book else
        '以认知语言学与构式语法为线索，连接英语结构、意义与运用。从短语组块和介词修饰链出发，逐步进入写作编码、阅读解码、听说应用与中英互译，建立可以迁移的句法理解框架。'
    )
    p.lines(para,23,91,159,4.2,ink,'Song',9)
    topics=['句法基础 / 介词修饰链','写作编码 / 阅读解码','高考应用 / 听说应用','资源与进阶 / 中英互译']
    for j,s in enumerate(topics):
        p.text(f'{j+1:02}',23,177+j*13,3,a,'Helvetica')
        p.text(s,38,177+j*13,3.8,ink,'Light')
    p.line(23,243,187,243,a,.25)
    p.text('10 篇 · 762 个独立作答区' if book else '11 篇 · 结构、意义、综合与工具总录',23,258,3.7,ink,'Song')
    p.text('ENGLISH COGNITIVE SYNTAX',23,279,2.5,a,'Roman',spacing=.25)

def spine(p,style,book,width):
    _,colors,accents=FAMILIES[style]; base=colors[book]; a=accents[book]
    bg=base if style!=3 else a; ink=PAPER if style in (0,2,3) else PAPER
    p.rect(0,0,width,H,bg)
    p.text('II' if book else 'I',width/2,31,4,ink,'Roman',align='center')
    for j,ch in enumerate('英语认知句法'):
        p.text(ch,width/2,78+j*11,5.7,ink,'SongBold',align='center')
    for j,ch in enumerate('练习全书' if book else '理论全书'):
        p.text(ch,width/2,178+j*7,3.4,ink,'Song',align='center')
    p.line(width*.25,254,width*.75,254,ink,.3)

def make_cover(file,style,book,spread):
    sw=21.0 if book else 19.8
    width=420+sw if spread else 210
    c=canvas.Canvas(str(file),pagesize=(width*mm,H*mm),pageCompression=1)
    c.setTitle('英语认知句法 · '+('练习全书' if book else '理论全书')+' · '+FAMILIES[style][0])
    if spread:
        back(Page(c),style,book)
        c.saveState();c.translate(210*mm,0);spine(Page(c),style,book,sw);c.restoreState()
        c.saveState();c.translate((210+sw)*mm,0);front(Page(c),style,book);c.restoreState()
    else:front(Page(c),style,book)
    c.showPage();c.save()

def main():
    files=[]; thumbs=[]
    for style,(family,_,__) in enumerate(FAMILIES):
        for book in (0,1):
            d=OUT/family/('练习' if book else '理论');d.mkdir(parents=True,exist_ok=True)
            for spread in (False,True):
                stem='三面展开' if spread else '前封A4'
                pdf=d/f'{stem}_打印.pdf';make_cover(pdf,style,book,spread)
                prefix=d/f'{stem}_300dpi'
                doc=pdfium.PdfDocument(str(pdf))
                doc[0].render(scale=300/72).to_pil().save(str(prefix.with_suffix('.png')),dpi=(300,300))
                doc.close()
                files.append(pdf)
                if not spread: thumbs.append((style,book,prefix.with_suffix('.png')))
    # Eight-page front-cover proof, exact A4, suitable for browsing/printing.
    proof=OUT/'八款前封_选款册.pdf'
    c=canvas.Canvas(str(proof),pagesize=(210*mm,H*mm),pageCompression=1)
    c.setTitle('四套新封面 · 八款前封选款册')
    for style in range(4):
        for book in (0,1): front(Page(c),style,book);c.showPage()
    c.save()
    # Contact sheet built only from final rendered PDFs.
    sheet=Image.new('RGB',(1800,1510),'#E8E6E1');draw=ImageDraw.Draw(sheet)
    font=ImageFont.truetype('/System/Library/Fonts/STHeiti Medium.ttc',24,index=1)
    small=ImageFont.truetype('/System/Library/Fonts/STHeiti Light.ttc',19,index=1)
    for style in range(4):
        x=34+style*443
        draw.text((x,22),FAMILIES[style][0].replace('_',' · '),font=font,fill='#2D3539')
        for book in (0,1):
            y=75+book*711
            path=next(p for s,b,p in thumbs if s==style and b==book)
            im=Image.open(path).convert('RGB');im.thumbnail((406,575),Image.Resampling.LANCZOS)
            sheet.paste(im,(x,y));draw.text((x,y+591),'练习全书' if book else '理论全书',font=small,fill='#424A4D')
    sheet.save(OUT/'四套封面总览.jpg',quality=94)
    report=[]
    for file in files:
        reader=PdfReader(file);page=reader.pages[0];w=float(page.mediabox.width)/mm;h=float(page.mediabox.height)/mm
        book='练习' in str(file);sw=21.0 if book else 19.8
        expected=(420+sw) if '三面展开' in file.name else 210
        assert abs(w-expected)<.001 and abs(h-297)<.001,(file,w,h)
        text=page.extract_text();assert all(ch in text for ch in '英语认知句法')
        assert ('练习全书' if book else '理论全书') in text.replace('\n','')
        report.append({'file':str(file.relative_to(OUT)),'mm':[round(w,4),round(h,4)],'pages':len(reader.pages)})
    (OUT/'尺寸与文字核验.json').write_text(json.dumps(report,ensure_ascii=False,indent=2))
    (OUT/'打印说明.txt').write_text('四套新封面 v3（04-07）/ 2026-11-30\n\n每套包括理论与练习双册，每册含前封 A4、三面展开的矢量 PDF 和 300dpi PNG。\n前封：210 × 297 mm。\n理论展开：439.8 × 297 mm；书脊 19.8 mm（适配 80g 纸 387 页，共 11 篇含综合应用与附录一至九）。\n练习展开：441.0 × 297 mm；书脊 21.0 mm（适配 80g 纸 412 页，共 10 篇，762 题）。\n展开顺序：封底 / 书脊 / 前封。折线自左起位于 210 mm 和 229.8 / 231.0 mm。\nPDF 按 100% 实际大小打印；展开图需使用大于 A3 的纸张或卷筒纸。\n当前为净尺寸稿，无额外出血和裁切标记。满版印刷交由印店按设备要求加出血。\n书脊为按 80g 纸页数测算值，装订前按实测厚度微调。\n深色典藏的金色为普通色值模拟，不包含烫金工艺。\n可编辑生成源：.creative-design/cover-sets-v3/generate.py。\n',encoding='utf-8')
    print(f'Created {len(files)} covers + proof, 300dpi PNGs, overview and validation: {OUT}',flush=True)

if __name__=='__main__':main()
