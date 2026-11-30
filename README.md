# 英语认知句法体系 · 全平台通用 AI Skill 专享版 (`english-cognitive-syntax`)

> **English Cognitive Syntax System: Universal AI Agent Skill Edition (11-Part Complete Theory & 9 Linguistic Toolboxes)**  
> 一套将 **《英语认知句法理论全书》（11 大篇章 · 97 个二级小节 · 附录一至九全景功能词与配价工具总录）** 无损纯化并重构为 **31 个按需渐进式加载模块** 的跨平台 AI 导学、长难句解剖、知识点溯源、流式扩句造句与实时靶向训练技能包。

> [!TIP]
> **📦 免敲命令 · 一键直接下载技能包（465 KB 纯净 UTF-8 标准包）**：  
> 👉 **[点击此处直接下载 `english-cognitive-syntax.zip`](https://github.com/TimeTravelCoder/english-cognitive-syntax-pro/raw/skill/english-cognitive-syntax.zip)**  
> - **豆包 PC 客户端 / Claude 网页端 / 扣子（Coze）**：下载后**无需解压**，直接拖入软件的 **「上传技能 / 导入技能」** 窗口即可使用！  
> - **WorkBuddy / 本地文件夹手动安装**：下载后解压得到可见的 `english-cognitive-syntax/` 文件夹，直接拖入 `~/.workbuddy/skills/`（或任意项目的 `skills/` 目录）即刻生效！

---

## 一、 分支定位与核心技术规格

本分支（`skill`）是专为 **AI 智能体伴学与深度语言拆解** 打造的纯净轻量化分支。剥离了主干与排版分支中的全部印刷级 PDF、HTML、封面设计及 Node.js 排版管线，采用 **非隐藏可见目录 `skills/english-cognitive-syntax/` + `.agents/skills.json` 自动挂载清单 + 根目录预打包 [`english-cognitive-syntax.zip`](./english-cognitive-syntax.zip)** 三合一设计，无论是鼠标点击下载还是终端脚本部署均 **100% 下载即用**。

| 维度 | 核心参数与架构设计说明 |
| :--- | :--- |
| **技能唯一标识** | `english-cognitive-syntax`（源码位于可见目录 [`skills/english-cognitive-syntax/`](./skills/english-cognitive-syntax)，并通过 [`.agents/skills.json`](./.agents/skills.json) 自动注册工作区发现） |
| **理论覆盖规模** | **全书 11 篇完整理论**（第 1–9 篇底层句法与读写听说译 + **第 10 篇全体系流畅造句与六层平滑扩句实战** + **第 11 篇附录一至九全景工具箱**），涵盖 **97 个二级小节、317 个三级小节、319 个四级子项**，学术正文与例句 **100% 零删减** |
| **渐进式模块切分** | 拆分为 **31 个高内聚 Markdown 模块**（`00` 全局导航索引 + `01` 至 `11F` 专题模块），单文件严格控制在 **`8.6 KB – 45.7 KB`（`< 660 行`）**，任何 AI 单次读取均**零截断、不爆上下文窗口** |
| **格式纯化增强** | 彻底清除印刷分页符与 HTML 排版容器；将原书第 11 篇 11 张双栏紧凑表展开为**单行单词条标准 Markdown 表**，确保正则/向量检索零串行干扰；统一采用国际语言学标注（`*` 语法红线 / `?` 边缘存疑 / `#` 语义异常 / `✅` 地道示范） |
| **双模自适应检索** | **本地终端模式**：内置零依赖 [`query_theory.py`](./skills/english-cognitive-syntax/scripts/query_theory.py) 秒级查章节、查词条配价、查目录树；<br>**云端/无脚本模式**：内置模块路由矩阵与精确行号索引，在无 Python 环境的云端平台自动平滑回退为纯文档直读 |
| **全平台兼容生态** | 原生支持 **WorkBuddy、豆包（Doubao PC 端与网页智能体）、Antigravity、Claude Code、OpenAI Codex、Cursor、Trae、Windsurf、Cline / Roo Code、扣子（Coze）、NotebookLM** |
| **开箱即用体积** | 源码纯文本 `~1.0 MB` + 根目录现成直传包 [`english-cognitive-syntax.zip`](./english-cognitive-syntax.zip)（`465 KB`），零外部依赖、无需配置 API Key 或环境变量 |

---

## 二、 技能运行与渐进式加载架构

```mermaid
flowchart TD
  U["用户自然语言输入<br/>学理论 / 拆长难句 / 辨易混词 / 流式扩句 / 改病句 / 随堂刷题"] --> S["SKILL.md 核心总控指令<br/>中英双语意图触发 + 四大认知句法宪法约束"]
  S --> ENV{"运行环境自适应检测"}
  ENV -->|"本地终端 Agent<br/>(WorkBuddy / AGY / Claude / Codex / Cursor)"| PY["scripts/query_theory.py<br/>秒级定位章节 / 功能词配价 / 多关键词检索"]
  ENV -->|"云端技能包 / 知识库环境<br/>(豆包 Doubao / 扣子 Coze / Web Projects)"| IDX["内置模块路由表<br/>+ 00_全局导航与章节索引.md"]
  PY --> REF["按需精准加载单一模块 (references/01..11F.md)<br/>单文件 < 46KB · 零上下文浪费 · 零幻觉"]
  IDX --> REF
  REF --> OUT["结构化认知输出与闭环训练<br/>底层图式直觉 · D0-D3 拓扑树 · *正误最小对比对 · AI 动态生成微测题"]
```

---

## 三、 全平台快速安装指南（四种方式任选其一）

### 方式 1：纯鼠标零命令下载即用（豆包 / Claude 网页端 / 手动拖拽首选）

1. 直接点击下载本分支根目录现成打包好的 **[`english-cognitive-syntax.zip`](https://github.com/TimeTravelCoder/english-cognitive-syntax-pro/raw/skill/english-cognitive-syntax.zip)**（顶层即为 `english-cognitive-syntax/SKILL.md`，已剔除一切系统隐藏垃圾文件）；
2. **在豆包 PC 客户端导入**：打开豆包 → 左侧进入 **「技能 / 我的技能」** → 点击右上角 **「新建 / 上传技能」** → 直接把下载的 `english-cognitive-syntax.zip` 拖入窗口即可；
3. **在本地客户端手动放入**：将 `english-cognitive-syntax.zip` 解压，把里面的 `english-cognitive-syntax` 文件夹拖入 `~/.workbuddy/skills/`（WorkBuddy）或 `~/.gemini/config/skills/`（Antigravity）即可。

---

### 方式 2：复制一句话发给 AI 助手自动安装（本地智能体最省心）

在 **WorkBuddy、Antigravity、Claude Code、Codex、Cursor、Trae** 等支持命令行的 AI 对话框中，直接粘贴下面这段话发送即可：

```text
请帮我从 https://github.com/TimeTravelCoder/english-cognitive-syntax-pro.git 的 skill 分支克隆并安装 english-cognitive-syntax 技能：执行仓库根目录下的 install_skill.sh（Windows 执行 install_skill.ps1），安装完成后验证技能目录中的 SKILL.md 是否就绪。
```

---

### 方式 3：终端一行远程极速直装（自动识别本机所有 AI 客户端）

无需下载整个排版仓库，一行命令自动检测本机已安装的客户端（WorkBuddy / Antigravity / Claude / Codex / Cursor / Trae / Windsurf）并同步部署到位：

#### macOS / Linux 终端一行直装：
```bash
git clone --depth 1 -b skill https://github.com/TimeTravelCoder/english-cognitive-syntax-pro.git /tmp/ecs-skill && bash /tmp/ecs-skill/install_skill.sh && rm -rf /tmp/ecs-skill
```

#### Windows PowerShell 一行直装：
```powershell
$t="$env:TEMP\ecs-skill"; if(Test-Path $t){Remove-Item -Recurse -Force $t}; git clone --depth 1 -b skill https://github.com/TimeTravelCoder/english-cognitive-syntax-pro.git $t; powershell -ExecutionPolicy Bypass -File "$t\install_skill.ps1"; Remove-Item -Recurse -Force $t
```

---

### 方式 4：各大平台独立安装命令一览

若已克隆本分支到本地，也可指定单一平台安装：

| 目标平台 | 安装路径 / 导入介质 | 专属安装命令或操作步骤 |
| :--- | :--- | :--- |
| **WorkBuddy** | `~/.workbuddy/skills/`<br>或项目 `skills/`（原生直读） | **macOS/Linux**：`bash ./install_skill.sh --workbuddy`<br>**Windows**：`powershell -ExecutionPolicy Bypass -File .\install_skill.ps1 -WorkBuddy` |
| **豆包（Doubao PC 端）** | [`english-cognitive-syntax.zip`](./english-cognitive-syntax.zip) | 直接下载仓库根目录的 `english-cognitive-syntax.zip` 拖入「我的技能 → 上传技能」（修改源码后可跑 `bash ./install_skill.sh --zip` 刷新此包） |
| **豆包（网页/App 智能体）<br>/ 扣子（Coze）** | 人设提示词 + Markdown 知识库 | 1. 新建智能体，将 [`SKILL.md`](./skills/english-cognitive-syntax/SKILL.md) 正文粘贴至 **「人设与回复逻辑」**；<br>2. 将 [`skills/english-cognitive-syntax/references/`](./skills/english-cognitive-syntax/references) 下 31 个 `.md` 批量拖入 **「知识库」** |
| **Antigravity (AGY)** | `.agents/skills.json`（项目内自动）<br>全局 `~/.gemini/config/skills/` | 打开本分支工作区即自动生效；<br>跨项目全局安装：`bash ./install_skill.sh --antigravity` |
| **Claude Code** | `~/.claude/skills/` | `bash ./install_skill.sh --claude`（Windows：`-Claude`） |
| **OpenAI Codex** | `~/.codex/skills/` | `bash ./install_skill.sh --codex`（Windows：`-Codex`） |
| **Cursor / Trae / Windsurf** | `~/.cursor/skills/` 等 | 分别使用 `--cursor`、`--trae`、`--windsurf`（或 `--all` 一次性装入全部客户端） |

<details>
<summary><b>展开查看：更新与一键卸载指令</b></summary>

- **重新运行上方“方式 3”一行命令**即可覆盖升级至远端最新 `skill` 版本。
- **macOS / Linux 一键卸载全局副本**：
  ```bash
  rm -rf ~/.workbuddy/skills/english-cognitive-syntax ~/.gemini/config/skills/english-cognitive-syntax ~/.claude/skills/english-cognitive-syntax ~/.codex/skills/english-cognitive-syntax ~/.cursor/skills/english-cognitive-syntax ~/.trae/skills/english-cognitive-syntax ~/.codeium/windsurf/skills/english-cognitive-syntax
  ```
</details>

---

## 四、 核心功能与高效提问模板（Prompt Playbook）

安装完成后无需记忆特殊指令，直接用自然语言提问即可触发对应认知工作流。以下为五大高频场景的推荐提问模板：

### 1. 系统学习英语理论（按人群通关路线闯关导学）
AI 会先确认你的目标路线（**A 类高考拔高** / **B 类四六级·考研·雅托** / **C 类科研论文与双语工作**），每次讲解聚焦 **“1 句认知直觉 + 拓扑图式 + `*` vs `✅` 最小正误对比对 + 2–3 道随堂微测”**：
> - `我想备战考研英语阅读和写作（B类路线），请按英语认知句法体系帮我制定学习计划，并先带我学第 2 篇的 PCCM 短语向心组块模型。`
> - `带我系统学习第 3 篇“介词修饰链”，重点讲清串联挂接和并联挂接的区别，讲完出 3 道题考我。`

### 2. 粘贴单句 & 上传多格式试卷（PDF / Word / MD / TXT / 图片）长难句精拆
同时支持**直接复制粘贴句子**与**整份上传高考/四六级/考研/雅托试卷或英文文献（`.pdf` / `.docx` / `.doc` / `.md` / `.txt` / 扫描拍照卷）**：
- **整卷自动雷达快筛**：上传试卷后自动扫描全卷句子复杂度，输出 **《全卷核心长难句与句法考点雷达表》**（标明篇目定位、词数与难点标签），并联动阅读选项/完形/语法填空设空点破命题设坑切口；
- **单句 D0–D3 四阶解剖**：严格执行 **D0 标点切口预扫 → D1 穿透介词链提取唯一限定谓语主干 → D2 右向修饰依附中心词（Head）拓扑表 → D3 名词化解压、竹节顺译与高分句模萃取**：
> - `【粘贴单句】请用认知句法 D0–D3 四阶解剖法拆解这句长难句，标明每个介词短语和非谓语分别挂在哪个中心词上，并提炼可复用的写作句型：[粘贴英文长句]`
> - `【上传整份 PDF/Word/MD/TXT 试卷】我上传了一套英语真题卷，请先用认知句法雷达扫描全卷最难的 Top 8 长难句列表，再逐句做 D0–D3 深度拆解，并指出题目是怎么利用这些长难句设坑的。`
> - `【指定试卷某篇】请帮我精拆刚上传的这份 Word/PDF 试卷里“阅读理解 C 篇”的所有长难句和对应题眼。`

### 3. 语法点 / 易混词 / 功能词五维认知溯源
联动正文与第 11 篇九大工具箱，从 **①认知意象图式 → ②句法配价锁死公式 → ③中式英语高危红线（`*`） → ④语体与考频刻度（`★/★★/★★★`） → ⑤一题验真** 五步彻底讲透：
> - `帮我用五维溯源法彻底拆解 while、whereas 和 however 在句法槽位、标点红线与语体上的核心区别。`
> - `查一下认知句法工具箱，帮我辨析 explain、provide、inform 这三类动词的配价构式限制和中式英语红线。`
> - `to do、doing 和 done 作后置修饰和状语时到底怎么选？请结合时间视界和隐含主语 PRO 帮我拆解。`

### 4. 流式造句、平滑扩句与卡壳急救（第 10 篇综合实战能力）
调用第 10 篇 **四步流式神经引擎**、**五步逐词书写 + 六层平滑扩句法** 与 **三轮改写进化工坊**，手把手演示英文好句如何从 5 词核心骨架自然向右生长：
> - `我想表达“[中文意思]”，请用第 10 篇的“五步逐词书写与六层平滑扩句法”，演示怎么从最简单的主谓宾一步步平滑扩充成地道的 35 词高分句，并给出三轮改写进化与跨语域对比。`
> - `我写英文句子写到一半经常卡在动词或从句衔接上，请结合 10.6 节“卡壳急救 5 招”教我怎么现场脱困。`

### 5. 病句诊断、写作升格与 AI 实时靶向刷题
对照 R1–R10 十大句法红线归档六类错因，或针对薄弱环节动态生成不剧透答案的随堂实训：
> - `请对照认知句法十大红线检查我写的这段英文（尤其是主谓穿透一致、悬垂修饰和名词化密度），给出基础修正版和高阶学术升格版：[粘贴草稿]`
> - `我刚学完“独立主格与非谓语伴随链”，请结合高考读后续写（或雅思写作）场景实时出 4 道梯度排雷与造句题考我，先不要给答案，等我做完再逐题批改。`

---

## 五、 十一篇模块化知识库全景导航（31 个单文件模块）

所有理论与工具表均位于可见目录 [`skills/english-cognitive-syntax/references/`](./skills/english-cognitive-syntax/references)，完整四级标题行号映射见 [`00_全局导航与章节索引.md`](./skills/english-cognitive-syntax/references/00_全局导航与章节索引.md)：

| 所属篇章 | 模块文件（`references/`） | 涵盖章节 | 核心认知模型与知识要点 |
| :---: | :--- | :---: | :--- |
| **全局索引** | `00_全局导航与章节索引.md` | 全书总目 | 全书 11 篇、97 个二级小节、317 个三级小节精确文件与行号映射表 |
| **第 1 篇** | `01_体系总纲与学习路径.md` | `1.0–1.6` | A/B/C 三类人群通关路线图、国际语言学符号体例、四阶演进总导图、每日提取反馈闭环 |
| **第 2 篇**<br>句法基础 | `02A_短语组块PCCM与非限定动词.md` | `2.1–2.4` | PCCM 向心组块模型、五大短语全景、`to do / doing / done` 时体坐标系与悬垂 PRO 防御 |
| 〃 | `02B_短语嵌套_论元构式与指称锚定.md` | `2.5–2.12` | 短语功能矩阵、右分支递归来源、五大论元构式、作格交替、冠词 `a/the/Ø` 指称锚定 |
| 〃 | `02C_时体视界与情态否定力动态.md` | `2.13–2.14` | 时态与体观察视界、情态力动态学（认识 vs 道义）、否定辖域与强制性虚拟语气 |
| 〃 | `02D_疑问构式与提问体系.md` | `2.15` | 信息缺口与算子前置引擎、特指问、内嵌宾语从句问句语序还原、介词前置与悬空 |
| 〃 | `02E_被动_主谓一致_比较与句法标点.md` | `2.16–2.19` | 被动与施事降级、全盘主谓一致矩阵、比较构式基础、逗号/分号/冒号/破折号句法边界算子 |
| **第 3 篇**<br>介词链 | `03A_介词意象图式_配价与拓扑组装.md` | `3.1–3.4` | 六大空间意象图式与概念隐喻、核心抽象名词固定介词配价表、串联深入与并联收缩组装 |
| 〃 | `03B_介词链场景例句_穿透一致与断链瘦身.md` | `3.5–3.8` | 跨场景高阶介词链库、主谓一致穿透铁律、依附歧义消解与五大“断链瘦身”重构手术 |
| **第 4 篇**<br>写作编码 | `04A_写作基础模型上_GPS介词矩阵与定从嫁接.md` | `4.1–4.2.2` | 写作结构入口、GPS 时空状态介词矩阵、定语从句“信息嫁接”模型与关系词全景表 |
| 〃 | `04B_写作基础模型下_名从概念包裹与状从信号灯.md` | `4.2.3–4.2.4` | 名词性从句“概念包裹”模型（主/宾/表/同位语从句）、九大状语从句“关系信号灯”模型 |
| 〃 | `04C_写作高阶压缩_语法隐喻_右分支与焦点调度.md` | `4.3–4.6` | 介词内向拓扑、语法隐喻与名词化压缩、7 类关系动词、独立主格伴随链、主位推进与倒装 |
| 〃 | `04D_语篇衔接_写作诊断_跨学科拆解与体裁语步.md` | `4.7–4.10` | 词汇衔接与指代、五步造句流与十大红线检查单、跨学科例句深拆、PEEL 与 Swales CARS 语步 |
| **第 5 篇**<br>阅读解码 | `05A_阅读逆向解码通法与九类跨学科精析.md` | `5.1–5.4` | 读写双向对称映射、D0–D3 四层长句括号剪枝通法、九大学科真题级长难句逐层解剖 |
| 〃 | `05B_阅读题型判定_篇章图谱与花园幽径消歧.md` | `5.5–5.8` | 阅读六大题型句法定位、多段落篇章图谱与 Toulmin 论证树、花园幽径三大陷阱与实时消歧 |
| **第 6 篇**<br>高考写作 | `06A_高考句法升格_非谓语右分支与考场工具.md` | `6.1–6.4` | 高中四大核心句型考场升格、非谓语右分支动作链、同位语、`With` 独立主格与考场倒装 |
| 〃 | `06B_高考应用文_读后续写实战与评价理论.md` | `6.5–6.7` | 十大应用文语步公式、读后续写“动作—心理—环境”三维显影（Show, Don't Tell）、马丁评价理论 |
| **第 7 篇**<br>听说实时流 | `07A_听说双环系统_口语实时编码与韵律重音.md` | `7.1–7.4` | 实时交流双环系统、口语 P0–P4 轻动词先行与组块续接编码、句法重音与弱读同化切分 |
| 〃 | `07B_听力预测解码_话轮互动与场景模型.md` | `7.5–7.7` | 听力 L0–L4 信号词预测解码、话轮承接与澄清修复、学术讲座与面试讨论场景模型 |
| 〃 | `07C_听说训练工程_诊断评价与选型指南.md` | `7.8–7.12` | 影子跟读与复述训练工程、流利度/复杂度诊断矩阵、综合案例与分级听说材料极速选型表 |
| **第 8 篇**<br>科研与语料 | `08_跨学科高阶句法_科研工程流与语料库实证.md` | `8.1–8.4` | 跨学科长难句四维工程、科研主位咬合与 Hedging 校准、BNC / COCA 检索语法（`MI` / `t-score`） |
| **第 9 篇**<br>中英互译 | `09_中英互译_双向认知转换与十大红线.md` | `9.1–9.6` | 汉译英“脱壳定锚 + 树状形合装配”四步法、英译汉“竹节流水解包”、中英互译十大红线（R1–R10） |
| **第 10 篇**<br>流畅造句 | `10A_流畅造句引擎_逐词书写与平滑扩句.md` | `10.1–10.3` | 四步流式造句神经引擎、五步逐词实时书写与六层平滑扩句直播、12 类核心句式 24 例一意多写 |
| 〃 | `10B_自然语感秘诀_六场景成篇直播与卡壳急救.md` | `10.4–10.7` | 地道自然感五大秘诀与 36 组语块、六场景直播、卡壳急救 5 招、三轮改写进化与一意三改 |
| **第 11 篇**<br>全景工具箱 | `11A1_附录一上_英语介词全景清单与易混辨析.md` | `附一.1–1.3` | 133 项介词分级速查（`★/★★/★★★`）、八大语义维度与 16 组高频易混介词辨析矩阵 |
| 〃 | `11A2_附录一下_英语介词65条高阶复合例句库.md` | `附一.4` | 65 条核心介词跨语域高阶复合例句、精准译文与句法挂接标注 |
| 〃 | `11B_附录二_英语疑问词全景清单与高阶例句库.md` | `附录二` | 60 项疑问词与 `Wh-ever` 组块速查、八组核心辨析、32 条高阶复合例句 |
| 〃 | `11C_附录三_英语连词全景清单与高阶例句库.md` | `附录三` | 88 项并列/从属连词与连接副词（标点铁律）速查、12 组辨析、51 条高阶复合例句 |
| 〃 | `11D_附录四至六_同形词_不规则动词名词化与动词配价总表.md` | `附录四–六` | 18 个跨词性同形词总控 + 不规则动词与 24 组易错名词化 + 6 张禁双宾/假及物/关系动词/强替换表 |
| 〃 | `11E_附录七_比较级与最高级认知机制与构式全景库.md` | `附录七` | 程度标尺与比较删除理论、四步比较写作模型、双形分化与 `-ior` 词表、40 条高阶例句与即插句干 |
| 〃 | `11F_附录八至九_续写Hedging矩阵与核心术语总索引.md` | `附录八–九` | 读后续写三维微动作词群、学术 Hedging 五档强度刻度与 CARS 句干、全书核心语言学术语总索引 |

---

## 六、 本地命令行极速检索与多格式试卷扫描引擎

除交由 AI 自动调用外，学习者也可直接在终端运行内置的两款零依赖 Python 工具：

```bash
# 1. 按章节编号提取完整 Markdown 理论原文（支持节号或附录号，如 2.4、4.4、10.2、附六.6、附录七）
python3 skills/english-cognitive-syntax/scripts/query_theory.py --section "10.2"

# 2. 检索具体英文词条的配价红线、同形词职责与高阶例句（优先命中第 11 篇九大工具箱）
python3 skills/english-cognitive-syntax/scripts/query_theory.py --word "explain"

# 3. 多关键词跨篇章全文与标题精准检索（空格分隔多关键词）
python3 skills/english-cognitive-syntax/scripts/query_theory.py --search "独立主格 伴随"

# 4. 【多格式试卷长难句雷达】一键扫描 PDF / Word(.docx/.doc) / Markdown / TXT 试卷中的高难度长难句
python3 skills/english-cognitive-syntax/scripts/extract_exam_sentences.py --file "真题试卷.pdf" --mode radar --top 10
```

---

## 七、 分支目录结构与全仓库分支导航

### 1. `skill` 分支极简可见目录树

```text
english-cognitive-syntax-pro (branch: skill)
├── english-cognitive-syntax.zip          # ★ 现成标准技能压缩包（免敲命令直接拖入豆包/Claude/WorkBuddy）
├── skills/                               # ★ 非隐藏可见源码主目录（Mac访达/Windows资源管理器直接可见）
│   └── english-cognitive-syntax/
│       ├── SKILL.md                      # 双模自适应核心指令（含粘贴单句与多格式试卷解析工作流）
│       ├── scripts/
│       │   ├── query_theory.py           # 零依赖章节/词条/配价极速检索 CLI
│       │   └── extract_exam_sentences.py # 零依赖多格式试卷(PDF/Word/MD/TXT)提取与长难句复杂度雷达
│       └── references/                   # 11 篇理论 + 附录一至九模块化知识库（00–11F 共 31 个文件）
├── .agents/
│   └── skills.json                       # Antigravity 工作区自动挂载配置（指向 ./skills，零重复文件）
├── install_skill.sh                      # macOS / Linux 全平台一键部署与 ZIP 刷新脚本
├── install_skill.ps1                     # Windows PowerShell 全平台一键部署与 ZIP 刷新脚本
├── README.md                             # 分支架构、一键直下链接、全平台安装指令与提问手册
├── 推送文档.md                            # Git 全中文提交与远程推送登记档案
└── .gitignore                            # 忽略本地临时与缓存目录
```

### 2. 仓库四大分支定位对照

| 分支名称 | 核心定位 | 包含资产与适用场景 |
| :--- | :--- | :--- |
| **`skill`（当前分支）** | **全平台轻量化 AI Skill 专享分支** | 含现成直传包 `english-cognitive-syntax.zip` + 可见目录 `skills/english-cognitive-syntax/`（11 篇理论 + 附录一至九共 31 个纯化模块 + 一键安装脚本），专用于 **豆包 / WorkBuddy / Antigravity / Claude / Codex** 等 AI 伴学、拆句与实时出题 |
| `理论精简分支` | **11 篇理论 + 10 篇练习出版级成品分支** | 含双册唯一源稿、排版 PDF/HTML、8 套印刷配色、题解分离分册、在线交互版与 15 套封面，适用于**纸质打印装订、平板精读与离线刷题** |
| `feat/practice-curriculum-overhaul` | 练习册课程体系重铸归档分支 | 保留习题体系 6 项重铸阶段性基线（730 题版） |
| `main` | 早期全量增补基线分支 | 保留 9 篇 + 8 附录早期基线版本（696 题版） |
