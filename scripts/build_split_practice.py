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
import unicodedata
from html.parser import HTMLParser
from pypdf import PdfReader, PdfWriter

ROOT = Path(__file__).resolve().parent.parent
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
    '2': '## 2.15 参考答案与详细解析',
    '3': '## 3.6 参考答案与示范文本',
    '4': '## 4.12 参考答案与详细解析',
    '5': '## 5.9 参考答案与逆向解码图解',
    '6': '## 6.4 满分示范文本、评分标准与得分要点',
    '7': '## 7.6 参考答案与听说认知精解（第 1—30 题）',
    '8': '## 8.5 参考答案与跨学科精解',
    '9': '## 9.6 参考译文、多维评分标准与转换逻辑图解',
    '10': '## 10.8 参考答案与流式造句精解',
}


def split_markdown():
    text = SRC.read_text(encoding='utf-8').replace('\r\n', '\n')
    # Split into preamble + chapters by <h1 id="sec-X">
    parts = re.split(r'(?=<h1 id="sec-\d+">)', text)
    preamble = parts[0]
    chapters = parts[1:]

    q_chunks = [preamble]
    a_chunks = ['# 英语认知句法练习全书（独立答案解析册）\n\n> 本册汇集全书第 1–10 篇全部参考答案、示范文本、评分标准与认知精解，与《英语认知句法练习全书（纯习题版）》1:1 镜面对照。\n\n']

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


def _norm_nfkc(text: str) -> str:
    return unicodedata.normalize('NFKC', text or '')


def _find_chapter_pages(texts):
    ch_map = {}
    for idx, t in enumerate(texts):
        if idx >= 2:
            m = re.match(r'\s*第\s*(\d+)\s*篇\s*[：:]', t)
            if m and m.group(1) not in ch_map:
                ch_map[m.group(1)] = idx + 1
    return ch_map


def extract_page_map(pdf_path: Path, html_path: Path):
    items = parse_headings(html_path.read_text(encoding='utf-8'))
    h2s = [text for tag, _, text in items if tag == 'h2']

    reader = PdfReader(BytesIO(pdf_path.read_bytes()))
    texts = [_norm_nfkc(p.extract_text()) for p in reader.pages]
    ch_map = _find_chapter_pages(texts)

    h2_map = {}
    last_idx = 0
    for title in h2s:
        m = re.match(r'^(\d+\.\d+)\s+(.+)$', title.strip())
        if not m:
            continue
        number = m.group(1)
        part = number.split('.')[0]
        if part not in ch_map:
            continue
        rest = re.sub(r'（[^）]*）|\([^)]*\)', '', m.group(2)).strip()
        snippet = re.sub(r'\s+', '', rest)[:6]
        chap_start = ch_map[part] - 1
        lower = max(chap_start, last_idx)
        upper = ch_map[str(int(part) + 1)] - 1 if str(int(part) + 1) in ch_map else len(texts)
        found = None
        p1 = re.compile(r'(?m)^\s*' + re.escape(number) + r'(?!\.\d)\s')
        for idx in range(lower, upper):
            if p1.search(texts[idx]):
                found = idx
                break
        if found is None:
            p2 = re.compile(r'(?<![\d\.第见（\(])' + re.escape(number) + r'(?!\.\d|\s*节)\s')
            for idx in range(lower, upper):
                if p2.search(texts[idx]):
                    found = idx
                    break
        if found is None and snippet:
            for idx in range(chap_start, upper):
                if snippet in re.sub(r'\s+', '', texts[idx]):
                    found = idx
                    break
        if found is not None:
            last_idx = found
            h2_map[title] = found + 1
    return {'chapters': ch_map, 'h2': h2_map}


