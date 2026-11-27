"""Split 【合集】英语认知句法练习全书.md into:
1) 纯习题版 (exercises & worksheets only, no answer sections)
2) 独立答案解析册 (all 9 chapters' answer sections with matching chapter structure)
Render both via render_practice_split.cjs in two passes (real TOC page numbers + multi-level PDF bookmarks).
"""
from pathlib import Path
from io import BytesIO
import json
import re
import shutil
import subprocess
from html.parser import HTMLParser
from pypdf import PdfReader, PdfWriter

ROOT = Path(__file__).resolve().parent
SRC = ROOT / '【合集】英语认知句法练习全书.md'
TMP = ROOT / 'tmp/split_practice'
TMP.mkdir(parents=True, exist_ok=True)
OUT_DIR = ROOT / '排版成品/题解分离版'
OUT_DIR.mkdir(parents=True, exist_ok=True)

NODE_BIN = str(Path.home() / '.cache/codex-runtimes/codex-primary-runtime/dependencies/node/bin/node')
if not Path(NODE_BIN).exists():
    NODE_BIN = 'node'

ANSWER_HEADINGS = {
    '1': '## 1.7 参考答案与元认知自评',
    '2': '## 2.12 参考答案与详细解析',
    '3': '## 3.6 参考答案与示范文本',
    '4': '## 4.12 参考答案与详细解析',
    '5': '## 5.9 参考答案与逆向解码图解',
    '6': '## 6.4 满分示范文本、评分标准与得分要点',
    '7': '## 7.5 参考答案与听说认知精解（第 1—25 题）',
    '8': '## 8.5 参考答案与跨学科精解',
    '9': '## 9.6 参考译文、多维评分标准与转换逻辑图解',
}


def split_markdown():
    text = SRC.read_text(encoding='utf-8').replace('\r\n', '\n')
    # Split into preamble + chapters by <h1 id="sec-X">
    parts = re.split(r'(?=<h1 id="sec-\d+">)', text)
    preamble = parts[0]
    chapters = parts[1:]

    q_chunks = [preamble]
    a_chunks = ['# 英语认知句法练习全书（独立答案解析册）\n\n> 本册汇集全书第 1–9 篇全部参考答案、示范文本、评分标准与认知精解，与《英语认知句法练习全书（纯习题版）》1:1 镜面对照。\n\n']

    for ch in chapters:
        m = re.match(r'<h1 id="sec-(\d+)">([^<]+)</h1>', ch)
        assert m, ch[:120]
        sec_num, sec_title = m.group(1), m.group(2)
        ans_h = ANSWER_HEADINGS[sec_num]
        idx = ch.find(ans_h)
        assert idx != -1, f'Missing {ans_h} in chapter {sec_num}'

        before_ans = ch[:idx]
        after_start = ch[idx:]
        # Find next top-level ## heading (like ## 1.8, ## 3.7, ## 8.6) if any
        next_h2 = re.search(r'\n## \d+\.\d+ ', after_start[len(ans_h):])
        if next_h2:
            split_pos = len(ans_h) + next_h2.start()
            ans_body = after_start[:split_pos]
            tail_body = after_start[split_pos:]
        else:
            ans_body = after_start
            tail_body = ''

        note = f'\n> [!cn-practice]\n> **参考答案与解析**：本篇全部参考答案与解析已独立收录于配套《英语认知句法练习全书（独立答案解析册）》第 {sec_num} 篇。\n\n'
        q_chunks.append(before_ans + note + tail_body)
        a_chunks.append(f'<h1 id="sec-{sec_num}">{sec_title}</h1>\n\n---\n\n{ans_body.strip()}\n\n')

    q_md = TMP / 'questions.md'
    a_md = TMP / 'answers.md'
    q_md.write_text(''.join(q_chunks), encoding='utf-8')
    a_md.write_text(''.join(a_chunks), encoding='utf-8')
    return q_md, a_md


def parse_headings(html_text: str):
    """Extract (tag, id, text) for headings outside <nav class="toc"> using stdlib HTMLParser."""
    class HeadingParser(HTMLParser):
        def __init__(self):
            super().__init__()
            self.in_toc = False
            self.toc_depth = 0
            self.cur_tag = None
            self.cur_id = ''
            self.buf = []
            self.items = []
        def handle_starttag(self, tag, attrs):
            d = dict(attrs)
            if tag == 'nav' and 'toc' in d.get('class', ''):
                self.in_toc = True
                self.toc_depth = 1
                return
            if self.in_toc:
                if tag == 'nav':
                    self.toc_depth += 1
                return
            if tag in ('h1', 'h2', 'h3', 'h4'):
                if tag == 'h1' and 'chapter' not in d.get('class', ''):
                    return
                self.cur_tag = tag
                self.cur_id = d.get('id', '')
                self.buf = []
        def handle_endtag(self, tag):
            if self.in_toc and tag == 'nav':
                self.toc_depth -= 1
                if self.toc_depth <= 0:
                    self.in_toc = False
                return
            if self.cur_tag == tag:
                self.items.append((tag, self.cur_id, ''.join(self.buf).strip()))
                self.cur_tag = None
        def handle_data(self, data):
            if self.cur_tag:
                self.buf.append(data)
    p = HeadingParser()
    p.feed(html_text)
    return p.items


