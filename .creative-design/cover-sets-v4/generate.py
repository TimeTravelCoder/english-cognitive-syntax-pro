"""Four additional vector cover families (08-11), editable ReportLab source.
All geometry in mm. Renders exact 300dpi PNGs via PyMuPDF and validates dimensions & text.
"""
from pathlib import Path
import json
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from pypdf import PdfReader
import pypdfium2 as pdfium
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / 'output/pdf/四套新封面_v4_2026-11-16'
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
    ('08_企鹅三段', ['#1F4E79', '#245947'], ['#C86D3B', '#C86D3B'], ['#FAF6EE', '#FAF6EE']),
    ('09_句法树图', ['#2E3268', '#1D4D5F'], ['#C84B31', '#C98A2C'], ['#F2F3F0', '#F2F3F0']),
    ('10_活版框格', ['#6B242B', '#3E2F26'], ['#9A7B4F', '#4B6B5A'], ['#F7F2E8', '#F7F2E8']),
    ('11_双栏对位', ['#223B73', '#A8422B'], ['#D96B43', '#2E4F6E'], ['#F6F3EC', '#F6F3EC']),
]


class Page:
    def __init__(self, c):
        self.c = c

    def rect(self, x, y, w, h, col, stroke=None, lw=0.25, fill=True):
        c = self.c
        if fill:
            c.setFillColor(HexColor(col))
        if stroke:
            c.setStrokeColor(HexColor(stroke))
            c.setLineWidth(lw * mm)
        else:
            c.setStrokeColor(HexColor(col))
            c.setLineWidth(lw * mm)
        c.rect(x * mm, (H - y - h) * mm, w * mm, h * mm, fill=1 if fill else 0, stroke=1 if stroke else 0)

    def round_rect(self, x, y, w, h, r, col, stroke=None, lw=0.25, fill=True):
        c = self.c
        if fill:
            c.setFillColor(HexColor(col))
        if stroke:
            c.setStrokeColor(HexColor(stroke))
            c.setLineWidth(lw * mm)
        c.roundRect(x * mm, (H - y - h) * mm, w * mm, h * mm, r * mm, fill=1 if fill else 0, stroke=1 if stroke else 0)

    def line(self, x1, y1, x2, y2, col, lw=0.25):
        c = self.c
        c.setStrokeColor(HexColor(col))
        c.setLineWidth(lw * mm)
        c.line(x1 * mm, (H - y1) * mm, x2 * mm, (H - y2) * mm)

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

    def circle(self, x, y, r, col, lw=0.25, fill=None):
        c = self.c
        c.setStrokeColor(HexColor(col))
        c.setLineWidth(lw * mm)
        if fill:
            c.setFillColor(HexColor(fill))
        c.circle(x * mm, (H - y) * mm, r * mm, stroke=1, fill=bool(fill))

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


