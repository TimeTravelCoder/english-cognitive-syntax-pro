#!/usr/bin/env bash
set -euo pipefail

# 英语认知句法 Skill 跨平台一键安装与豆包 ZIP 打包脚本 (macOS / Linux)
REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SKILL_NAME="english-cognitive-syntax"
SKILL_SRC="$REPO_ROOT/.agents/skills/$SKILL_NAME"

if [[ ! -f "$SKILL_SRC/SKILL.md" ]]; then
  echo "错误：未找到 $SKILL_SRC/SKILL.md" >&2
  exit 1
fi

install_to_dir() {
  local label="$1"
  local target_base="$2"
  mkdir -p "$target_base"
  rm -rf "$target_base/$SKILL_NAME"
  cp -R "$SKILL_SRC" "$target_base/$SKILL_NAME"
  rm -rf "$target_base/$SKILL_NAME/scripts/__pycache__"
  find "$target_base/$SKILL_NAME" -name ".DS_Store" -delete 2>/dev/null || true
  echo "✅ [$label] 已安装至: $target_base/$SKILL_NAME"
}

build_zip() {
  local out_dir="${1:-$REPO_ROOT/dist}"
  local zip_path="$out_dir/$SKILL_NAME.zip"
  mkdir -p "$out_dir"
  python3 - "$SKILL_SRC" "$zip_path" "$SKILL_NAME" <<'PY'
import sys, zipfile
from pathlib import Path

src = Path(sys.argv[1])
out_zip = Path(sys.argv[2])
skill_name = sys.argv[3]

with zipfile.ZipFile(out_zip, "w", zipfile.ZIP_DEFLATED) as zf:
    for p in sorted(src.rglob("*")):
        if p.is_dir():
            continue
        if p.name == ".DS_Store" or "__pycache__" in p.parts or p.suffix in (".pyc", ".pyo"):
            continue
        arcname = f"{skill_name}/{p.relative_to(src).as_posix()}"
        zf.write(p, arcname=arcname)
print(f"✅ [豆包 / Claude / 通用上传包] 已生成纯净 UTF-8 技能压缩包: {out_zip}")
PY
}

usage() {
  cat <<EOF
用法: bash ./install_skill.sh [选项]

不带参数默认执行: 自动检测本机已安装的 AI 客户端并同步安装 + 生成豆包上传专用 ZIP 包。

可选参数:
  --all           安装到全部主流本地客户端目录 (WorkBuddy / Antigravity / Claude / Codex / Cursor / Trae / Windsurf) 并打包 ZIP
  --workbuddy     仅安装到 WorkBuddy (~/.workbuddy/skills/)
  --antigravity   仅安装到 Antigravity (~/.gemini/config/skills/)
  --claude        仅安装到 Claude Code (~/.claude/skills/)
  --codex         仅安装到 OpenAI Codex (~/.codex/skills/)
  --cursor        仅安装到 Cursor (~/.cursor/skills/)
  --trae          仅安装到 Trae (~/.trae/skills/)
  --windsurf      仅安装到 Windsurf (~/.codeium/windsurf/skills/)
  --zip [DIR]     仅生成豆包(Doubao) / 云端平台导入专用 english-cognitive-syntax.zip（默认输出到 ./dist/）
  -h, --help      查看帮助
EOF
}

if [[ $# -eq 0 ]]; then
  installed_any=0
  [[ -d "$HOME/.workbuddy" ]]        && { install_to_dir "WorkBuddy" "$HOME/.workbuddy/skills"; installed_any=1; }
  [[ -d "$HOME/.gemini/config" ]]    && { install_to_dir "Antigravity" "$HOME/.gemini/config/skills"; installed_any=1; }
  [[ -d "$HOME/.claude" ]]           && { install_to_dir "Claude Code" "$HOME/.claude/skills"; installed_any=1; }
  [[ -d "$HOME/.codex" ]]            && { install_to_dir "OpenAI Codex" "$HOME/.codex/skills"; installed_any=1; }
  [[ -d "$HOME/.cursor" ]]           && { install_to_dir "Cursor" "$HOME/.cursor/skills"; installed_any=1; }
  [[ -d "$HOME/.trae" ]]             && { install_to_dir "Trae" "$HOME/.trae/skills"; installed_any=1; }
  [[ -d "$HOME/.codeium/windsurf" ]] && { install_to_dir "Windsurf" "$HOME/.codeium/windsurf/skills"; installed_any=1; }
  if [[ $installed_any -eq 0 ]]; then
    install_to_dir "WorkBuddy" "$HOME/.workbuddy/skills"
    install_to_dir "Antigravity" "$HOME/.gemini/config/skills"
  fi
  build_zip
  exit 0
fi

while [[ $# -gt 0 ]]; do
  case "$1" in
    --all)
      install_to_dir "WorkBuddy" "$HOME/.workbuddy/skills"
      install_to_dir "Antigravity" "$HOME/.gemini/config/skills"
      install_to_dir "Claude Code" "$HOME/.claude/skills"
      install_to_dir "OpenAI Codex" "$HOME/.codex/skills"
      install_to_dir "Cursor" "$HOME/.cursor/skills"
      install_to_dir "Trae" "$HOME/.trae/skills"
      install_to_dir "Windsurf" "$HOME/.codeium/windsurf/skills"
      build_zip
      shift
      ;;
    --workbuddy)   install_to_dir "WorkBuddy" "$HOME/.workbuddy/skills"; shift ;;
    --antigravity) install_to_dir "Antigravity" "$HOME/.gemini/config/skills"; shift ;;
    --claude)      install_to_dir "Claude Code" "$HOME/.claude/skills"; shift ;;
    --codex)       install_to_dir "OpenAI Codex" "$HOME/.codex/skills"; shift ;;
    --cursor)      install_to_dir "Cursor" "$HOME/.cursor/skills"; shift ;;
    --trae)        install_to_dir "Trae" "$HOME/.trae/skills"; shift ;;
    --windsurf)    install_to_dir "Windsurf" "$HOME/.codeium/windsurf/skills"; shift ;;
    --zip)
      if [[ $# -ge 2 && "$2" != --* ]]; then
        build_zip "$2"
        shift 2
      else
        build_zip
        shift
      fi
      ;;
    -h|--help)     usage; exit 0 ;;
    *)             echo "未知参数: $1" >&2; usage; exit 1 ;;
  esac
done
