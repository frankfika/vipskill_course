# 排版模板规范

## HTML 结构

生成的 HTML 文件应遵循以下结构：

```html
<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{{TITLE}}</title>
    <style>
        /* 内联样式 */
    </style>
</head>
<body>
    <article class="post">
        <header>
            <h1>{{TITLE}}</h1>
            <div class="meta">
                <span class="date">{{DATE}}</span>
                <span class="author">{{AUTHOR}}</span>
            </div>
        </header>
        <div class="content">
            {{CONTENT}}
        </div>
        <footer>
            <p>由 AI 内容工厂自动生成</p>
        </footer>
    </article>
</body>
</html>
```

## 样式规范

- 最大宽度：800px，居中显示
- 字体：-apple-system, "Noto Sans SC", sans-serif
- 正文字号：16px，行高 1.8
- 标题颜色：#1a1a2e
- 正文颜色：#333333
- 链接颜色：#667eea
- 代码块背景：#f8f9fa，圆角 8px
- 图片：最大宽度 100%，圆角 8px，居中显示
- 响应式：移动端 padding 调整为 16px

## 代码高亮配色

- 关键字：#d73a49
- 字符串：#032f62
- 注释：#6a737d
- 函数名：#6f42c1
- 数字：#005cc5
