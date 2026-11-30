#!/usr/bin/env python3
"""Multi-format exam paper & document sentence extractor + Cognitive Syntax complexity radar.

Supports: .txt, .md, .docx (zero-dependency stdlib), .doc/.rtf (macOS textutil), .html, and .pdf
(auto-detects pypdf/pymupdf/pdfplumber/pdftotext; prompts native multimodal read_file fallback for scanned PDFs).
"""

from __future__ import annotations

import argparse
import html
import re
import shutil
import subprocess
import sys
import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path

ABBREV_RX = re.compile(
    r"\b(?:Mr|Mrs|Ms|Dr|Prof|Sr|Jr|St|Mt|Fig|Eq|No|Vol|pp|et al|etc|vs|e\.g|i\.e|U\.S|U\.K)\.$",
    re.I,
)

PREPOSITIONS = {
    "of", "in", "for", "on", "with", "at", "by", "from", "into", "about",
    "across", "after", "against", "amid", "among", "around", "before", "behind",
    "below", "beneath", "beside", "besides", "between", "beyond", "despite",
    "during", "except", "inside", "near", "outside", "over", "through",
    "throughout", "toward", "towards", "under", "underneath", "unlike", "until",
    "upon", "via", "within", "without",
}

CLAUSE_TRIGGERS = {
    "which", "that", "who", "whom", "whose", "where", "when", "why", "whether",
    "what", "whatever", "whoever", "whichever", "however", "although", "though",
    "while", "whereas", "unless", "until", "because", "since", "once", "if",
    "provided", "providing", "supposing", "given", "considering",
}


def read_text_smart(data: bytes) -> str:
    for enc in ("utf-8-sig", "utf-8", "gb18030", "utf-16", "latin-1"):
        try:
            return data.decode(enc)
        except UnicodeDecodeError:
            continue
    return data.decode("utf-8", errors="replace")


def extract_docx(path: Path) -> str:
    """Extract paragraphs and table cells from .docx using only Python stdlib."""
    ns = {"w": "http://schemas.openxmlformats.org/wordprocessingml/2006/main"}
    blocks: list[str] = []
    with zipfile.ZipFile(path, "r") as zf:
        xml_files = [n for n in zf.namelist() if re.match(r"word/(document|header\d*|footer\d*)\.xml$", n)]
        # Ensure word/document.xml comes first
        xml_files.sort(key=lambda x: (0 if x == "word/document.xml" else 1, x))
        for name in xml_files:
            if name != "word/document.xml":
                continue
            root = ET.fromstring(zf.read(name))
            for p in root.iter(f"{{{ns['w']}}}p"):
                runs = [t.text for t in p.iter(f"{{{ns['w']}}}t") if t.text]
                line = "".join(runs).strip()
                if line:
                    blocks.append(line)
    return "\n\n".join(blocks)


def extract_doc_legacy(path: Path) -> str:
    if shutil.which("textutil"):
        res = subprocess.run(
            ["textutil", "-convert", "txt", "-stdout", str(path)],
            capture_output=True,
            check=False,
        )
        if res.returncode == 0 and res.stdout:
            return read_text_smart(res.stdout)
    if shutil.which("antiword"):
        res = subprocess.run(["antiword", str(path)], capture_output=True, check=False)
        if res.returncode == 0 and res.stdout:
            return read_text_smart(res.stdout)
    raise RuntimeError(
        "当前系统未检测到旧版二进制 .doc 转换器，请将文件另存为 .docx / .pdf / .txt，或直接复制文本发送给 AI。"
    )


