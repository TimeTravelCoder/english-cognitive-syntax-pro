"""Four additional vector cover families (12-15), editable ReportLab source.
All geometry in mm. Renders exact 300dpi PNGs via PyMuPDF and validates dimensions & text.
"""
from pathlib import Path
import json
import math
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from pypdf import PdfReader
import pypdfium2 as pdfium
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / 'output/pdf/四套新封面_v5_2026-11-27'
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
PAPER = '#FAF6EE'

# (folder_name, [theory_primary, practice_primary], [theory_accent, practice_accent], [theory_paper, practice_paper])
FAMILIES = [
    ('12_牛津双框', ['#4F1D24', '#1D354A'], ['#B5945B', '#B5945B'], ['#FAF6EE', '#FAF6EE']),
    ('13_博物图谱', ['#28523E', '#6D4029'], ['#9B7432', '#466B56'], ['#F7F4EB', '#F7F4EB']),
    ('14_包豪斯弧', ['#20428E', '#B8412A'], ['#C24930', '#20428E'], ['#F5F2EA', '#F5F2EA']),
    ('15_墨印极简', ['#181B1E', '#2B3036'], ['#9E2B25', '#9E2B25'], ['#F8F7F4', '#EFF1F3']),
]


class Page:
    def __init__(self, c):
        self.c = c

    def rect(self, x, y, w, h, col, stroke=None, lw=0.25, fill=True):
        c = self.c
        if fill:
            c.setFillColor(HexColor(col))
        c.setStrokeColor(HexColor(stroke or col))
        c.setLineWidth(lw * mm)
        c.rect(x * mm, (H - y - h) * mm, w * mm, h * mm, fill=1 if fill else 0, stroke=1 if stroke else 0)

    def line(self, x1, y1, x2, y2, col, lw=0.25):
        c = self.c
        c.setStrokeColor(HexColor(col))
        c.setLineWidth(lw * mm)
        c.line(x1 * mm, (H - y1) * mm, x2 * mm, (H - y2) * mm)

    def circle(self, x, y, r, col, lw=0.25, fill=None):
        c = self.c
        c.setStrokeColor(HexColor(col))
        c.setLineWidth(lw * mm)
        if fill:
            c.setFillColor(HexColor(fill))
        c.circle(x * mm, (H - y) * mm, r * mm, stroke=1, fill=bool(fill))

    def wedge(self, cx, cy, r, start_deg, extent_deg, col):
        c = self.c
        c.setFillColor(HexColor(col))
        c.setStrokeColor(HexColor(col))
        c.wedge((cx - r) * mm, (H - cy - r) * mm, (cx + r) * mm, (H - cy + r) * mm, start_deg, extent_deg, stroke=0, fill=1)

    def arc(self, cx, cy, r, start_deg, extent_deg, col, lw=0.35):
        c = self.c
        c.setStrokeColor(HexColor(col))
        c.setLineWidth(lw * mm)
        c.arc((cx - r) * mm, (H - cy - r) * mm, (cx + r) * mm, (H - cy + r) * mm, start_deg, extent_deg)

    def text(self, s, x, y, size, col, font='Hei', align='left', spacing=0):
        c = self.c
        c.setFillColor(HexColor(col))
        c.setFont(font, size * mm)
        if spacing:
            width = pdfmetrics.stringWidth(s, font, size * mm) / mm + spacing * (len(s) - 1)
            if align == 'center':
                x -= width / 2
            elif align == 'right':
                x -= width
            for ch in s:
                c.drawString(x * mm, (H - y) * mm, ch)
                x += pdfmetrics.stringWidth(ch, font, size * mm) / mm + spacing
        elif align == 'center':
            c.drawCentredString(x * mm, (H - y) * mm, s)
        elif align == 'right':
            c.drawRightString(x * mm, (H - y) * mm, s)
        else:
            c.drawString(x * mm, (H - y) * mm, s)

    def lines(self, s, x, y, width, size, col, font='Light', leading=8):
        line = ''
        for ch in s:
            if ch == '\n':
                self.text(line, x, y, size, col, font)
                line = ''
                y += leading
            elif pdfmetrics.stringWidth(line + ch, font, size * mm) > width * mm:
                self.text(line, x, y, size, col, font)
                line = ch
                y += leading
            else:
                line += ch
        if line:
            self.text(line, x, y, size, col, font)
        return y


