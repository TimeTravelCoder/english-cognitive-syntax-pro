$ErrorActionPreference = 'Stop'
$taskNode = if (Test-Path "$HOME/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/bin/node") { "$HOME/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/bin/node" } elseif (Get-Command node -ErrorAction SilentlyContinue) { (Get-Command node).Source } else { 'C:/Users/Ming/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/bin/node.exe' }
$taskPython = if (Test-Path "$HOME/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/bin/python3") { "$HOME/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/bin/python3" } elseif (Get-Command python3 -ErrorAction SilentlyContinue) { (Get-Command python3).Source } else { 'C:/Users/Ming/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe' }
$env:PYTHONIOENCODING = 'utf-8'
Push-Location -LiteralPath $PSScriptRoot
try {
    & $taskNode 'scripts/render_practice_html.cjs'
    if ($LASTEXITCODE -ne 0) { throw '练习HTML/PDF初次渲染失败' }
    & $taskNode 'scripts/render_theory_html.cjs'
    if ($LASTEXITCODE -ne 0) { throw '理论HTML/PDF初次渲染失败' }
    & $taskPython -u -X utf8 'scripts/check_pdf.py'
    if ($LASTEXITCODE -ne 0) { throw '页码检查失败' }
    & $taskNode 'scripts/sync_final_toc.cjs'
    if ($LASTEXITCODE -ne 0) { throw '目录同步失败' }
    & $taskPython -u -X utf8 'scripts/bookmark_pdfs.py'
    if ($LASTEXITCODE -ne 0) { throw '书签恢复失败' }
    & $taskNode '定稿打印版/多元配色修订版/colorize.cjs'
    if ($LASTEXITCODE -ne 0) { throw '多元配色修订版生成失败' }
    & $taskNode 'scripts/generate_all_schemes.cjs'
    if ($LASTEXITCODE -ne 0) { throw '三大配色生成失败' }
    & $taskPython -u -X utf8 'scripts/恢复全部方案书签.py'
    if ($LASTEXITCODE -ne 0) { throw '配色文字核对、书签恢复或最终打印包同步失败' }
    & $taskPython -u -X utf8 'scripts/核验精简项目.py'
    if ($LASTEXITCODE -ne 0) { throw '项目核验失败' }
    & $taskPython -u -X utf8 'scripts/final_pdf_audit.py'
    if ($LASTEXITCODE -ne 0) { throw 'PDF终审失败' }
    & $taskPython -u -X utf8 'scripts/build_split_practice.py'
    if ($LASTEXITCODE -ne 0) { throw '题解分离版生成失败' }
    & $taskPython -u -X utf8 'scripts/build_interactive_html.py'
    if ($LASTEXITCODE -ne 0) { throw '在线交互版生成失败' }
} finally { Pop-Location }