def extract_page_map(pdf_path: Path, html_path: Path):
    items = parse_headings(html_path.read_text(encoding='utf-8'))
    h1s = [(hid.replace('sec-', ''), text) for tag, hid, text in items if tag == 'h1']
    h2s = [text for tag, _, text in items if tag == 'h2']

    reader = PdfReader(BytesIO(pdf_path.read_bytes()))
    page_texts = [re.sub(r'\s+', '', p.extract_text() or '') for p in reader.pages]

    ch_map = {}
    h2_map = {}
    for num, title in h1s:
        needle = re.sub(r'\s+', '', title)
        for pno, pt in enumerate(page_texts, start=1):
            if pno <= 2:
                continue
            if needle in pt:
                ch_map[num] = pno
                break
    for title in h2s:
        needle = re.sub(r'\s+', '', title)
        for pno, pt in enumerate(page_texts, start=1):
            if pno <= 2:
                continue
            if needle in pt:
                h2_map[title] = pno
                break
    return {'chapters': ch_map, 'h2': h2_map}


def inject_bookmarks(pdf_path: Path, html_path: Path):
    items = parse_headings(html_path.read_text(encoding='utf-8'))
    headings = [(int(tag[1]), text) for tag, _, text in items]

    reader = PdfReader(BytesIO(pdf_path.read_bytes()))
    page_texts = [re.sub(r'\s+', '', p.extract_text() or '') for p in reader.pages]

    writer = PdfWriter()
    writer.clone_document_from_reader(reader)
    if '/Outlines' in writer.root_object:
        del writer.root_object['/Outlines']

    parents = {0: None}
    last_page = 2
    count = 0
    for lvl, title in headings:
        needle = re.sub(r'\s+', '', title)
        found = None
        for pno in range(last_page, len(page_texts)):
            if needle in page_texts[pno]:
                found = pno
                break
        if found is None:
            for pno in range(2, len(page_texts)):
                if needle in page_texts[pno]:
                    found = pno
                    break
        if found is None:
            found = last_page
        last_page = found
        parent = parents.get(lvl - 1)
        node = writer.add_outline_item(title, found, parent=parent)
        parents[lvl] = node
        for k in list(parents.keys()):
            if k > lvl:
                del parents[k]
        count += 1

    writer.page_mode = '/UseOutlines'
    buf = BytesIO()
    writer.write(buf)
    pdf_path.write_bytes(buf.getvalue())
    return len(reader.pages), count


def main():
    q_md, a_md = split_markdown()
    configs = [
        {
            'mdPath': str(q_md),
            'outHtml': str(OUT_DIR / '英语认知句法练习全书（纯习题版）.html'),
            'outPdf': str(OUT_DIR / '英语认知句法练习全书（纯习题版）.pdf'),
            'title': '英语认知句法练习全书（纯习题版）',
            'kicker': 'ENGLISH · COGNITIVE SYNTAX WORKBOOK',
            'sub': '模型训练 · 专项进阶 · 全书纯习题作答本',
            'meta': '共 9 篇 · 686 道独立练习 · 配套《独立答案解析册》',
            'withWorksheet': True,
            'pageMap': {},
        },
        {
            'mdPath': str(a_md),
            'outHtml': str(OUT_DIR / '英语认知句法练习全书（独立答案解析册）.html'),
            'outPdf': str(OUT_DIR / '英语认知句法练习全书（独立答案解析册）.pdf'),
            'title': '英语认知句法练习全书（独立答案解析册）',
            'kicker': 'ENGLISH · COGNITIVE SYNTAX ANSWER KEY',
            'sub': '参考答案 · 示范文本 · 评分标准与认知精解',
            'meta': '共 9 篇 · 1:1 镜面对照《纯习题版》',
            'withWorksheet': False,
            'pageMap': {},
        },
    ]

    cfg_file = TMP / 'configs.json'
    cfg_file.write_text(json.dumps(configs, ensure_ascii=False, indent=2), encoding='utf-8')
    subprocess.run([NODE_BIN, str(ROOT / 'render_practice_split.cjs'), str(cfg_file)], check=True)

    # Pass 2: fill real page numbers
    for c in configs:
        c['pageMap'] = extract_page_map(Path(c['outPdf']), Path(c['outHtml']))
    cfg_file.write_text(json.dumps(configs, ensure_ascii=False, indent=2), encoding='utf-8')
    subprocess.run([NODE_BIN, str(ROOT / 'render_practice_split.cjs'), str(cfg_file)], check=True)

    # Inject bookmarks & report
    for c in configs:
        pages, bms = inject_bookmarks(Path(c['outPdf']), Path(c['outHtml']))
        print(f"Finalized {Path(c['outPdf']).name}: {pages} pages, {bms} bookmarks")

    # Sync to final print package and ~/Documents/英语教材/
    pkg_dst = ROOT / '英语认知句法_最终打印包_2026-10-15/09_题解分离版（纯习题+独立答案）'
    doc_pkg_dst = Path.home() / 'Documents/英语教材/全套打印包/09_题解分离版（纯习题+独立答案）'
    doc_root = Path.home() / 'Documents/英语教材'
    for dst in (pkg_dst, doc_pkg_dst):
        dst.mkdir(parents=True, exist_ok=True)
        for c in configs:
            shutil.copy2(c['outPdf'], dst / Path(c['outPdf']).name)
    if doc_root.exists():
        for c in configs:
            shutil.copy2(c['outPdf'], doc_root / Path(c['outPdf']).name)


if __name__ == '__main__':
    main()