def botanical_vein_art(p, primary, accent):
    """Delicate geometric phyllotaxis / leaf-vein branching in lower field."""
    cx, base_y = 148, 254
    p.line(cx, base_y, cx, 152, primary, 0.38)
    for i in range(1, 8):
        y = base_y - i * 12.5
        span = 42 * math.sin(i * 0.36)
        p.line(cx, y, cx - span, y - 14, primary, 0.22)
        p.line(cx, y, cx + span, y - 14, primary, 0.22)
        p.circle(cx - span, y - 14, 1.0, accent, 0.2, accent)
        p.circle(cx + span, y - 14, 1.0, accent, 0.2, accent)
    p.circle(cx, 152, 1.5, accent, 0.25, accent)


def front(p, style, book):
    practice = book == 1
    vol = '练习全书' if practice else '理论全书'
    en = 'PRACTICE VOLUME' if practice else 'THEORY VOLUME'
    _, colors, accents, papers = FAMILIES[style]
    base = colors[book]
    acc = accents[book]
    bg = papers[book]

    p.c.saveState()
    clip = p.c.beginPath()
    clip.rect(0, 0, 210 * mm, H * mm)
    p.c.clipPath(clip, stroke=0, fill=0)

    if style == 0:
        # 12_牛津双框: Deep cloth cover + inset ivory tipped-in title plate
        p.rect(0, 0, 210, H, base)
        p.rect(11, 11, 188, 275, base, stroke=acc, lw=0.25, fill=False)

        # Tipped-in ivory label plate
        p.rect(32, 44, 146, 134, bg, stroke=acc, lw=0.55, fill=True)
        p.rect(35, 47, 140, 128, bg, stroke=base, lw=0.2, fill=False)

        p.text('ENGLISH COGNITIVE SYNTAX', 105, 65, 2.5, acc, 'Roman', align='center', spacing=0.45)
        p.line(68, 72, 142, 72, acc, 0.25)

        p.text('英语认知句法', 105, 108, 14.5, base, 'SongBold', align='center', spacing=1.5)
        p.text(vol, 105, 132, 6.8, base, 'Song', align='center', spacing=2.0)
        p.text(en, 105, 146, 2.4, '#5B554D', 'Roman', align='center', spacing=0.35)
        p.text('II' if practice else 'I', 105, 165, 5.2, acc, 'Roman', align='center')

        # Subtle blind-debossed lines below plate
        for y in (212, 220, 228):
            p.line(32, y, 178, y, acc, 0.16)

        p.text('结构 · 意义 · 运用', 105, 258, 3.4, bg, 'Song', align='center', spacing=0.9)
        p.text('OXFORD MONOGRAPH EDITION', 105, 272, 2.1, acc, 'Roman', align='center', spacing=0.35)

    elif style == 1:
        # 13_博物图谱: Natural history botanical plate + measurement ticks
        p.rect(0, 0, 210, H, bg)
        p.rect(16, 16, 178, 265, bg, stroke=base, lw=0.35, fill=False)

        # Measurement ruler ticks along left inner edge
        for k in range(25):
            ty = 26 + k * 10
            p.line(16, ty, 19.5 if k % 5 == 0 else 17.8, ty, acc, 0.2)

        p.text('PLATE NO. 02' if practice else 'PLATE NO. 01', 26, 29, 2.4, acc, 'Roman', spacing=0.35)
        p.text(en, 184, 29, 2.4, base, 'Roman', align='right', spacing=0.3)
        p.line(26, 35, 184, 35, base, 0.22)

        p.text('英语认知', 26, 72, 15, base, 'SongBold', spacing=0.8)
        p.text('句法', 26, 100, 22, base, 'SongBold', spacing=1.6)
        p.text('English Cognitive Syntax', 26, 117, 5.2, '#4A4944', 'Italic')
        p.text(vol, 26, 136, 6.2, acc, 'Song', spacing=1.5)

        botanical_vein_art(p, base, acc)

        p.line(26, 262, 184, 262, base, 0.22)
        p.text('十篇对照 · 语境、结构与流式表达', 26, 273, 3.2, '#4A4944', 'Song')
        p.text('II' if practice else 'I', 184, 273, 4.2, acc, 'Roman', align='right')

    elif style == 2:
        # 14_包豪斯弧: Bauhaus quarter-circle & semicircle geometric cover
        p.rect(0, 0, 210, H, bg)
        mustard = '#C89228'

        # Geometric arcs in lower-right
        p.wedge(210, 297, 112, 90, 90, base)
        p.wedge(98, 244, 38, 0, 180, acc)
        p.circle(68, 226, 13, mustard, 0.1, mustard)
        p.arc(210, 297, 130, 90, 90, '#22262A', 0.35)

        p.text('ENGLISH COGNITIVE SYNTAX', 22, 24, 2.6, '#22262A', 'Helvetica', spacing=0.35)
        p.text('02' if practice else '01', 188, 24, 3.8, base, 'Helvetica', align='right')
        p.line(22, 31, 188, 31, '#22262A', 0.3)

        p.text('英语认知', 22, 74, 16, '#1E2226', 'Hei', spacing=0.6)
        p.text('句法', 22, 105, 23, '#1E2226', 'Hei', spacing=1.5)
        p.rect(22, 118, 42, 1.8, acc)
        p.text(vol, 22, 136, 6.8, base, 'Hei', spacing=1.2)
        p.text(en, 22, 148, 2.6, '#50555B', 'Helvetica', spacing=0.35)

        p.text('FORM / MEANING / USE', 22, 276, 2.5, '#22262A', 'Helvetica', spacing=0.3)

    else:
        # 15_墨印极简: Ultra-restrained monochrome + single vermilion dot/square
        p.rect(0, 0, 210, H, bg)
        p.line(22, 32, 188, 32, base, 0.35)
        p.text('ENGLISH COGNITIVE SYNTAX', 22, 26, 2.5, base, 'Helvetica', spacing=0.45)
        p.text('II' if practice else 'I', 188, 26, 3.6, acc, 'Roman', align='right')

        p.text('英语认知', 22, 108, 17, base, 'SongBold', spacing=1.2)
        p.text('句法', 22, 140, 24, base, 'SongBold', spacing=2.2)

        p.rect(22, 158, 4.5, 4.5, acc)
        p.text(vol, 32, 162.5, 6.6, base, 'Song', spacing=1.8)
        p.text(en, 32, 174, 2.4, '#5C6268', 'Helvetica', spacing=0.35)

        p.line(22, 246, 188, 246, base, 0.2)
        p.text('结构 · 意义 · 运用', 22, 261, 3.4, base, 'Song', spacing=0.8)
        p.text('MONOCHROME PRINT EDITION', 188, 261, 2.2, '#5C6268', 'Helvetica', align='right', spacing=0.25)

    p.c.restoreState()