def syntax_tree_art(p, primary, accent, paper):
    """Clean architectural phrase-structure tree in the lower-right field."""
    # Root S -> NP + VP, VP -> V + NP, NP -> Det + N, PP -> P + NP
    nodes = {
        'S': (138, 152),
        'NP1': (92, 182),
        'VP': (162, 182),
        'Det1': (72, 214),
        'N1': (108, 214),
        'V': (136, 214),
        'NP2': (176, 214),
        'Det2': (156, 246),
        'N2': (190, 246),
    }
    edges = [
        ('S', 'NP1'), ('S', 'VP'),
        ('NP1', 'Det1'), ('NP1', 'N1'),
        ('VP', 'V'), ('VP', 'NP2'),
        ('NP2', 'Det2'), ('NP2', 'N2'),
    ]
    # Subtle horizontal level guides
    for y in (152, 182, 214, 246):
        p.line(54, y, 198, y, primary, 0.08)
    for a_k, b_k in edges:
        x1, y1 = nodes[a_k]
        x2, y2 = nodes[b_k]
        p.line(x1, y1, x2, y2, primary, 0.32)
    labels = {
        'S': 'S', 'NP1': 'NP', 'VP': 'VP',
        'Det1': 'Det', 'N1': 'N', 'V': 'V', 'NP2': 'NP',
        'Det2': 'P', 'N2': 'NP',
    }
    for k, (x, y) in nodes.items():
        is_root = k in ('S', 'VP', 'NP2')
        p.circle(x, y, 2.2 if is_root else 1.5, primary, 0.35, accent if k == 'S' else paper)
        p.text(labels[k], x + 3.5, y + 1.1, 2.3, primary, 'Helvetica')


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
        # 08_企鹅三段: Classic tri-band academic paperback
        p.rect(0, 0, 210, H, bg)
        p.rect(0, 0, 210, 62, base)
        p.rect(0, 232, 210, 65, base)
        p.line(0, 65, 210, 65, acc, 0.45)
        p.line(0, 229, 210, 229, acc, 0.45)

        p.text('ENGLISH COGNITIVE SYNTAX', 105, 25, 2.8, bg, 'Helvetica', align='center', spacing=0.45)
        p.text('九 篇 对 照 系 列', 105, 42, 3.3, bg, 'Song', align='center', spacing=0.8)

        # Central cream panel
        p.text('英语认知句法', 105, 118, 16.5, '#1F2428', 'SongBold', align='center', spacing=1.2)
        p.line(75, 134, 135, 134, acc, 0.45)
        p.text(vol, 105, 154, 7.2, base, 'Song', align='center', spacing=2.0)
        p.text(en, 105, 168, 2.7, '#555A5E', 'Helvetica', align='center', spacing=0.4)

        # Oval volume badge
        p.round_rect(92, 186, 26, 11, 5.5, bg, stroke=base, lw=0.4, fill=True)
        p.text('II' if practice else 'I', 105, 193.3, 4.2, base, 'Roman', align='center')

        # Bottom band
        p.text('结构 · 意义 · 运用', 105, 256, 3.8, bg, 'Song', align='center', spacing=0.8)
        p.text('COGNITIVE LINGUISTICS & CONSTRUCTION GRAMMAR', 105, 272, 2.1, bg, 'Helvetica', align='center', spacing=0.25)

    elif style == 1:
        # 09_句法树图: Architectural phrase-structure diagram
        p.rect(0, 0, 210, H, bg)
        p.line(20, 24, 190, 24, base, 0.35)
        p.text('ENGLISH COGNITIVE SYNTAX', 20, 19, 2.5, base, 'Helvetica', spacing=0.35)
        p.text('VOL. 02' if practice else 'VOL. 01', 190, 19, 2.5, acc, 'Helvetica', align='right', spacing=0.25)

        p.text('英语认知', 20, 64, 15.5, '#1D2226', 'Hei', spacing=0.6)
        p.text('句法', 20, 94, 22.5, '#1D2226', 'Hei', spacing=1.4)

        p.rect(20, 108, 4.5, 18, acc)
        p.text(vol, 29, 117, 6.5, base, 'Hei', spacing=1.2)
        p.text(en, 29, 126, 2.5, '#596066', 'Helvetica', spacing=0.3)

        syntax_tree_art(p, base, acc, bg)

        p.line(20, 266, 190, 266, base, 0.25)
        p.text('从短语组块到句法结构，建立可迁移的语言理解框架', 20, 278, 3.2, '#3A4045', 'Light')
        p.text('02' if practice else '01', 190, 278, 3.4, acc, 'Helvetica', align='right')

    elif style == 2:
        # 10_活版框格: Classical letterpress folio with double mitered rules
        p.rect(0, 0, 210, H, bg)
        p.rect(14, 14, 182, 269, bg, stroke=base, lw=0.55, fill=False)
        p.rect(17.5, 17.5, 175, 262, bg, stroke=acc, lw=0.2, fill=False)

        # Corner ticks
        for cx, cy in [(14, 14), (196, 14), (14, 283), (196, 283)]:
            p.circle(cx, cy, 0.9, base, 0.2, bg)

        p.text('THEORY VOLUME' if not practice else 'PRACTICE VOLUME', 105, 34, 2.6, acc, 'Roman', align='center', spacing=0.45)
        p.line(48, 42, 162, 42, acc, 0.22)

        p.text('英语认知句法', 105, 92, 15.5, base, 'SongBold', align='center', spacing=1.6)
        p.text('English Cognitive Syntax', 105, 112, 6.2, '#2B2927', 'Italic', align='center')

        # Classical ornament diamond + rule
        p.line(42, 134, 96, 134, acc, 0.25)
        p.line(114, 134, 168, 134, acc, 0.25)
        p.circle(105, 134, 1.4, base, 0.3, acc)

        p.text(vol, 105, 156, 7.2, base, 'Song', align='center', spacing=2.4)
        p.text('II' if practice else 'I', 105, 206, 22, acc, 'Roman', align='center')

        p.line(42, 242, 168, 242, acc, 0.22)
        p.text('结构 · 意义 · 运用', 105, 257, 3.6, base, 'Song', align='center', spacing=0.9)
        p.text('NINE-PART INTEGRATED EDITION', 105, 269, 2.2, '#6A655E', 'Roman', align='center', spacing=0.35)

    else:
        # 11_双栏对位: Asymmetric vertical split diptych + 9-part ladder
        split_x = 68
        p.rect(0, 0, split_x, H, base)
        p.rect(split_x, 0, 210 - split_x, H, bg)
        p.rect(split_x - 2.2, 0, 2.2, H, acc)

        # Left color column: rotated English title + volume mark
        p.text('II' if practice else 'I', 34, 38, 11, bg, 'Roman', align='center')
        p.line(20, 48, 48, 48, acc, 0.5)

        p.c.saveState()
        p.c.translate(38 * mm, (H - 262) * mm)
        p.c.rotate(90)
        p.c.setFillColor(HexColor(bg))
        p.c.setFont('Helvetica', 4.6 * mm)
        p.c.drawString(0, 0, 'ENGLISH COGNITIVE SYNTAX')
        p.c.restoreState()

        # Right paper column: crisp Chinese title + 9-bar ladder
        rx = split_x + 18
        p.text(en, rx, 32, 2.6, acc, 'Helvetica', spacing=0.35)
        p.text('英语认知', rx, 82, 15, '#1F2428', 'Hei', spacing=0.6)
        p.text('句法', rx, 112, 22, '#1F2428', 'Hei', spacing=1.5)
        p.text(vol, rx, 134, 6.8, base, 'Hei', spacing=1.3)

        # 9-part rhythm ladder representing the 9 chapters
        widths = [38, 46, 54, 62, 70, 62, 54, 46, 86]
        for idx, w in enumerate(widths):
            y = 176 + idx * 7.2
            p.rect(rx, y, w, 2.2, acc if idx == 8 else base)

        p.text('九篇对照 · 理论与练习贯通', rx, 264, 3.4, '#3A3F44', 'Light', spacing=0.3)
        p.text('02' if practice else '01', 192, 264, 4.0, base, 'Helvetica', align='right')

    p.c.restoreState()


