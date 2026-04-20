# Skill: AI 内容工厂（主编排）

## 描述
AI 内容工厂是一个多 Skill 编排系统，输入一个主题关键词，自动完成从选题分析到排版发布的完整内容生产流程。

## 触发条件
当用户说"启动内容工厂"、"生成一篇关于 XXX 的文章"或类似意图时触发。

## 输入
- 用户提供的主题关键词

## 工作流编排

按以下顺序依次执行四个子 Skill，每个 Skill 的输出是下一个的输入：

### 第一步：选题分析
- 调用 `.claude/skills/topic-research/` Skill
- 输入：用户提供的主题关键词
- 输出：`output/topic.md`（选题分析报告）
- 完成标志：`output/topic.md` 文件已生成且包含"最终选题"章节

### 第二步：内容写作
- 调用 `.claude/skills/content-writing/` Skill
- 输入：读取 `output/topic.md`
- 输出：`output/article.md`（完整 Markdown 文章）
- 完成标志：`output/article.md` 文件已生成且字数超过 2000 字

### 第三步：配图生成
- 调用 `.claude/skills/image-generation/` Skill
- 输入：读取 `output/article.md` 中的 `[IMAGE: ...]` 标记
- 输出：`output/images/` 目录中的图片文件 + 更新 `output/article.md` 的图片引用
- 完成标志：`output/images/` 目录中有图片文件，`output/article.md` 中无 `[IMAGE: ...]` 标记

### 第四步：排版发布
- 调用 `.claude/skills/formatting/` Skill
- 输入：读取 `output/article.md` + `output/images/` + `templates/format-template.md`
- 输出：`output/final.html`（完整排版的 HTML 文件）
- 完成标志：`output/final.html` 文件已生成

## 完成后操作
1. 输出最终文件路径：`output/final.html`
2. 报告各步骤执行状态
3. 提示用户可以用浏览器打开 `output/final.html` 查看效果

## 错误处理
- 如果某一步失败，报告失败原因和已完成的步骤
- 保留已生成的中间文件，方便用户从断点继续
- 建议用户检查对应子 Skill 的配置