def back(p, style, book):
    _, colors, accents, papers = FAMILIES[style]
    base = colors[book]
    acc = accents[book]
    bg = papers[book]
    is_dark = style == 0
    page_bg = base if is_dark else bg
    ink = bg if is_dark else '#1F2428'
    title_col = acc if is_dark else base

    p.c.saveState()
    clip = p.c.beginPath()
    clip.rect(0, 0, 210 * mm, H * mm)
    p.c.clipPath(clip, stroke=0, fill=0)

    p.rect(0, 0, 210, H, page_bg)
    if style == 0:
        p.rect(11, 11, 188, 275, page_bg, stroke=acc, lw=0.25, fill=False)
    elif style == 1:
        p.rect(16, 16, 178, 265, page_bg, stroke=base, lw=0.35, fill=False)

    x0 = 26
    p.text('从理解结构，到自主运用。', x0, 56, 7, title_col, 'SongBold')
    p.line(x0, 69, 184, 69, acc, 0.35)
    para = (
        '与理论全书九篇对照，从句法基础、介词修饰链到写作编码、阅读解码，再延伸至高考应用、听说训练与中英互译。通过分层训练、作答记录与参考解析，将结构理解转化为实际表达。'
        if book else
        '以认知语言学与构式语法为线索，连接英语结构、意义与运用。从短语组块和介词修饰链出发，逐步进入写作编码、阅读解码、听说应用与中英互译，建立可以迁移的句法理解框架。'
    )
    p.lines(para, x0, 91, 154, 4.2, ink, 'Song', 9)
    topics = ['句法基础 / 介词修饰链', '写作编码 / 阅读解码', '高考应用 / 听说应用', '资源与进阶 / 中英互译']
    for j, s in enumerate(topics):
        p.text(f'{j + 1:02}', x0, 177 + j * 13, 3, acc, 'Helvetica')
        p.text(s, x0 + 15, 177 + j * 13, 3.8, ink, 'Light')
    p.line(x0, 243, 184, 243, acc, 0.25)
    p.text('10 篇 · 770 个独立作答区' if book else '11 篇 · 结构、意义、综合与工具总录', x0, 258, 3.7, ink, 'Song')
    p.text('ENGLISH COGNITIVE SYNTAX', x0, 276, 2.5, title_col, 'Roman', spacing=0.25)

    p.c.restoreState()