def inject_bookmarks(pdf_path: Path, html_path: Path):
    items = parse_headings(html_path.read_text(encoding='utf-8'))
    headings = [(int(tag[1]), text) for tag, _, text in items]

    reader = PdfReader(BytesIO(pdf_path.read_bytes()))
    texts = [_norm_nfkc(p.extract_text()) for p in reader.pages]
    compact_texts = [re.sub(r'\s+', '', t) for t in texts]
    ch_map = _find_chapter_pages(texts)

    writer = PdfWriter()
    writer.clone_document_from_reader(reader)
    if '/Outlines' in writer.root_object:
        del writer.root_object['/Outlines']

    parents = {0: None}
    last_page = 2
    chap_upper = len(texts)
    count = 0
    for lvl, title in headings:
        norm_title = _norm_nfkc(title).strip()
        found = None
        if lvl == 1:
            m_ch = re.match(r'^第\s*(\d+)\s*篇\s*[：:]', norm_title)
            if m_ch and m_ch.group(1) in ch_map:
                ch_num = m_ch.group(1)
                found = ch_map[ch_num] - 1
                next_num = str(int(ch_num) + 1)
                chap_upper = ch_map[next_num] - 1 if next_num in ch_map else len(texts)
        if found is None:
            m_num = re.match(r'^(\d+(?:\.\d+)+)\s+(.+)$', norm_title)
            if m_num:
                num = m_num.group(1)
                pat = re.compile(r'(?m)^\s*' + re.escape(num) + r'(?!\.\d)\s')
                for pno in range(last_page, chap_upper):
                    if pat.search(texts[pno]):
                        found = pno
                        break
        if found is None:
            needle = re.sub(r'\s+', '', norm_title)
            for pno in range(last_page, chap_upper):
                if needle in compact_texts[pno]:
                    found = pno
                    break
        if found is None:
            needle = re.sub(r'\s+', '', norm_title)
            for pno in range(last_page, len(compact_texts)):
                if needle in compact_texts[pno]:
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


def copy_bookmarks(base_pdf_path: Path, colored_pdf_path: Path):
    base_reader = PdfReader(BytesIO(base_pdf_path.read_bytes()))
    colored_reader = PdfReader(BytesIO(colored_pdf_path.read_bytes()))
    assert len(colored_reader.pages) == len(base_reader.pages), (
        f'{colored_pdf_path.name}: page count mismatch ({len(base_reader.pages)} vs {len(colored_reader.pages)})'
    )

    def serialize_outline(nodes):
        items = []
        for node in nodes:
            if isinstance(node, list):
                items.append(serialize_outline(node))
            else:
                items.append((node.title, base_reader.get_destination_page_number(node)))
        return items

    writer = PdfWriter()
    writer.clone_document_from_reader(colored_reader)
    if '/Outlines' in writer.root_object:
        del writer.root_object['/Outlines']

    def copy_serialized(nodes, parent=None):
        total = 0
        last = parent
        for node in nodes:
            if isinstance(node, list):
                total += copy_serialized(node, last)
            else:
                title, page_idx = node
                last = writer.add_outline_item(title, page_idx, parent=parent)
                total += 1
        return total

    count = copy_serialized(serialize_outline(base_reader.outline))
    writer.page_mode = '/UseOutlines'
    buf = BytesIO()
    writer.write(buf)
    colored_pdf_path.write_bytes(buf.getvalue())
    return len(colored_reader.pages), count


