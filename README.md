# AI Agent Skills 实战：从零到一，让 AI 替你干活

> 面向有编程基础的开发者和内容创作者，3 节课掌握 Claude Code Skills 开发，从安装上手到多 Skill 编排。新版额外补入 2025-2026 最新 Skill 生态、比赛与社区案例，让课程更像“真行业课”，不只是工具操作课。

---

## 这门课这次额外强化了什么

这次不是只把 PPT 写厚，而是把课程的“时代感”和“可玩性”补上了：

- **更多真实图片**：课程里已经补入 Anthropic 官方文档、Agent Skills 文章、SkillsBench、World AI Skills Championship、WAIC OPC、Addy 的 `agent-skills` 仓库、Vercel `react-best-practices` 等真实网页截图
- **更多真实实践**：从“天气穿搭 Skill”到“AI 内容工厂”，再到“比赛级 Skill 如何包装 Demo、如何做评测、如何讲故事”
- **更多社区灵感**：引入 Tobi、Simon Willison、Aakash Gupta、宝玉等社区高传播观点，帮助学员理解为什么大家突然开始从 prompt engineering 转向 context engineering、AGENTS.md、Agent Skills
- **更多 Skill 生态视角**：让学员知道 Skill 不只是写给自己用的小工具，它已经开始成为开源资产、比赛作品、创业原型，甚至被单列成赛事赛道

---

## 课程结构

### 3-1：Agent 是什么 + Claude Code 上手（35min）

**概念速通（10min）**

从一个真实痛点开始：你每周都要写周报，每次都要跟 AI 说一遍格式要求。Agent 就是能自主决策和调用工具的 AI，而 Skill 就是你写给它的“使用说明书”——写一次，反复复用。

这里会快速过一遍核心概念：
- Agent = LLM + 工具调用 + 自主决策循环（ReAct 模式）
- Skill = 结构化的经验封装（`SKILL.md` + 脚本 + 参考文档）
- Skills 解决的三个问题：每次从头说、知识分散、重复劳动
- Skills vs Command vs Subagent vs MCP——什么时候用哪个（一张决策表搞定）
- **为什么 2026 年 Skill 突然变热**：Anthropic 正式推动 Agent Skills、SkillsBench 开始评测技能、Agent Skills '26 workshop 设 live design challenge、WAIC OPC 把 Skill 放进创新赛道

**动手环节（25min）**

1. **安装 Claude Code**（5min）
   - macOS / Linux / Windows 三平台安装命令
   - 验证安装成功，跑一个简单对话

2. **体验内置 Skill**（10min）
   - 运行 `skill-creator`
   - 观察 Skill 的触发过程：description 匹配 -> 加载 `SKILL.md` -> 执行工作流
   - 看看 Skill 文件夹里到底有什么

3. **用 Skill Creator 生成你的第一个 Skill**（10min）
   - 用自然语言描述需求：“帮我做一个把微信文章转成 Markdown 格式的 Skill”
   - Skill Creator 自动生成 `SKILL.md` + 脚本框架
   - 测试运行，体验“说句话就能造工具”的感觉
   - 看看生成的文件，初步理解 Skill 的结构

---

### 3-2：开发你的第一个 Skill（40min）

**结构速讲（5min）**

一个 Skill 的文件结构长这样：

```text
weather-outfit/
├── SKILL.md            # 核心：触发条件 + 执行逻辑
├── scripts/
│   └── get_weather.py  # 工具脚本
├── references/
│   └── outfit-rules.md # 穿搭规则参考文档
└── config.yaml         # 可选配置
```

`SKILL.md` 是灵魂文件，里面定义了：
- `name` 和 `description`（决定什么时候触发这个 Skill）
- 工作流程（一步步告诉 AI 怎么做）
- 输出格式（结果长什么样）
- **最新实践**：保持 `SKILL.md` 薄，把长规则放 `references/`，只在必要时再引入脚本

**全流程实操（35min）**

跟着做，从空文件夹到一个能用的 Skill：

1. **创建项目结构**（3min）
2. **编写 `SKILL.md`**（10min）
3. **编写天气脚本 `get_weather.py`**（10min）
4. **编写穿搭规则 `references/outfit-rules.md`**（5min）
5. **测试和调试**（7min）

本节课还会额外讲：
- 什么叫“比赛级 Skill”：触发清晰、输入输出稳定、能复现、能评测、3 分钟能讲清楚
- 为什么有些爆款 Skill 其实不是最复杂，而是最会控制上下文、最会约束输出
- 社区案例：Addy 的 `agent-skills`、Vercel 的 `react-best-practices`、市场里那些一看就能复用的高价值 Skill

---

### 3-3：多 Skill 编排：让 Agent 做复杂任务（40min）

**编排模式速讲（5min）**

单个 Skill 能做一件事，多个 Skill 协作能做一整套工作流。两种主要模式：
- **Orchestrator 模式**：一个主 Skill 按顺序调度多个子 Skill
- **Subagent 模式**：用 Agent 工具启动子任务，可并行执行

今天用 Orchestrator 模式，搭建一个“AI 内容工厂”。

