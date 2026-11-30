# -*- coding: utf-8 -*-
from pathlib import Path
from pypdf import PdfReader
import re, json, unicodedata

root = Path(__file__).resolve().parent.parent
out = root / '排版成品'
result = {}

for kind in ['理论', '练习']:
    p = out / f'英语认知句法{kind}全书（排版版）.pdf'
    if not p.exists():
        continue
    r = PdfReader(p)
    texts = [unicodedata.normalize('NFKC', page.extract_text() or '') for page in r.pages]
    mapping = {}
    blanks = []
    for i, t in enumerate(texts):
        if i > 1:
            m = re.match(r'\s*第\s*(\d+)\s*篇\s*[：:]', t)
            if m:
                mapping[m.group(1)] = i + 1
        if len(t.strip()) < 30:
            blanks.append(i + 1)

    # Also locate every H2 heading (## X.Y ... or ## 附录X：...) for the expanded 2-level TOC
    src = (root / f'【合集】英语认知句法{kind}全书.md').read_text(encoding='utf-8')
    h2_re = re.compile(r'^## (?:(\d+\.\d+) (.+)|附录([一二三四五六七八九])[：:](.+))$', re.M)
    cn_num = {'一': '1', '二': '2', '三': '3', '四': '4', '五': '5', '六': '6', '七': '7', '八': '8', '九': '9'}
    last_page = 0
    for m in h2_re.finditer(src):
        if m.group(1):
            number = m.group(1)
            title_snippet = m.group(2).strip()[:8]
            part = number.split('.')[0]
            key = 's-' + number.replace('.', '-')
        else:
            app_idx = cn_num[m.group(3)]
            number = f'附录{m.group(3)}'
            title_snippet = m.group(4).strip()[:8]
            part = '11' if '11' in mapping else ('10' if '10' in mapping else '9')
            key = f's-app-{app_idx}'
        if part not in mapping:
            continue
        chap_start = int(mapping[part]) - 1
        lower = max(chap_start, last_page)
        upper = int(mapping[str(int(part) + 1)]) - 1 if str(int(part) + 1) in mapping else len(texts)
        found = None
        if m.group(1):
            p1 = re.compile(r'(?m)^\s*' + re.escape(number) + r'(?!\.\d)\s')
            for idx in range(lower, upper):
                if p1.search(texts[idx]):
                    found = idx
                    break
            if found is None:
                p2 = re.compile(r'(?<![\d\.第见（\(])\b' + re.escape(number) + r'(?!\.\d|\s*节)\s')
                for idx in range(lower, upper):
                    if p2.search(texts[idx]):
                        found = idx
                        break
        else:
            p_app = re.compile(r'(?m)^\s*' + re.escape(number) + r'\s*[：:]')
            for idx in range(lower, upper):
                if p_app.search(texts[idx]):
                    found = idx
                    break
            if found is None:
                for idx in range(lower, upper):
                    if number in texts[idx] and title_snippet in texts[idx]:
                        found = idx
                        break
        if found is None and title_snippet:
            for idx in range(chap_start, upper):
                if title_snippet in texts[idx]:
                    found = idx
                    break
        if found is not None:
            last_page = found
            mapping[key] = found + 1

    result[kind] = mapping
    chap_only = {k: v for k, v in mapping.items() if k.isdigit()}
    sub_count = sum(1 for k in mapping if k.startswith('s-'))
    print(kind, 'pages', len(r.pages), 'chapters', chap_only, 'h2_pages', sub_count, 'short_pages', blanks)

(out / 'page-map.json').write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding='utf-8')
