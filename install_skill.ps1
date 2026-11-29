# 英语认知句法 Skill 跨平台一键安装与豆包 ZIP 打包脚本 (Windows PowerShell)
param(
    [switch]$All,
    [switch]$WorkBuddy,
    [switch]$Antigravity,
    [switch]$Claude,
    [switch]$Codex,
    [switch]$Cursor,
    [switch]$Trae,
    [switch]$Zip,
    [string]$ZipOutDir = ""
)

$ErrorActionPreference = "Stop"
$RepoRoot = Split-Path -Parent $MyInvocation.MyCommand.Path
$SkillName = "english-cognitive-syntax"
$SkillSrc = Join-Path $RepoRoot ".agents\skills\$SkillName"

if (-not (Test-Path (Join-Path $SkillSrc "SKILL.md"))) {
    Write-Error "未找到 $SkillSrc\SKILL.md"
    exit 1
}

function Install-SkillToDir([string]$Label, [string]$TargetBase) {
    New-Item -ItemType Directory -Force -Path $TargetBase | Out-Null
    $Dest = Join-Path $TargetBase $SkillName
    if (Test-Path $Dest) { Remove-Item -Recurse -Force $Dest }
    Copy-Item -Recurse -Force $SkillSrc $Dest
    $PyCache = Join-Path $Dest "scripts\__pycache__"
    if (Test-Path $PyCache) { Remove-Item -Recurse -Force $PyCache }
    Write-Host "✅ [$Label] 已安装至: $Dest" -ForegroundColor Green
}

function Build-SkillZip([string]$OutDir) {
    if ([string]::IsNullOrWhiteSpace($OutDir)) {
        $OutDir = Join-Path $RepoRoot "dist"
    }
    New-Item -ItemType Directory -Force -Path $OutDir | Out-Null
    $ZipPath = Join-Path $OutDir "$SkillName.zip"
    if (Test-Path $ZipPath) { Remove-Item -Force $ZipPath }

    Add-Type -AssemblyName System.IO.Compression
    Add-Type -AssemblyName System.IO.Compression.FileSystem
    $Archive = [System.IO.Compression.ZipFile]::Open($ZipPath, [System.IO.Compression.ZipArchiveMode]::Create, [System.Text.Encoding]::UTF8)
    try {
        Get-ChildItem -Path $SkillSrc -Recurse -File | Sort-Object FullName | ForEach-Object {
            if ($_.Name -ne ".DS_Store" -and $_.FullName -notmatch "__pycache__" -and $_.Extension -notin @(".pyc", ".pyo")) {
                $RelPath = $_.FullName.Substring($SkillSrc.Length + 1).Replace('\', '/')
                $EntryName = "$SkillName/$RelPath"
                [System.IO.Compression.ZipFileExtensions]::CreateEntryFromFile($Archive, $_.FullName, $EntryName) | Out-Null
            }
        }
    } finally {
        $Archive.Dispose()
    }
    Write-Host "✅ [豆包 / Claude / 通用上传包] 已生成纯净 UTF-8 技能压缩包: $ZipPath" -ForegroundColor Cyan
}

$ExplicitMode = $All -or $WorkBuddy -or $Antigravity -or $Claude -or $Codex -or $Cursor -or $Trae -or $Zip

if (-not $ExplicitMode) {
    $InstalledAny = $false
    if (Test-Path "$HOME\.workbuddy")     { Install-SkillToDir "WorkBuddy" "$HOME\.workbuddy\skills"; $InstalledAny = $true }
    if (Test-Path "$HOME\.gemini\config") { Install-SkillToDir "Antigravity" "$HOME\.gemini\config\skills"; $InstalledAny = $true }
    if (Test-Path "$HOME\.claude")        { Install-SkillToDir "Claude Code" "$HOME\.claude\skills"; $InstalledAny = $true }
    if (Test-Path "$HOME\.codex")         { Install-SkillToDir "OpenAI Codex" "$HOME\.codex\skills"; $InstalledAny = $true }
    if (Test-Path "$HOME\.cursor")        { Install-SkillToDir "Cursor" "$HOME\.cursor\skills"; $InstalledAny = $true }
    if (Test-Path "$HOME\.trae")          { Install-SkillToDir "Trae" "$HOME\.trae\skills"; $InstalledAny = $true }
    if (-not $InstalledAny) {
        Install-SkillToDir "WorkBuddy" "$HOME\.workbuddy\skills"
        Install-SkillToDir "Antigravity" "$HOME\.gemini\config\skills"
    }
    Build-SkillZip $ZipOutDir
    exit 0
}

if ($All) {
    Install-SkillToDir "WorkBuddy" "$HOME\.workbuddy\skills"
    Install-SkillToDir "Antigravity" "$HOME\.gemini\config\skills"
    Install-SkillToDir "Claude Code" "$HOME\.claude\skills"
    Install-SkillToDir "OpenAI Codex" "$HOME\.codex\skills"
    Install-SkillToDir "Cursor" "$HOME\.cursor\skills"
    Install-SkillToDir "Trae" "$HOME\.trae\skills"
    Build-SkillZip $ZipOutDir
    exit 0
}

if ($WorkBuddy)   { Install-SkillToDir "WorkBuddy" "$HOME\.workbuddy\skills" }
if ($Antigravity) { Install-SkillToDir "Antigravity" "$HOME\.gemini\config\skills" }
if ($Claude)      { Install-SkillToDir "Claude Code" "$HOME\.claude\skills" }
if ($Codex)       { Install-SkillToDir "OpenAI Codex" "$HOME\.codex\skills" }
if ($Cursor)      { Install-SkillToDir "Cursor" "$HOME\.cursor\skills" }
if ($Trae)        { Install-SkillToDir "Trae" "$HOME\.trae\skills" }
if ($Zip)         { Build-SkillZip $ZipOutDir }