def extract_pdf(path: Path) -> str:
    # 1. Try pypdf / PyPDF2
    for mod_name in ("pypdf", "PyPDF2"):
        try:
            mod = __import__(mod_name)
            reader = mod.PdfReader(str(path))
            pages = []
            for idx, page in enumerate(reader.pages, 1):
                txt = (page.extract_text() or "").strip()
                if txt:
                    pages.append(f"[Page {idx}]\n{txt}")
            if pages:
                return "\n\n".join(pages)
        except Exception:
            pass

    # 2. Try PyMuPDF (fitz)
    try:
        import fitz  # type: ignore

        doc = fitz.open(str(path))
        pages = []
        for idx, page in enumerate(doc, 1):
            txt = page.get_text("text").strip()
            if txt:
                pages.append(f"[Page {idx}]\n{txt}")
        if pages:
            return "\n\n".join(pages)
    except Exception:
        pass

    # 3. Try pdfplumber
    try:
        import pdfplumber  # type: ignore

        with pdfplumber.open(str(path)) as pdf:
            pages = []
            for idx, page in enumerate(pdf.pages, 1):
                txt = (page.extract_text() or "").strip()
                if txt:
                    pages.append(f"[Page {idx}]\n{txt}")
            if pages:
                return "\n\n".join(pages)
    except Exception:
        pass

    # 4. Try pdftotext CLI
    if shutil.which("pdftotext"):
        res = subprocess.run(["pdftotext", "-layout", str(path), "-"], capture_output=True, check=False)
        if res.returncode == 0 and res.stdout.strip():
            return read_text_smart(res.stdout)

    # 5. Try macOS native PDFKit via /usr/bin/swift (zero third-party dependencies)
    if sys.platform == "darwin" and shutil.which("swift"):
        swift_code = (
            'import Foundation\nimport PDFKit\n'
            'let url = URL(fileURLWithPath: CommandLine.arguments[1])\n'
            'if let doc = PDFDocument(url: url) {\n'
            '  for i in 0..<doc.pageCount {\n'
            '    if let s = doc.page(at: i)?.string, !s.trimmingCharacters(in: .whitespacesAndNewlines).isEmpty {\n'
            '      print("[Page \\(i+1)]\\n\\(s)\\n")\n'
            '    }\n'
            '  }\n'
            '}\n'
        )
        res = subprocess.run(["swift", "-e", swift_code, str(path)], capture_output=True, check=False)
        if res.returncode == 0 and res.stdout.strip():
            return read_text_smart(res.stdout)

    raise RuntimeError(
        "PDF_NEEDS_VISION_OR_READER: 该 PDF 可能是扫描图片版，或当前环境无本地 PDF 文本层。"
        "请 AI 直接调用内置原生 read_file / 多模态文件读取能力读取该 PDF 并执行认知句法拆解！"
    )


def extract_any_file(path: Path) -> str:
    ext = path.suffix.lower()
    if ext == ".docx":
        return extract_docx(path)
    if ext in (".doc", ".rtf"):
        return extract_doc_legacy(path)
    if ext == ".pdf":
        return extract_pdf(path)
    if ext in (".html", ".htm"):
        raw = read_text_smart(path.read_bytes())
        raw = re.sub(r"<script\b[^>]*>.*?</script>", " ", raw, flags=re.S | re.I)
        raw = re.sub(r"<style\b[^>]*>.*?</style>", " ", raw, flags=re.S | re.I)
        raw = re.sub(r"<[^>]+>", "\n", raw)
        return html.unescape(raw)
    # Default plain text / markdown
    raw = read_text_smart(path.read_bytes())
    if ext in (".md", ".markdown"):
        # Remove fenced code blocks if any, keep prose
        raw = re.sub(r"```.*?```", " ", raw, flags=re.S)
    return raw


def split_english_sentences(text: str) -> list[tuple[str, str]]:
    """Return list of (section_hint, sentence) from mixed Chinese-English exam text."""
    # Join hyphenated line-wraps common in PDFs
    text = re.sub(r"([A-Za-z])-\s*\n\s*([a-z])", r"\1\2", text)

    section_hint = "正文"
    candidates: list[tuple[str, str]] = []

    paragraphs = re.split(r"\n\s*\n|\n(?=[A-D]\s*[.)、]|(?:\d{1,2})\s*[.)、]|Passage\s+\w+|Text\s+\d+|Section\s+\w+|Part\s+\w+|\[Page\s+\d+\])", text)
    for para in paragraphs:
        para_clean = " ".join(line.strip() for line in para.splitlines() if line.strip())
        if not para_clean:
            continue

        m_sec = re.match(r"^(\[Page\s+\d+\]|Passage\s+\w+|Text\s+\d+|Section\s+\w+|Part\s+\w+|阅读理解\s*[A-D]?)\b[:：.\s]*", para_clean, re.I)
        if m_sec:
            section_hint = m_sec.group(1).strip()
            para_clean = para_clean[m_sec.end():].strip()
            if not para_clean:
                continue

        # Split sentence boundaries carefully
        tokens = re.split(r"(?<=[.?!])\s+(?=[A-Z\"'“(])", para_clean)
        buf = ""
        for tok in tokens:
            if buf:
                candidate = f"{buf} {tok}".strip()
            else:
                candidate = tok.strip()
            if ABBREV_RX.search(candidate):
                buf = candidate
                continue
            buf = ""
            candidates.append((section_hint, candidate))
        if buf:
            candidates.append((section_hint, buf))

    results: list[tuple[str, str]] = []
    seen: set[str] = set()
    for sec, sent in candidates:
        # Strip leading question numbers like "21." or "[Page 2]"
        sent = re.sub(r"^\[Page\s+\d+\]\s*", "", sent).strip()
        en_words = re.findall(r"[A-Za-z]+(?:'[A-Za-z]+)?", sent)
        if len(en_words) < 8:
            continue
        # Filter out lines that are predominantly Chinese directions
        cjk_chars = len(re.findall(r"[\u4e00-\u9fff]", sent))
        if cjk_chars > len(en_words) * 1.2:
            continue
        norm = " ".join(en_words).lower()
        if norm in seen:
            continue
        seen.add(norm)
        results.append((sec, sent))
    return results


