from pathlib import Path
from io import BytesIO
import re
from pypdf import PdfReader, PdfWriter

root = Path(__file__).resolve().parent.parent

schemes = [
    '定稿打印版/多元配色修订版',
    '定稿打印版/配色方案1_莫兰迪学术多色',
    '定稿打印版/配色方案2_东方四时矿物多色',
    '定稿打印版/配色方案3_科技极简双色对位',
    '定稿打印版/配色方案4_牛津典藏双色',
    '定稿打印版/配色方案5_句法构成三原色',
    '定稿打印版/配色方案6_博物志自然色谱',
    '定稿打印版/配色方案7_黑白灰单点朱砂',
]

# Preload source outlines and page counts once
sources = {}
for kind in ('理论', '练习'):
    name = f'英语认知句法{kind}全书（排版版）.pdf'
    reader = PdfReader(BytesIO((root / '排版成品' / name).read_bytes()))
    def serialize_outline(nodes):
        items = []
        for node in nodes:
            if isinstance(node, list):
                items.append(serialize_outline(node))
            else:
                items.append((node.title, reader.get_destination_page_number(node)))
        return items
    sample_pages = sorted({0, len(reader.pages) // 2, len(reader.pages) - 1})
    sample_texts = {
        idx: re.sub(r'\s+', '', reader.pages[idx].extract_text() or '')
        for idx in sample_pages
    }
    sources[kind] = {
        'name': name,
        'pages': len(reader.pages),
        'outline': serialize_outline(reader.outline),
        'sample_texts': sample_texts,
    }

for folder in schemes:
    print(f'=== Restoring bookmarks in: {folder} ===', flush=True)
    for kind in ('理论', '练习'):
        info = sources[kind]
        destination = root / folder / info['name']
        colored = PdfReader(BytesIO(destination.read_bytes()))
        assert len(colored.pages) == info['pages'], (
            f"{folder} {kind}: 页数不一致 ({info['pages']} vs {len(colored.pages)})"
        )
        for idx, expected_text in info['sample_texts'].items():
            actual_text = re.sub(r'\s+', '', colored.pages[idx].extract_text() or '')
            assert actual_text == expected_text, f'{folder} {kind}: 第{idx + 1}页抽检文字不一致'

        writer = PdfWriter()
        writer.clone_document_from_reader(colored)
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

        count = copy_serialized(info['outline'])
        writer.page_mode = '/UseOutlines'
        buffer = BytesIO()
        writer.write(buffer)
        destination.write_bytes(buffer.getvalue())
        print(f'  {kind}: 页数与文字抽检完全一致，恢复 {count} 条层级大纲书签', flush=True)

# Sync all 10 final PDFs and interactive HTML into 英语认知句法_最终打印包_2026-10-15
import shutil
pkg = root / '英语认知句法_最终打印包_2026-10-15'
if pkg.exists():
    sync_pairs = [
        ('排版成品', '00_排版成品（基础版）', '基础版'),
        ('定稿打印版/多元配色修订版', '01_多元配色修订版', '多元配色修订版'),
        ('定稿打印版/配色方案1_莫兰迪学术多色', '02_配色方案1_莫兰迪学术多色', '配色方案1_莫兰迪学术多色'),
        ('定稿打印版/配色方案2_东方四时矿物多色', '03_配色方案2_东方四时矿物多色', '配色方案2_东方四时矿物多色'),
        ('定稿打印版/配色方案3_科技极简双色对位', '04_配色方案3_科技极简双色对位', '配色方案3_科技极简双色对位'),
        ('定稿打印版/配色方案4_牛津典藏双色', '05_配色方案4_牛津典藏双色', '配色方案4_牛津典藏双色'),
        ('定稿打印版/配色方案5_句法构成三原色', '06_配色方案5_句法构成三原色', '配色方案5_句法构成三原色'),
        ('定稿打印版/配色方案6_博物志自然色谱', '07_配色方案6_博物志自然色谱', '配色方案6_博物志自然色谱'),
        ('定稿打印版/配色方案7_黑白灰单点朱砂', '08_配色方案7_黑白灰单点朱砂', '配色方案7_黑白灰单点朱砂'),
    ]
    # Fail before copying if a render is missing; also support recreating a
    # removed destination subdirectory during a normal rebuild.
    for src_dir, _, _ in sync_pairs:
        for kind in ('理论', '练习'):
            source_pdf = root / src_dir / f'英语认知句法{kind}全书（排版版）.pdf'
            if not source_pdf.is_file():
                raise FileNotFoundError(f'最终打印包同步缺少源 PDF: {source_pdf}')
    for src_dir, dst_dir, suffix in sync_pairs:
        (pkg / dst_dir).mkdir(parents=True, exist_ok=True)
        for kind in ('理论', '练习'):
            s_file = root / src_dir / f'英语认知句法{kind}全书（排版版）.pdf'
            d_file = pkg / dst_dir / f'英语认知句法{kind}全书（{suffix}）.pdf'
            shutil.copy2(s_file, d_file)
            if s_file.read_bytes() != d_file.read_bytes():
                raise RuntimeError(f'最终打印包同步后内容不一致: {d_file}')
    ihtml_src = root / '排版成品' / '英语认知句法练习全书（在线无纸化交互版）.html'
    ihtml_dst = pkg / '英语认知句法练习全书（在线无纸化交互版）.html'
    if ihtml_src.exists():
        ihtml_txt = ihtml_src.read_text(encoding='utf-8').replace(
            'href="英语认知句法理论全书（排版版）.html',
            'href="../排版成品/英语认知句法理论全书（排版版）.html',
        )
        ihtml_dst.write_text(ihtml_txt, encoding='utf-8')
    print('Synced all 10 PDFs and interactive HTML to 英语认知句法_最终打印包_2026-10-15.', flush=True)

print('All color schemes bookmark restoration complete.', flush=True)
