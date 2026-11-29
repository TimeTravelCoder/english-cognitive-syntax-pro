#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$ROOT_DIR"

NODE_BIN="$HOME/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/bin/node"
if [ ! -f "$NODE_BIN" ]; then
    NODE_BIN="$(which node)"
fi

PY_BIN="$HOME/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/bin/python3"
if [ ! -f "$PY_BIN" ]; then
    PY_BIN="$(which python3)"
fi

echo "=== 1. 初次渲染练习全书 ==="
"$NODE_BIN" scripts/render_practice_html.cjs

echo "=== 2. 初次渲染理论全书 ==="
"$NODE_BIN" scripts/render_theory_html.cjs

echo "=== 3. 提取 PDF 真实起始页码 ==="
"$PY_BIN" scripts/check_pdf.py

echo "=== 4. 回填目录精确页码 ==="
"$NODE_BIN" scripts/sync_final_toc.cjs

echo "=== 5. 注入全量多级 PDF 书签 ==="
"$PY_BIN" scripts/bookmark_pdfs.py

echo "=== 6. 生成多元配色修订版 ==="
"$NODE_BIN" "定稿打印版/多元配色修订版/colorize.cjs"

echo "=== 7. 生成三大印刷配色方案 ==="
"$NODE_BIN" scripts/generate_all_schemes.cjs

echo "=== 8. 恢复配色方案书签、校验页面文字并同步最终打印包 ==="
"$PY_BIN" "scripts/恢复全部方案书签.py"

echo "=== 9. 执行工程规范核验 ==="
"$PY_BIN" "scripts/核验精简项目.py"

echo "=== 10. 执行 PDF 终审质量审计 ==="
"$PY_BIN" scripts/final_pdf_audit.py

echo "=== 11. 生成题解分离版（基础版 / 多元配色版 / 黑白灰单点朱砂版）==="
"$PY_BIN" scripts/build_split_practice.py

echo "=== 12. 生成在线无纸化交互作答版 HTML ==="
"$PY_BIN" scripts/build_interactive_html.py

echo "=== 13. 同步直达版 HTML 与 PDF 至项目根目录 ==="
cp -f "定稿打印版/多元配色修订版/英语认知句法理论全书（排版版）.html" "英语认知句法理论全书（排版版）.html"
cp -f "定稿打印版/多元配色修订版/英语认知句法理论全书（排版版）.pdf" "英语认知句法理论全书（排版版）.pdf"
cp -f "定稿打印版/多元配色修订版/英语认知句法练习全书（排版版）.html" "英语认知句法练习全书（排版版）.html"
cp -f "定稿打印版/多元配色修订版/英语认知句法练习全书（排版版）.pdf" "英语认知句法练习全书（排版版）.pdf"
cp -f "定稿打印版/多元配色修订版/英语认知句法练习全书（纯习题版）.html" "英语认知句法练习全书（纯习题版）.html"
cp -f "定稿打印版/多元配色修订版/英语认知句法练习全书（纯习题版）.pdf" "英语认知句法练习全书（纯习题版）.pdf"
cp -f "定稿打印版/多元配色修订版/英语认知句法练习全书（独立答案解析册）.html" "英语认知句法练习全书（独立答案解析册）.html"
cp -f "定稿打印版/多元配色修订版/英语认知句法练习全书（独立答案解析册）.pdf" "英语认知句法练习全书（独立答案解析册）.pdf"
cp -f "排版成品/英语认知句法练习全书（在线无纸化交互版）.html" "英语认知句法练习全书（在线无纸化交互版）.html"

echo "=== 重建两册（含分册、交互版与根目录交付物）完成！全部指标 100% 通过 ==="
