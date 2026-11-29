# 英语认知句法体系 · 全平台通用 AI Skill 分支 (`english-cognitive-syntax`)

> 本分支（`skill`）为 **《英语认知句法理论全书》（10 篇核心理论 + 附录一至九全景工具箱）** 的纯净轻量化 **全平台 AI Skill 专享分支**。全面适配 **WorkBuddy、豆包（Doubao）、Antigravity、Claude Code、OpenAI Codex、Cursor、Trae、Windsurf、扣子（Coze）** 等本地智能体与云端知识库平台。

---

## 一、 快速安装指令大全（任选一种即可）

### 方式 1：零命令行 · 直接复制发给 AI 助手自动安装（最省心）

在 **WorkBuddy、Antigravity、Claude Code、Codex、Cursor、Trae** 等支持终端调用的 AI 聊天框中，直接粘贴下面这段话发送即可：

```text
请帮我从 https://github.com/TimeTravelCoder/english-cognitive-syntax-pro.git 的 skill 分支克隆并安装 english-cognitive-syntax 技能：执行仓库根目录下的 install_skill.sh（Windows 执行 install_skill.ps1），安装完成后验证技能目录中的 SKILL.md 是否就绪。
```

---

### 方式 2：终端一行远程极速安装（无需提前下载整个仓库）

只拉取轻量化的 `skill` 分支（约 900 KB），自动检测本机已装的所有 AI 客户端（WorkBuddy / Antigravity / Claude / Codex / Cursor / Trae）同步安装，并在桌面生成一份供**豆包**导入的 `english-cognitive-syntax.zip`：

#### macOS / Linux 终端一行安装：
```bash
git clone --depth 1 -b skill https://github.com/TimeTravelCoder/english-cognitive-syntax-pro.git /tmp/ecs-skill && bash /tmp/ecs-skill/install_skill.sh && cp /tmp/ecs-skill/dist/english-cognitive-syntax.zip ~/Desktop/ && rm -rf /tmp/ecs-skill
```

#### Windows PowerShell 一行安装：
```powershell
$t="$env:TEMP\ecs-skill"; if(Test-Path $t){Remove-Item -Recurse -Force $t}; git clone --depth 1 -b skill https://github.com/TimeTravelCoder/english-cognitive-syntax-pro.git $t; powershell -ExecutionPolicy Bypass -File "$t\install_skill.ps1" -ZipOutDir "$HOME\Desktop"; Remove-Item -Recurse -Force $t
```

---

### 方式 3：按具体平台单独安装指令

若你已经克隆了本仓库并切换到 `skill` 分支（`git checkout skill`），可按需执行对应平台的专属安装指令：

#### 1. WorkBuddy
```bash
# macOS / Linux（安装至 ~/.workbuddy/skills/english-cognitive-syntax）
bash ./install_skill.sh --workbuddy

# Windows PowerShell（安装至 %USERPROFILE%\.workbuddy\skills\english-cognitive-syntax）
powershell -ExecutionPolicy Bypass -File .\install_skill.ps1 -WorkBuddy
```
> **项目级安装**：若只想在某个特定项目中启用，直接复制到该项目根目录下的 `.workbuddy/skills/english-cognitive-syntax/` 即可。

#### 2. 豆包（Doubao）
- **豆包 PC 桌面客户端（导入 `.zip` 自定义技能包）**：
  1. 生成纯净 UTF-8 压缩包（无 `.DS_Store` 与 `__MACOSX` 干扰）：
     ```bash
     # macOS / Linux（输出至 ./dist/english-cognitive-syntax.zip）
     bash ./install_skill.sh --zip

     # Windows PowerShell
     powershell -ExecutionPolicy Bypass -File .\install_skill.ps1 -Zip
     ```
  2. 打开 **豆包 PC 版** → 左侧进入 **「技能 / 我的技能」** → 点击右上角 **「新建 / 上传技能」** → 拖入 `dist/english-cognitive-syntax.zip` 即可一键完成解析与启用。
- **豆包网页版 / 手机 App 智能体 / 扣子（Coze）**：
  1. 新建智能体，打开 [`SKILL.md`](./.agents/skills/english-cognitive-syntax/SKILL.md) 将正文复制到 **「人设与回复逻辑」**；
  2. 进入智能体 **「知识库」**，将 `.agents/skills/english-cognitive-syntax/references/` 下的 28 个 `.md` 文件批量拖入上传（标准 Markdown 标题层级切片精度最高）。

#### 3. Antigravity (AGY)
```bash
# 全局安装（所有工作区生效：~/.gemini/config/skills/english-cognitive-syntax）
bash ./install_skill.sh --antigravity
```
> 在本仓库 `skill` 分支下打开工作区时，Antigravity 会自动发现 `.agents/skills/english-cognitive-syntax/`，无需额外安装。