def back(p, style, book):
    _, colors, accents, papers = FAMILIES[style]
    base = colors[book]
    acc = accents[book]
    bg = papers[book]
    ink = '#1F2428' if style != 2 else '#2B2927'

    p.c.saveState()
    clip = p.c.beginPath()
    clip.rect(0, 0, 210 * mm, H * mm)
    p.c.clipPath(clip, stroke=0, fill=0)

    p.rect(0, 0, 210, H, bg)
    if style == 0:
        p.rect(0, 0, 210, 24, base)
        p.rect(0, H - 24, 210, 24, base)
    elif style == 2:
        p.rect(14, 14, 182, 269, bg, stroke=base, lw=0.45, fill=False)
        p.rect(17.5, 17.5, 175, 262, bg, stroke=acc, lw=0.2, fill=False)
    elif style == 3:
        p.rect(0, 0, 14, H, base)
        p.rect(14, 0, 2.0, H, acc)

    x0 = 26 if style == 3 else 24
    p.text('从理解结构，到自主运用。', x0, 56, 7, base, 'SongBold')
    p.line(x0, 69, 186, 69, acc, 0.35)
    para = (
        '与理论全书九篇对照，从句法基础、介词修饰链到写作编码、阅读解码，再延伸至高考应用、听说训练与中英互译。通过分层训练、作答记录与参考解析，将结构理解转化为实际表达。'
        if book else
        '以认知语言学与构式语法为线索，连接英语结构、意义与运用。从短语组块和介词修饰链出发，逐步进入写作编码、阅读解码、听说应用与中英互译，建立可以迁移的句法理解框架。'
    )
    p.lines(para, x0, 91, 156, 4.2, ink, 'Song', 9)
    topics = ['句法基础 / 介词修饰链', '写作编码 / 阅读解码', '高考应用 / 听说应用', '资源与进阶 / 中英互译']
    for j, s in enumerate(topics):
        p.text(f'{j + 1:02}', x0, 177 + j * 13, 3, acc, 'Helvetica')
        p.text(s, x0 + 15, 177 + j * 13, 3.8, ink, 'Light')
    p.line(x0, 243, 186, 243, acc, 0.25)
    p.text('10 篇 · 770 个独立作答区' if book else '11 篇 · 结构、意义、综合与工具总录', x0, 258, 3.7, ink, 'Song')
    p.text('ENGLISH COGNITIVE SYNTAX', x0, 279, 2.5, base, 'Roman', spacing=0.25)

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

    if style == 2:
        p.rect(0, 0, width, H, bg)
        ink = base
        p.line(1.2, 14, width - 1.2, 14, base, 0.4)
        p.line(1.2, H - 14, width - 1.2, H - 14, base, 0.4)
    else:
        p.rect(0, 0, width, H, base)
        ink = PAPER

    p.text('II' if book else 'I', width / 2, 31, 4, ink, 'Roman', align='center')
    for j, ch in enumerate('英语认知句法'):
        p.text(ch, width / 2, 78 + j * 11, 5.7, ink, 'SongBold', align='center')
    for j, ch in enumerate('练习全书' if book else '理论全书'):
        p.text(ch, width / 2, 178 + j * 7, 3.4, ink, 'Song', align='center')
    p.line(width * 0.25, 254, width * 0.75, 254, acc if style != 0 else PAPER, 0.35)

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

    # Eight-page front-cover proof
    proof = OUT / '八款前封_选款册.pdf'
    c = canvas.Canvas(str(proof), pagesize=(210 * mm, H * mm), pageCompression=1)
    c.setTitle('四套新封面 v4 · 八款前封选款册')
    for style in range(4):
        for book in (0, 1):
            front(Page(c), style, book)
            c.showPage()
    c.save()

    # Overview contact sheet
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

    # Validation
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
        assert ('练习全书' if book else '理论全书') in text.replace('\n', ''), (file, text)
        report.append({'file': str(file.relative_to(OUT)), 'mm': [round(w, 4), round(h, 4)], 'pages': len(reader.pages)})

    (OUT / '尺寸与文字核验.json').write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding='utf-8')
    (OUT / '打印说明.txt').write_text(
        '四套新封面 v4（08-11）/ 2026-11-30\n\n'
        '每套包括理论与练习双册，每册含前封 A4、三面展开的矢量 PDF 和 300dpi PNG。\n'
        '前封：210 × 297 mm。\n'
        '理论展开：440.1 × 297 mm；书脊 20.1 mm（适配 80g 纸 393 页，共 11 篇含综合应用与附录一至九）。\n'
        '练习展开：441.3 × 297 mm；书脊 21.3 mm（适配 80g 纸 418 页，共 10 篇，770 题）。\n'
        '展开顺序：封底 / 书脊 / 前封。折线自左起位于 210 mm 和 230.1 / 231.3 mm。\n'
        'PDF 按 100% 实际大小打印；展开图需使用大于 A3 的纸张或卷筒纸。\n'
        '当前为净尺寸稿，无额外出血和裁切标记。满版印刷交由印店按设备要求加出血。\n'
        '书脊为按 80g 纸页数测算值，装订前按实测厚度微调。\n'
        '可编辑生成源：.creative-design/cover-sets-v4/generate.py。\n',
        encoding='utf-8',
    )
    print(f'Created {len(files)} covers + proof, 300dpi PNGs, overview and validation: {OUT}', flush=True)


if __name__ == '__main__':
    main()
