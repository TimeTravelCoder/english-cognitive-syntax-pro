#!/usr/bin/env python3
"""Zero-dependency lookup & search CLI for the English Cognitive Syntax skill."""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

SKILL_ROOT = Path(__file__).resolve().parent.parent
REF_DIR = SKILL_ROOT / "references"


def iter_ref_files(include_index: bool = False):
    for p in sorted(REF_DIR.glob("*.md")):
        if not include_index and p.name.startswith("00_"):
            continue
        yield p


def cmd_toc(pattern: str | None = None):
    rx = re.compile(pattern, re.I) if pattern else None
    for p in iter_ref_files():
        lines = p.read_text(encoding="utf-8").splitlines()
        matched_headings = []
        for idx, line in enumerate(lines, 1):
            if re.match(r"^#{1,4}\s+", line):
                if rx is None or rx.search(line):
                    matched_headings.append((idx, line))
        if matched_headings:
            print(f"\n=== {p.name} ===")
            for idx, h in matched_headings:
                print(f"  L{idx:<4d} {h}")


def cmd_section(sec_id: str):
    sec_clean = sec_id.strip()
    # Match e.g. "2.4", "4.2.2", "附七", "附录九", "附一.3"
    escaped = re.escape(sec_clean)
    heading_rx = re.compile(rf"^(#{{1,4}})\s+(?:第\s*)?{escaped}(?:\b|[：:\s.、]|$)", re.I)

    found = False
    for p in iter_ref_files():
        lines = p.read_text(encoding="utf-8").splitlines()
        i = 0
        while i < len(lines):
            m = heading_rx.match(lines[i])
            if m:
                found = True
                level = len(m.group(1))
                start = i
                i += 1
                while i < len(lines):
                    m_next = re.match(r"^(#{1,4})\s+", lines[i])
                    if m_next and len(m_next.group(1)) <= level:
                        break
                    i += 1
                end = i
                print(f"=== {p.name} (L{start + 1}–L{end}) ===")
                print("\n".join(lines[start:end]).strip())
                print()
            else:
                i += 1
    if not found:
        print(f"未找到章节编号 '{sec_clean}'，尝试使用 --toc '{sec_clean}' 或 --search '{sec_clean}' 检索。", file=sys.stderr)
        sys.exit(1)


def cmd_word(word: str):
    w = word.strip()
    # Search Part 10 toolboxes first, then core theory tables
    rx_code = re.compile(rf"`[^`]*\b{re.escape(w)}\b[^`]*`", re.I)
    rx_bold = re.compile(rf"\*\*[^*]*\b{re.escape(w)}\b[^*]*\*\*", re.I)

    hits = []
    for p in sorted(REF_DIR.glob("*.md")):
        if p.name.startswith("00_"):
            continue
        lines = p.read_text(encoding="utf-8").splitlines()
        cur_h = ""
        for idx, line in enumerate(lines, 1):
            if re.match(r"^#{1,4}\s+", line):
                cur_h = line.strip()
            elif rx_code.search(line) or rx_bold.search(line):
                priority = 0 if p.name.startswith("10") else 1
                hits.append((priority, p.name, idx, cur_h, line.strip()))

    if not hits:
        print(f"未在词条库或核心标注中匹配到 '{w}'，请尝试 --search '{w}'。")
        return

    hits.sort(key=lambda x: (x[0], x[1], x[2]))
    shown = 0
    last_group = None
    for _, fname, idx, cur_h, text in hits:
        if shown >= 35:
            print(f"\n... 共匹配 {len(hits)} 处（已展示前 35 处最相关条目）。")
            break
        group = (fname, cur_h)
        if group != last_group:
            print(f"\n[{fname}] {cur_h}")
            last_group = group
        print(f"  L{idx}: {text}")
        shown += 1


def cmd_search(query: str, max_results: int = 25):
    terms = [t for t in re.split(r"\s+", query.strip()) if t]
    if not terms:
        return
    rxs = [re.compile(re.escape(t), re.I) for t in terms]

    heading_hits = []
    body_hits = []
    for p in iter_ref_files():
        lines = p.read_text(encoding="utf-8").splitlines()
        cur_h = ""
        for idx, line in enumerate(lines, 1):
            if re.match(r"^#{1,4}\s+", line):
                cur_h = line.strip()
                if all(r.search(line) for r in rxs):
                    heading_hits.append((p.name, idx, cur_h))
            else:
                if all(r.search(line) for r in rxs):
                    body_hits.append((p.name, idx, cur_h, line.strip()))

    if heading_hits:
        print("=== 标题精准命中 ===")
        for fname, idx, h in heading_hits[:max_results]:
            print(f"  {fname}:L{idx} -> {h}")

    if body_hits:
        print("\n=== 正文与表格命中 ===")
        for fname, idx, cur_h, snippet in body_hits[:max_results]:
            preview = snippet if len(snippet) <= 140 else snippet[:137] + "..."
            print(f"  {fname}:L{idx} ({cur_h})")
            print(f"    {preview}")

    if not heading_hits and not body_hits:
        print(f"未检索到包含 '{query}' 的内容。")


def main():
    parser = argparse.ArgumentParser(description="英语认知句法理论与工具箱极速检索工具")
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--toc", nargs="?", const="", metavar="FILTER", help="列出章节目录树（可选过滤词）")
    group.add_argument("--section", "-s", metavar="ID", help="按章节号提取完整内容（如 2.4、4.2.2、附七、附录九）")
    group.add_argument("--word", "-w", metavar="WORD", help="在附录功能词表/动词配价表/正文中检索英文词条（如 explain、while、despite）")
    group.add_argument("--search", "-q", metavar="QUERY", help="全文多关键词检索（支持空格分隔多词，如 '独立主格 伴随'）")
    parser.add_argument("--limit", type=int, default=25, help="最大返回条数（默认 25）")

    args = parser.parse_args()
    if args.toc is not None:
        cmd_toc(args.toc if args.toc else None)
    elif args.section:
        cmd_section(args.section)
    elif args.word:
        cmd_word(args.word)
    elif args.search:
        cmd_search(args.search, max_results=args.limit)


if __name__ == "__main__":
    main()
