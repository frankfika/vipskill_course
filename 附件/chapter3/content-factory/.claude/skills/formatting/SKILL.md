# Skill: 排版发布

## 触发条件
当配图生成完成，`output/article.md` 已更新图片引用，`output/images/` 目录中有图片文件时触发。

## 输入
- 读取 `output/article.md`（已包含图片引用的完整文章）
- 读取 `output/images/` 目录中的所有图片
- 读取 `templates/format-template.md` 排版模板

## 执行步骤

1. **读取模板**：读取 `templates/format-template.md`，了解 HTML 排版规范。

2. **Markdown 转 HTML**：将 `output/article.md` 转换为 HTML 格式：
   - 标题转为对应的 h1-h4 标签
   - 段落转为 p 标签
   - 代码块转为带语法高亮的 pre > code 标签
   - 图片引用转为 img 标签，使用相对路径
   - 列表转为 ul/ol 标签

3. **套用模板**：将转换后的 HTML 内容嵌入模板：
   - 填充文章标题
   - 填充文章正文
   - 填充发布日期（当天日期）
   - 填充作者信息（AI 内容工厂）

4. **输出文件**：将最终 HTML 写入 `output/final.html`。

## 输出
- `output/final.html`：完整的、可直接在浏览器中打开的 HTML 文件

## 注意事项
- HTML 必须是自包含的（内联 CSS，不依赖外部样式表）
- 图片使用相对路径引用（`images/img_01.png`）
- 确保在主流浏览器中显示正常
- 代码块要有语法高亮（使用内联样式实现）