**实战项目：AI 内容工厂（35min）**

目标：输入一个主题，自动完成 选题分析 -> 内容写作 -> 配图 -> 排版，输出一篇可发布的文章。

1. **搭建 Skill 1：选题分析**（8min）
2. **搭建 Skill 2：内容写作**（8min）
3. **搭建 Skill 3：配图生成**（8min）
4. **搭建 Skill 4：排版发布**（5min）
5. **编写主编排 Skill**（3min）
6. **跑通完整工作流 + 调试**（3min）

本节课额外强化：
- 为什么多 Skill 工作流比“一个巨无霸 prompt”更像真实项目
- 如何把中间文件做成断点、评测点和比赛展示点
- 为什么 Skill / workflow 已经开始出现在 benchmark、workshop、锦标赛和 WAIC 创新赛道里

---

## 新增主线：为什么现在必须单独讲 Skill 生态

如果这门课只停留在“怎么写 `SKILL.md`”，那它顶多是一门工具课；但 2025-2026 年的变化是，Skill 已经从“个人 prompt 升级包”变成了一个更像软件资产的东西。

### 1. 从 prompt 到 context engineering

社区里越来越多人不再把重点放在“神 prompt”，而是开始讲：
- 怎么组织上下文
- 怎么写 `AGENTS.md` / `SKILL.md`
- 怎么把长规则拆到 `references/`
- 怎么让 Agent 只在需要时加载需要的信息

这也是为什么课程里会反复讲：**Skill 的本质不是写一个炫 prompt，而是设计 AI 的工作方式。**

### 2. 从个人工具到开源资产

像 Addy 的 `agent-skills` 仓库、Vercel 的 `react-best-practices`、以及 Agent Skills 市场里的各种高质量 Skill，都说明一件事：

- 好 Skill 可以被别人 fork
- 可以被包装成团队标准
- 可以变成评测对象
- 甚至可以变成比赛作品

### 3. 从“会做”到“能展示、能评估、能参赛”

今年开始出现了一批更明确的信号：
- **SkillsBench**：开始系统评测 agent skills 的质量
- **Agent Skills '26 Workshop**：把 Skills design challenge 搬进学术/社区活动
- **World AI Skills Championship**：把 AI 技能本身作为赛事主题
- **WAIC FutureTech / OPC 创新赛道**：开始把 Prompt / Skill / 模型微调等能力单独拉成可展示的作品方向

这说明 Skill 正在变成一种新的“作品单位”。

---

## 2025-2026 时间线（课程里会穿插讲）

- **2025-06-18**：Tobi Lütke 在 X 上把焦点从 prompt engineering 推向 context engineering，这个说法后来被大量 AI coding 圈创作者沿用
- **2025-08-09**：Simon Willison 在 X 上分享 Claude Code 的后台日志体验，强调“能看到 agent 在干什么”会显著改善调试体验
- **2025-10-16**：Anthropic 发布《Equipping agents for the real world with Agent Skills》，系统阐述 Agent Skills 与 progressive disclosure
- **2025-12-18**：Anthropic 宣布 Agent Skills 开放标准与生态推进
- **2026-01-14**：Vercel 发布 `react-best-practices`，把工程规范包装成 agent 可消费的资产
- **2026-01-18**：宝玉在 X 上强调垂直 AI Agent 的护城河来自数据、工具、领域 know-how，而不仅是模型本身
- **2026-02-10**：SkillsBench 发布，对 agent skills 开始做可评测化
- **2026-03-10**：OpenCSG 发布 WAIC 2026 FutureTech / OPC 相关公告，出现 Prompt、Skill、模型微调等创新方向组织方式
- **2026-03-25**：Anthropic 发布《Claude Code auto mode》
- **2026-04-10**：北京赛区相关报道披露，WAIC Future Tech / OPC 创新赛道将 Prompt、Skill、模型微调列为作品方向之一，并在 2026 年 4 月 15 日开启报名阶段
- **2026-05-26**：Agent Skills '26 Workshop 举办，并包含 live skills design challenge

---

## 这门课会让它变得更“有意思”的地方

### 课堂彩蛋 1：同一模型，为什么 Skill 能把结果拉开

现场用同一个 Claude Code，对比：
- 直接问一句“帮我写文章”
- 用一个设计好的内容工厂 Skill 去做同样的任务

让学员直观看到：差距不一定来自模型换了，而是工作方式换了。

### 课堂彩蛋 2：让学员第一次看到“AI 也能被做成比赛作品”

课程里会展示 SkillsBench、World AI Skills Championship、WAIC OPC 创新赛道等真实页面，让学员意识到：
- Skill 可以成为作品
- 作品可以被评测
- 评测可以推动它变成产品

### 课堂彩蛋 3：从“写工具”升级到“包装一个会被记住的 Demo”

我们会告诉学员，真正容易出圈的 Skill 往往满足：
- 一句话能讲清楚价值
- 3 分钟内能 demo 完
- 输入和输出都非常可见
- 有真实图片或真实网页配合展示

---

## 学习成果

### 直接产出

完成课程后你手里会有：