def analyze_sentence(sent: str) -> tuple[float, int, list[str]]:
    words = re.findall(r"[A-Za-z]+(?:'[A-Za-z]+)?", sent)
    lower_words = [w.lower() for w in words]
    wc = len(words)

    prep_cnt = sum(1 for w in lower_words if w in PREPOSITIONS)
    clause_cnt = sum(1 for w in lower_words if w in CLAUSE_TRIGGERS)
    ing_cnt = sum(1 for w in lower_words if len(w) > 5 and w.endswith("ing"))
    comma_cnt = sent.count(",") + sent.count(";")
    dash_cnt = sent.count("—") + sent.count("--")

    tags: list[str] = []
    if prep_cnt >= 4:
        tags.append(f"介词修饰链×{prep_cnt}")
    if clause_cnt >= 2:
        tags.append(f"多层从句引导×{clause_cnt}")
    elif clause_cnt == 1:
        tags.append("从句复合")
    if ing_cnt >= 2 or re.search(r",\s*[A-Za-z]+(?:ing|ed)\b", sent):
        tags.append("非限定/伴随或独立主格")
    if dash_cnt >= 1 or re.search(r",\s*[^,]{3,45},\s*", sent):
        tags.append("插入语/同位切口")
    if re.search(r"\b(?:more|less|fewer|higher|lower|greater|better|worse|rather)\b.*\bthan\b|\bas\s+\w+\s+as\b", sent, re.I):
        tags.append("比较构式/省略检测")
    if re.search(r"\b(?:not only|never|seldom|hardly|scarcely|little|nor)\b", sent, re.I):
        tags.append("否定辖域/倒装信号")
    if "___" in sent or re.search(r"\(\s*\d+\s*\)", sent):
        tags.append("考题设空句")

    score = wc * 1.0 + prep_cnt * 2.2 + clause_cnt * 4.0 + comma_cnt * 1.8 + dash_cnt * 3.5 + ing_cnt * 1.5
    return round(score, 1), wc, tags


def main():
    parser = argparse.ArgumentParser(description="多格式英语试卷/文档提取与长难句认知复杂度雷达")
    src_group = parser.add_mutually_exclusive_group(required=True)
    src_group.add_argument("--file", "-f", metavar="PATH", help="试卷或文档路径（支持 .pdf/.docx/.doc/.md/.txt/.html）")
    src_group.add_argument("--text", "-t", metavar="TEXT", help="直接传入复制粘贴的英文段落或句子")
    parser.add_argument("--mode", choices=["radar", "all", "raw"], default="radar", help="radar=按复杂度排序提取Top长难句(默认); all=按原文顺序输出全部达标句; raw=输出纯文本全文")
    parser.add_argument("--top", type=int, default=12, help="radar模式下返回的最难长难句数量（默认 12）")
    parser.add_argument("--min-words", type=int, default=18, help="长难句最低英文词数阈值（默认 18）")

    args = parser.parse_args()
    try:
        if args.file:
            p = Path(args.file).expanduser().resolve()
            if not p.exists():
                print(f"错误：文件不存在 -> {p}", file=sys.stderr)
                sys.exit(1)
            raw_text = extract_any_file(p)
            source_title = p.name
        else:
            raw_text = args.text
            source_title = "粘贴文本"
    except RuntimeError as exc:
        print(str(exc), file=sys.stderr)
        sys.exit(2)

    if args.mode == "raw":
        print(raw_text)
        return

    sents = split_english_sentences(raw_text)
    analyzed = []
    for idx, (sec, s) in enumerate(sents, 1):
        score, wc, tags = analyze_sentence(s)
        if wc >= args.min_words:
            analyzed.append((score, idx, sec, wc, tags, s))

    if not analyzed:
        # Lower threshold automatically if input was just 1-2 short sentences
        for idx, (sec, s) in enumerate(sents, 1):
            score, wc, tags = analyze_sentence(s)
            analyzed.append((score, idx, sec, wc, tags, s))

    if args.mode == "radar":
        analyzed.sort(key=lambda x: (-x[0], x[1]))
        selected = analyzed[: args.top]
        print(f"=== 《{source_title}》全卷长难句认知雷达扫描（共检出 {len(analyzed)} 句 ≥{args.min_words} 词，展示 Top {len(selected)}）===\n")
    else:
        selected = analyzed
        print(f"=== 《{source_title}》按原文顺序长难句清单（共 {len(selected)} 句）===\n")

    for rank, (score, orig_idx, sec, wc, tags, s) in enumerate(selected, 1):
        tag_str = " | ".join(tags) if tags else "基础复合主干"
        print(f"[{rank}] 定位:{sec} (原序#{orig_idx}) | 词数:{wc} | 复杂度:{score} | 句法特征: {tag_str}")
        print(f"    {s}\n")


if __name__ == "__main__":
    main()