#### 4. Claude Code / OpenAI Codex / Cursor / Trae / Windsurf
```bash
# 按需安装到对应全局目录
bash ./install_skill.sh --claude     # ~/.claude/skills/english-cognitive-syntax
bash ./install_skill.sh --codex      # ~/.codex/skills/english-cognitive-syntax
bash ./install_skill.sh --cursor     # ~/.cursor/skills/english-cognitive-syntax
bash ./install_skill.sh --trae       # ~/.trae/skills/english-cognitive-syntax
bash ./install_skill.sh --windsurf   # ~/.codeium/windsurf/skills/english-cognitive-syntax

# 或强制一次性安装到以上所有目录
bash ./install_skill.sh --all
```

---

### 方式 4：安装后唤醒测试与卸载指令

- **唤醒测试提问示例**（任选一句发给 AI 验证是否生效）：
  - *“按 B 类考研/雅思路线带我从第 2 篇开始学英语认知句法”*
  - *“用认知句法 D0–D3 四阶解剖法帮我拆解这句长难句：...”*
  - *“帮我五维溯源拆解 `while` 的一词多职和标点红线，并出 2 道题考我”*
- **一键卸载指令（macOS / Linux）**：
  ```bash
  rm -rf ~/.workbuddy/skills/english-cognitive-syntax ~/.gemini/config/skills/english-cognitive-syntax ~/.claude/skills/english-cognitive-syntax ~/.codex/skills/english-cognitive-syntax ~/.cursor/skills/english-cognitive-syntax ~/.trae/skills/english-cognitive-syntax
  ```

---

## 二、 核心能力与五大使用场景

加载本 Skill 后，无论在本地终端 Agent（自动启用 Python 秒级查词脚本加速）还是在豆包等云端无脚本环境（自动切换纯文档路由直读），均提供统一的高标准认知句法服务：

1. **系统学习英语理论（闯关导学）**：按 **A 类（高考拔高）** / **B 类（四六级·考研·雅思托福）** / **C 类（科研学术与双语工作）** 三条通关路线渐进导学，以“认知直觉 + 最小正误对比组（`*` vs `✅`）+ 随堂微测”替代死记硬背。
2. **长难句深度拆解（D0–D3 四阶解剖）**：按 `标点边界预扫 → 穿透介词链提取主句核心骨架 → 右向修饰依附拓扑树 → 名词化解压与竹节顺译` 四步拆解任意复杂长句，并萃取可复用高分句模。
3. **英语知识点 / 易混词五维溯源**：联动正文与第 10 篇九大工具箱（133 介词、60 疑问词、88 连词、18 同形词、24 组易错名词化、动词配价红线、比较级全景构式、学术 Hedging 刻度、术语总索引），从认知图式、配价约束、中式红线与语体分层深度剖析。
4. **病句排雷、写作升格与中英双向互译**：对照 R1–R10 十大句法红线与六类错因，输出“基础合规版 → 进阶右分支版 → 高阶名词化/动作显影版”三阶重构。
5. **AI 实时靶向出题与批改闭环**：按所学模型实时生成梯度练习，待作答后逐题溯源认知错因。

---

## 三、 分支极简文件结构

```text
.
├── .agents/skills/english-cognitive-syntax/
│   ├── SKILL.md                     # 双模自适应主指令（中英双语触发元数据 + 28模块路由 + 5大SOP）
│   ├── scripts/
│   │   └── query_theory.py          # 本地 Agent 极速检索脚本（支持 --section / --word / --search / --toc）
│   └── references/                  # 10 篇理论 + 附录一至九模块化知识库（共 28 个单次可读 Markdown）
│       ├── 00_全局导航与章节索引.md
│       ├── 01_体系总纲与学习路径.md
│       ├── 02A–02E (第2篇：短语组块、非限定、构式、时体情态、疑问、一致、比较、标点)
│       ├── 03A–03B (第3篇：介词意象图式、名词配价锁死、右向组装与断链瘦身)
│       ├── 04A–04D (第4篇：四大基础造句模型、名词化与关系动词、右分支伴随、语篇语步)
│       ├── 05A–05B (第5篇：D0–D3 长难句逆向解码、阅读六大题型、篇章图谱与花园幽径消歧)
│       ├── 06A–06B (第6篇：高考应用文、读后续写三维动作链与马丁评价理论)
│       ├── 07A–07C (第7篇：口语 P0–P4 实时编码、韵律意群、听力预测解码与训练诊断)
│       ├── 08_跨学科高阶句法_科研工程流与语料库实证.md
│       ├── 09_中英互译_双向认知转换与十大红线.md
│       └── 10A–10F (第10篇工具箱：附录一至附录九全景词表、配价红线与高阶例句库)
├── install_skill.sh                 # macOS / Linux 多平台一键安装与豆包 ZIP 打包脚本
├── install_skill.ps1                # Windows PowerShell 多平台一键安装与豆包 ZIP 打包脚本
├── README.md                        # 全平台安装指令与使用指南
└── 推送文档.md                       # Git 全中文提交与远程推送登记档案
```