SPLIT_THEMES = [
    {
        'key': 'multicolor',
        'sub_dir': '多元配色版',
        'final_dir': '定稿打印版/多元配色修订版',
        'pkg_sub': '01_多元配色版',
        'suffix': '多元配色版',
        'footerColor': '#576d7e',
        'palette': [
            ['海蓝', '#205775', '#edf5fa', '#b8d5e5'],
            ['松绿', '#28685b', '#eef7f2', '#b9d9cb'],
            ['青碧', '#166777', '#eef8fa', '#b3dce2'],
            ['紫灰', '#65518a', '#f5f1fa', '#d4c8e7'],
            ['靛蓝', '#3d5d91', '#f0f4fb', '#c1cfe5'],
            ['陶红', '#99503c', '#fcf3ef', '#e6c5b8'],
            ['深青', '#246b69', '#eef8f6', '#badbd6'],
            ['棕金', '#886222', '#faf6ec', '#e2d1ad'],
            ['绛紫', '#783852', '#faf0f4', '#deb8c8'],
        ],
        'mixedColors': [
            {'accent': '#1d4e68', 'wash': '#f0f5f9', 'line': '#b4d1e3'},
            {'accent': '#23594b', 'wash': '#eef6f2', 'line': '#b6d7c9'},
            {'accent': '#82481e', 'wash': '#faf4ee', 'line': '#e6cbb7'},
            {'accent': '#533c77', 'wash': '#f5f1fa', 'line': '#cfc1e4'},
            {'accent': '#1c5e63', 'wash': '#edf7f6', 'line': '#b0d9d6'},
            {'accent': '#72501a', 'wash': '#faf6eb', 'line': '#e3d2ab'},
            {'accent': '#783852', 'wash': '#faf0f4', 'line': '#deb8c8'},
            {'accent': '#2b4c7e', 'wash': '#f0f4fa', 'line': '#b8c9e4'},
            {'accent': '#3b593f', 'wash': '#eff6f0', 'line': '#bdd4c0'},
        ],
        'extraCss': """
          .cover .kicker { color: #287c7d; }
          .cover h1 { color: #205775; border-left-color: #c38742; background: linear-gradient(90deg, #edf6f8 0%, #ffffff 85%); }
          .toc h2 { color: #205775; border-bottom-color: #b8d5e5; }
          blockquote.theory { border-left-color: var(--accent); background: var(--wash); }
          blockquote.practice { background: #faf5eb; border-left-color: #96621f; }
          blockquote.answer { background: #f1f8f3; border-left-color: #386f4a; }
          tbody tr:nth-child(odd) td { background: #fffaf3; }
        """,
    },
    {
        'key': 'grayscale',
        'sub_dir': '黑白灰单点朱砂',
        'final_dir': '定稿打印版/配色方案7_黑白灰单点朱砂',
        'pkg_sub': '02_黑白灰单点朱砂版',
        'suffix': '黑白灰单点朱砂版',
        'footerColor': '#4b5563',
        'palette': [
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
        'mixedColors': [
            {'accent': '#1f2428', 'wash': '#f3f4f6', 'line': '#cbd5e1'},
            {'accent': '#374151', 'wash': '#f5f6f8', 'line': '#d1d5db'},
            {'accent': '#4b5563', 'wash': '#f8fafc', 'line': '#d8dee6'},
        ],
        'extraCss': """
          .cover h1 { background: linear-gradient(100deg, #f3f4f6 0%, #fff 100%); border-left-color: #1f2428; }
          blockquote.theory { border-left-color: #374151; background: #f3f4f6; }
          blockquote.practice { background: #f8fafc; border-left-color: #1f2428; }
          blockquote.answer { background: #f3f4f6; border-left-color: #4b5563; }
          blockquote.warning { border-left-color: #9e2b25; border-color: #e9c6c4; background: #fdf5f5; }
          blockquote.warning .callout-label { color: #9e2b25; border-bottom-color: #e9c6c4; }
        """,
    },
]


def main():
    q_md, a_md = split_markdown()
    q_count = len(re.findall(r'class="question-start"', q_md.read_text(encoding='utf-8')))
    configs = [
        {
            'mdPath': str(q_md),
            'outHtml': str(OUT_DIR / '英语认知句法练习全书（纯习题版）.html'),
            'outPdf': str(OUT_DIR / '英语认知句法练习全书（纯习题版）.pdf'),
            'title': '英语认知句法练习全书（纯习题版）',
            'kicker': 'ENGLISH · COGNITIVE SYNTAX WORKBOOK',
            'sub': '模型训练 · 专项进阶 · 全书纯习题作答本',
            'meta': f'共 10 篇 · {q_count} 道独立练习 · 配套《独立答案解析册》',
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
            'meta': '共 10 篇 · 1:1 镜面对照《纯习题版》',
            'withWorksheet': False,
            'pageMap': {},
        },
    ]

    cfg_file = TMP / 'configs.json'
    cfg_file.write_text(json.dumps(configs, ensure_ascii=False, indent=2), encoding='utf-8')
    subprocess.run([NODE_BIN, str(ROOT / 'scripts/render_practice_split.cjs'), str(cfg_file)], check=True)

    # Pass 2: fill real page numbers
    for c in configs:
        c['pageMap'] = extract_page_map(Path(c['outPdf']), Path(c['outHtml']))
    cfg_file.write_text(json.dumps(configs, ensure_ascii=False, indent=2), encoding='utf-8')
    subprocess.run([NODE_BIN, str(ROOT / 'scripts/render_practice_split.cjs'), str(cfg_file)], check=True)

    # Inject bookmarks & report on base PDFs
    for c in configs:
        pages, bms = inject_bookmarks(Path(c['outPdf']), Path(c['outHtml']))
        print(f"Finalized base {Path(c['outPdf']).name}: {pages} pages, {bms} bookmarks")

    # Pass 3: generate multi-color & grayscale print editions
    scheme_jobs = []
    for theme in SPLIT_THEMES:
        for c in configs:
            fname = Path(c['outPdf']).name
            hname = Path(c['outHtml']).name
            scheme_jobs.append({
                'srcHtml': c['outHtml'],
                'basePdf': c['outPdf'],
                'outHtml': str(OUT_DIR / theme['sub_dir'] / hname),
                'outPdf': str(OUT_DIR / theme['sub_dir'] / fname),
                'finalPdf': str(ROOT / theme['final_dir'] / fname),
                'finalHtml': str(ROOT / theme['final_dir'] / hname),
                'pkgSub': theme['pkg_sub'],
                'suffix': theme['suffix'],
                'title': c['title'],
                'footerColor': theme['footerColor'],
                'palette': theme['palette'],
                'mixedColors': theme['mixedColors'],
                'extraCss': theme['extraCss'],
            })

    scheme_file = TMP / 'scheme_jobs.json'
    scheme_file.write_text(json.dumps(scheme_jobs, ensure_ascii=False, indent=2), encoding='utf-8')
    subprocess.run([NODE_BIN, str(ROOT / 'scripts/render_practice_split.cjs'), '--schemes', str(scheme_file)], check=True)

    for job in scheme_jobs:
        pages, bms = copy_bookmarks(Path(job['basePdf']), Path(job['outPdf']))
        Path(job['finalPdf']).parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(job['outPdf'], job['finalPdf'])
        shutil.copy2(job['outHtml'], job['finalHtml'])
        print(f"Finalized {job['suffix']} {Path(job['outPdf']).name}: {pages} pages, {bms} bookmarks")

    # Sync to final print package (only if present) and ~/Documents/英语教材/
    pkg_root = ROOT / '英语认知句法_最终打印包_2026-10-15'
    doc_pkg_root = Path.home() / 'Documents/英语教材/全套打印包'
    doc_root = Path.home() / 'Documents/英语教材'
    pkg_targets = []
    if pkg_root.exists():
        pkg_targets.append(pkg_root / '09_题解分离版（纯习题+独立答案）')
    if doc_pkg_root.exists():
        pkg_targets.append(doc_pkg_root / '09_题解分离版（纯习题+独立答案）')

    for dst in pkg_targets:
        dst.mkdir(parents=True, exist_ok=True)
        for c in configs:
            shutil.copy2(c['outPdf'], dst / Path(c['outPdf']).name)
        for job in scheme_jobs:
            sub = dst / job['pkgSub']
            sub.mkdir(parents=True, exist_ok=True)
            base_stem = Path(job['outPdf']).stem.replace('（纯习题版）', f'（纯习题版·{job["suffix"]}）').replace('（独立答案解析册）', f'（独立答案解析册·{job["suffix"]}）')
            shutil.copy2(job['outPdf'], sub / f'{base_stem}.pdf')

    if doc_root.exists():
        for c in configs:
            shutil.copy2(c['outPdf'], doc_root / Path(c['outPdf']).name)


if __name__ == '__main__':
    main()
