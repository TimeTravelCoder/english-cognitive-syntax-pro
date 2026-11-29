# 英语认知句法体系 · 全平台通用 AI Skill 分支 (`english-cognitive-syntax`)

> 本分支（`skill`）为 **《英语认知句法理论全书》（10 篇核心理论 + 附录一至九全景工具箱）** 的纯净轻量化 **全平台 AI Skill 专享分支**。全面适配 **WorkBuddy、豆包（Doubao）、Antigravity、Claude Code、OpenAI Codex、Cursor、扣子（Coze）** 等本地智能体与云端知识库平台。

---

## 一、 全平台一键接入指南（WorkBuddy / 豆包 / Antigravity / Claude / Codex）

### 1. 一键自动部署与生成豆包导入包（最省心）

在 `skill` 分支根目录下运行内置脚本 [`install_skill.sh`](./install_skill.sh)：

```bash
bash ./install_skill.sh
```

该脚本会自动完成两件事：
1. **自动识别你电脑上已安装的本地 AI 客户端**（如 **WorkBuddy** `~/.workbuddy/skills/`、**Antigravity** `~/.gemini/config/skills/`、**Claude Code** `~/.claude/skills/`、**Codex** `~/.codex/skills/`、**Cursor** `~/.cursor/skills/`），将 `english-cognitive-syntax` 同步安装到位；
2. **自动生成纯净 UTF-8 技能压缩包** `dist/english-cognitive-syntax.zip`（剔除 `.DS_Store` 与 `__MACOSX` 隐藏文件），可直接拖入**豆包桌面端**或云端平台。

> 也可指定单一目标，例如仅安装到 WorkBuddy：`bash ./install_skill.sh --workbuddy`；仅生成豆包 ZIP 包：`bash ./install_skill.sh --zip`。

---

### 2. 各大平台具体使用方式

| 平台名称 | 接入方式 | 操作步骤 |
| :--- | :--- | :--- |
| **WorkBuddy** | 全局或项目级直读 | 运行 `bash ./install_skill.sh --workbuddy` 安装至 `~/.workbuddy/skills/english-cognitive-syntax`（或复制到项目 `.workbuddy/skills/`），对话输入“带我学英语认知句法”或“拆解这句长难句”即可自动触发。 |
| **豆包（Doubao PC 客户端）** | 上传 `.zip` 技能包 | 1. 运行 `bash ./install_skill.sh --zip` 生成 `dist/english-cognitive-syntax.zip`；<br>2. 打开豆包桌面端 → 进入 **「技能 / 我的技能」** → 点击 **「新建 / 上传技能」**，拖入该 `.zip` 即可一键识别 `SKILL.md` 与全部 28 个理论参考模块。 |
| **豆包（网页版 / App 智能体） / 扣子 Coze** | 人设指令 + Markdown 知识库 | 1. 新建豆包智能体，将 [`SKILL.md`](./.agents/skills/english-cognitive-syntax/SKILL.md) 正文粘贴进 **「人设与回复逻辑」**；<br>2. 将 `references/` 目录下的 `.md` 模块批量上传至智能体 **「知识库」**（纯 Markdown 层级切片精度最高，零 PDF 乱码）。 |
| **Antigravity (AGY)** | 工作区自动识别 / 全局技能 | 打开本仓库即自动加载 `.agents/skills/english-cognitive-syntax/`；全局使用运行 `bash ./install_skill.sh --antigravity`。 |
| **Claude Code / Codex / Cursor** | 标准 Agent Skills 目录 | 运行 `bash ./install_skill.sh` 自动同步至 `~/.claude/skills/`、`~/.codex/skills/`、`~/.cursor/skills/`；网页版 Claude Projects / ChatGPT Projects 同样可上传 `SKILL.md` + `references/*.md`。 |

---

## 二、 核心能力与五大使用场景

加载本 Skill 后，无论在本地终端 Agent（自动启用 Python 秒级查词脚本加速）还是在豆包等云端无脚本环境（自动切换纯文档路由直读），均提供统一的高标准认知句法服务：

1. **系统学习英语理论（闯关导学）**：按 **A 类（高考拔高）** / **B 类（四六级·考研·雅思托福）** / **C 类（科研学术与双语工作）** 三条通关路线渐进导学，以“认知直觉 + 最小正误对比组（`*` vs `✅`）+ 随堂微测”替代死记硬背。
2. **长难句深度拆解（D0–D3 四阶解剖）**：按 `标点边界预扫 → 穿透介词链提取主句核心骨架 → 右向修饰依附拓扑树 → 名词化解压与竹节顺译` 四步拆解任意复杂长句，并萃取可复用高分句模。
3. **英语知识点 / 易混词五维溯源**：联动正文与第 10 篇九大工具箱（133 介词、60 疑问词、88 连词、18 同形词、24 组易错名词化、动词配价红线、学术 Hedging 刻度、比较级全景构式），从认知图式、配价约束、中式红线与语体分层深度剖析。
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
├── install_skill.sh                 # 多平台一键安装（WorkBuddy/AGY/Claude/Codex）与豆包 ZIP 打包脚本
├── README.md                        # 全平台接入与使用指南
└── 推送文档.md                       # Git 全中文提交与远程推送登记档案
```