1. **一个配置好的 Claude Code 开发环境**
2. **一个完整的“查天气 + 推荐穿搭”Skill**
3. **一个“AI 内容工厂”多 Skill 工作流**
4. **一套能继续往比赛/展示方向升级的 Skill 作品骨架**

### 能力提升

- **理解 Agent 架构**：知道 LLM、工具调用、自主决策是怎么串起来的
- **独立开发 Skill**：能从零创建一个包含脚本和参考文档的完整 Skill
- **设计多 Skill 工作流**：能把复杂任务拆解为多个 Skill 协作完成
- **调试排错**：能定位触发失败、脚本报错、输出异常等常见问题
- **作品包装能力**：知道怎么把 Skill 做成可演示、可评估、可参赛的作品

---

## 适合人群

### 适合你，如果你是：

- **开发者**：会写代码，想让 AI 帮你自动化重复工作
- **内容创作者**：经常写文章、做视频、发社交媒体，想用 AI 提效
- **技术产品经理**：想理解 AI Agent 的能力边界和产品化机会
- **AI 工具爱好者**：用过 ChatGPT/Claude，想进阶到“让 AI 按我的规矩办事”
- **比赛 / 黑客松 / 创新赛道选手**：想把一个 Skill 做成真正能展示的作品

### 不太适合，如果你：

- 完全没有编程经验
- 只想了解概念不想动手
- 已经熟练使用 Claude Code Skills 且需要的是深度高级工程实践

---

## 课程信息

| 项目 | 详情 |
|------|------|
| **课程时长** | 3 课时，总计 115 分钟（35 + 40 + 40） |
| **实操占比** | 80%+ |
| **难度级别** | 入门 -> 中级 |
| **前置要求** | 会用终端/命令行，了解基本文件操作，有任意编程语言基础 |
| **工具准备** | macOS/Linux/Windows + Node.js 18+ + Claude Code CLI |
| **延展方向** | 作品集、比赛赛道、团队工作流、开源 Skill 发布 |

---

## 课前准备

上课前请确保：

1. **安装 Node.js 18+**：`node --version` 能输出版本号
2. **注册 Anthropic 账号**：需要 API Key 或 Claude Pro/Max 订阅
3. **终端环境**：macOS Terminal / Windows PowerShell / Linux Shell
4. **代码编辑器**：VS Code（推荐）或任意编辑器
5. **网络环境**：能访问 Anthropic 文档、GitHub，以及课程演示涉及的网站

---

## 新增补充文件

- `assets/screenshots/README.md`：真实网页截图素材说明
- `00-技能生态与赛事补充-2026.md`：Skill 生态、比赛、社区观点汇总
- `00-课堂案例库-20个Skill与Workflow案例.md`：可直接替换进课堂的单 Skill / Workflow 案例库

---

## 参考资料

### 官方与主流一手资料

- Anthropic, Claude Code 产品页：<https://www.anthropic.com/product/claude-code>
- Anthropic, Claude Code 文档 Overview：<https://docs.anthropic.com/en/docs/claude-code/overview>
- Anthropic, Building effective agents：<https://www.anthropic.com/engineering/building-effective-agents>
- Anthropic, Equipping agents for the real world with Agent Skills：<https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills>
- Anthropic, Claude Code best practices：<https://www.anthropic.com/engineering/claude-code-best-practices>
- Anthropic, Effective context engineering for AI agents：<https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents>
- Anthropic, Claude Code auto mode：<https://www.anthropic.com/engineering/claude-code-auto-mode>
- Anthropic, Built a multi-agent research system：<https://www.anthropic.com/engineering/built-multi-agent-research-system>
- Claude Code Hooks：<https://docs.anthropic.com/en/docs/claude-code/hooks>
- Claude Code Sub-agents：<https://docs.anthropic.com/en/docs/claude-code/sub-agents>
- Claude Code Slash commands：<https://docs.anthropic.com/en/docs/claude-code/slash-commands>
- MCP 官方介绍：<https://modelcontextprotocol.io/introduction>

### 社区案例与赛事生态

- Addy Osmani, `agent-skills`：<https://github.com/addyosmani/agent-skills>
- Vercel, Introducing React Best Practices：<https://vercel.com/blog/introducing-react-best-practices>
- Agent Skills 开源标准/生态仓库：<https://github.com/agentskills/agentskills>
- SkillsBench：<https://www.skillsbench.ai/>
- Agent Skills '26 Workshop：<https://agentskills-workshop.github.io/>
- World AI Skills Championship：<https://www.wascskills.com/>
- OpenCSG, WAIC 2026 FutureTech / OPC 公告：<https://www.cnblogs.com/OpenCSG/articles/19696223>

### 社区观点（X / Twitter）

- Tobi Lütke（2025-06-18）：<https://x.com/tobi/status/1935365876365887708>
- Simon Willison（2025-08-09）：<https://x.com/simonw/status/1954433563767453733>
- Aakash Gupta（2026-01-14）：<https://x.com/aakashg0/status/1879035013101617307>
- 宝玉（2026-01-18）：<https://x.com/dotey/status/1880514412749482469>

---

*最后更新：2026-04-20*