def spine(p, style, book, width):
    _, colors, accents, papers = FAMILIES[style]
    base = colors[book]
    acc = accents[book]
    bg = papers[book]

    p.c.saveState()
    clip = p.c.beginPath()
    clip.rect(0, 0, width * mm, H * mm)
    p.c.clipPath(clip, stroke=0, fill=0)

    if style == 1:
        p.rect(0, 0, width, H, bg)
        ink = base
        p.line(1.2, 16, width - 1.2, 16, base, 0.35)
        p.line(1.2, H - 16, width - 1.2, H - 16, base, 0.35)
    else:
        p.rect(0, 0, width, H, base)
        ink = PAPER

    p.text('II' if book else 'I', width / 2, 31, 4, acc if style in (0, 3) else ink, 'Roman', align='center')
    for j, ch in enumerate('英语认知句法'):
        p.text(ch, width / 2, 78 + j * 11, 5.7, ink, 'SongBold', align='center')
    for j, ch in enumerate('练习全书' if book else '理论全书'):
        p.text(ch, width / 2, 178 + j * 7, 3.4, ink, 'Song', align='center')
    p.line(width * 0.25, 254, width * 0.75, 254, acc, 0.35)

    p.c.restoreState()


def make_cover(file, style, book, spread):
    sw = 21.3 if book else 20.1
    width = 420 + sw if spread else 210
    c = canvas.Canvas(str(file), pagesize=(width * mm, H * mm), pageCompression=1)
    c.setTitle('英语认知句法 · ' + ('练习全书' if book else '理论全书') + ' · ' + FAMILIES[style][0])
    if spread:
        back(Page(c), style, book)
        c.saveState()
        c.translate(210 * mm, 0)
        spine(Page(c), style, book, sw)
        c.restoreState()
        c.saveState()
        c.translate((210 + sw) * mm, 0)
        front(Page(c), style, book)
        c.restoreState()
    else:
        front(Page(c), style, book)
    c.showPage()
    c.save()


def render_png(pdf_path: Path, png_path: Path, dpi: int = 300):
    doc = pdfium.PdfDocument(str(pdf_path))
    doc[0].render(scale=dpi / 72).to_pil().save(str(png_path), dpi=(dpi, dpi))
    doc.close()


