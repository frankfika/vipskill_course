# AI 内容工厂 — 第三节课配套代码

> 多 Skill 编排实战项目：输入一个主题关键词，自动输出一篇完整排版的 HTML 文章。

## 项目结构

```
content-factory/
├── .claude/skills/
│   ├── SKILL.md                          ← 主编排 Skill（项目大脑）
│   ├── topic-research/SKILL.md           ← Skill 1: 选题分析
│   ├── content-writing/SKILL.md          ← Skill 2: 内容写作
│   ├── image-generation/SKILL.md         ← Skill 3: 配图生成
│   └── formatting/SKILL.md               ← Skill 4: 排版发布
├── scripts/
│   └── gen_image.py                      ← 配图生成脚本（SVG占位 / DALL-E API）
├── templates/
│   └── format-template.md                ← HTML 排版规范模板
├── output/                               ← 所有产出物（示例已预生成）
│   ├── topic.md                          ← 选题分析报告（中间产物）
│   ├── article.md                        ← 完整 Markdown 文章（中间产物）
│   ├── images/
│   │   ├── img_01.svg                    ← 配图占位图
│   │   ├── img_02.svg
│   │   └── img_03.svg
│   └── final.html                        ← 最终排版 HTML（最终产物）
└── README.md                             ← 本文件
```

## 快速开始

### 1. 查看示例输出

不需要任何配置，直接打开浏览器看效果：

```bash
open output/final.html
```

### 2. 从零跑一遍完整流程

```bash
cd ~/content-factory
claude "启动内容工厂，主题：Rust 异步编程入门"
```

Claude Code 会按顺序执行四个 Skill：
1. 选题分析 → `output/topic.md`
2. 内容写作 → `output/article.md`
3. 配图生成 → `output/images/*.svg`
4. 排版发布 → `output/final.html`

### 3. 单独测试某个 Skill

```bash
# 只跑选题分析
claude "使用 topic-research skill，分析主题：Rust 异步编程"

# 只跑配图脚本
python3 scripts/gen_image.py --prompt "async programming concept" --output output/images/test.svg
```

## 数据流

```
用户输入: "Rust 异步编程入门"
    │
    ▼
[Skill 1: 选题分析] ──→ output/topic.md
    │                    （标题、读者画像、结构建议）
    ▼
[Skill 2: 内容写作] ──→ output/article.md
    │                    （完整文章 + [IMAGE: 描述] 标记）
    ▼
[Skill 3: 配图生成] ──→ output/images/img_*.svg
    │                    （占位图或 DALL-E 真实图片）
    │                    + 更新 article.md 图片引用
    ▼
[Skill 4: 排版发布] ──→ output/final.html
                         （自包含 HTML，浏览器直接打开）
```

## 各文件说明

| 文件 | 作用 | 课程对应段落 |
|------|------|-------------|
| `.claude/skills/SKILL.md` | 主编排，定义四步工作流顺序和完成标志 | 2.6 编写主编排 Skill |
| `topic-research/SKILL.md` | 关键词扩展 → 热度评估 → 选题确定 | 2.2 搭建 Skill 1 |
| `content-writing/SKILL.md` | 读选题 → 生成大纲 → 逐段撰写 → 质量检查 | 2.3 搭建 Skill 2 |
| `image-generation/SKILL.md` | 扫描 IMAGE 标记 → 生成 prompt → 调脚本 → 回填引用 | 2.4 搭建 Skill 3 |
| `formatting/SKILL.md` | Markdown → HTML → 套模板 → 输出 | 2.5 搭建 Skill 4 |
| `scripts/gen_image.py` | 有 API Key 调 DALL-E，没有则生成 SVG 占位图 | 2.4 配图脚本 |
| `templates/format-template.md` | HTML 样式规范（字体、配色、代码高亮） | 2.5 排版模板 |
| `output/topic.md` | 示例：选题分析报告 | 运行结果 |
| `output/article.md` | 示例：完整 Markdown 文章 | 运行结果 |
| `output/final.html` | 示例：最终排版 HTML | 运行结果 |

## Skill 间通信约定

- 数据通过文件传递，不依赖内存状态
- `[IMAGE: 描述]` 标记是内容写作和配图生成之间的"接口协议"
- 每个 Skill 的输出格式在 SKILL.md 中明确定义
- 主编排 Skill 通过检查文件存在性和内容来判断每步是否完成

## 进阶玩法

- 设置 `OPENAI_API_KEY` 环境变量，配图脚本会自动调用 DALL-E 生成真实图片
- 修改 `format-template.md` 自定义排版风格
- 添加第 5 个 Skill（如"社交媒体摘要"）扩展工作流
- 用 Subagent 模式并行生成中英文版本