def main():
    files = []
    thumbs = []
    for style, (family, _, __, ___) in enumerate(FAMILIES):
        for book in (0, 1):
            d = OUT / family / ('练习' if book else '理论')
            d.mkdir(parents=True, exist_ok=True)
            for spread in (False, True):
                stem = '三面展开' if spread else '前封A4'
                pdf = d / f'{stem}_打印.pdf'
                make_cover(pdf, style, book, spread)
                png = d / f'{stem}_300dpi.png'
                render_png(pdf, png, dpi=300)
                files.append(pdf)
                if not spread:
                    thumbs.append((style, book, png))

    proof = OUT / '八款前封_选款册.pdf'
    c = canvas.Canvas(str(proof), pagesize=(210 * mm, H * mm), pageCompression=1)
    c.setTitle('四套新封面 v5 · 八款前封选款册')
    for style in range(4):
        for book in (0, 1):
            front(Page(c), style, book)
            c.showPage()
    c.save()

    sheet = Image.new('RGB', (1800, 1510), '#E8E6E1')
    draw = ImageDraw.Draw(sheet)
    font = ImageFont.truetype('/System/Library/Fonts/STHeiti Medium.ttc', 24, index=1)
    small = ImageFont.truetype('/System/Library/Fonts/STHeiti Light.ttc', 19, index=1)
    for style in range(4):
        x = 34 + style * 443
        draw.text((x, 22), FAMILIES[style][0].replace('_', ' · '), font=font, fill='#2D3539')
        for book in (0, 1):
            y = 75 + book * 711
            path = next(p for s, b, p in thumbs if s == style and b == book)
            im = Image.open(path).convert('RGB')
            im.thumbnail((406, 575), Image.Resampling.LANCZOS)
            sheet.paste(im, (x, y))
            draw.text((x, y + 591), '练习全书' if book else '理论全书', font=small, fill='#424A4D')
    sheet.save(OUT / '四套封面总览.jpg', quality=94)

    report = []
    for file in files:
        reader = PdfReader(file)
        page = reader.pages[0]
        w = float(page.mediabox.width) / mm
        h = float(page.mediabox.height) / mm
        book = '练习' in str(file)
        sw = 21.3 if book else 20.1
        expected = (420 + sw) if '三面展开' in file.name else 210
        assert abs(w - expected) < 0.001 and abs(h - 297) < 0.001, (file, w, h)
        text = page.extract_text()
        assert all(ch in text for ch in '英语认知句法'), (file, text)
        assert ('练习全书' if book else '理论全书') in text.replace('\n', '').replace(' ', ''), (file, text)
        report.append({'file': str(file.relative_to(OUT)), 'mm': [round(w, 4), round(h, 4)], 'pages': len(reader.pages)})

    (OUT / '尺寸与文字核验.json').write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding='utf-8')
    (OUT / '打印说明.txt').write_text(
        '四套新封面 v5（12-15）/ 2026-11-30\n\n'
        '每套包括理论与练习双册，每册含前封 A4、三面展开的矢量 PDF 和 300dpi PNG。\n'
        '前封：210 × 297 mm。\n'
        '理论展开：440.1 × 297 mm；书脊 20.1 mm（适配 80g 纸 393 页，共 11 篇含综合应用与附录一至九）。\n'
        '练习展开：441.3 × 297 mm；书脊 21.3 mm（适配 80g 纸 418 页，共 10 篇，770 题）。\n'
        '展开顺序：封底 / 书脊 / 前封。折线自左起位于 210 mm 和 230.1 / 231.3 mm。\n'
        'PDF 按 100% 实际大小打印；展开图需使用大于 A3 的纸张或卷筒纸。\n'
        '当前为净尺寸稿，无额外出血和裁切标记。满版印刷交由印店按设备要求加出血。\n'
        '书脊为按 80g 纸页数测算值，装订前按实测厚度微调。\n'
        '可编辑生成源：.creative-design/cover-sets-v5/generate.py。\n',
        encoding='utf-8',
    )
    print(f'Created {len(files)} covers + proof, 300dpi PNGs, overview and validation: {OUT}', flush=True)


if __name__ == '__main__':
    main()
