# AI Course PPT → HTML 设计规范

## 模板来源
- 参考模板：`/Users/fangchen/Desktop/课程录制事件/AI_Course_(LightStyle)-ppt模版.pptx`
- 成品示例：`/Users/fangchen/Desktop/课程录制事件/最终ppt/ai_course_html/index.html`

## 设计风格：Light Mode 硅谷极简风

### 配色体系
```
背景色：
  --bg: #FFFFFF          (主背景)
  --bg-page: #F8FAFC     (页面底色/demo页背景)
  --bg-blue: #EFF6FF     (蓝色浅底/封面/章节页)
  --bg-purple: #FDF4FF   (紫色浅底)
  --bg-green: #ECFDF5    (绿色浅底)
  --bg-pink: #FCE7F3     (粉色浅底)
  --bg-gray: #F9FAFB     (灰色浅底)
  --bg-dark: #111827     (深色标签)

主色：
  --blue-500: #3B82F6    (主蓝)
  --blue-600: #2563EB    (深蓝/链接)
  --blue-700: #1D4ED8

辅助色（用于序号/标签/卡片顶边）：
  --purple-500: #9333EA
  --pink-500: #DB2777
  --green-500: #059669
  --red-500: #EF4444
  --orange-500: #F97316

文字色：
  --text-900: #111827    (标题)
  --text-700: #374151    (正文)
  --text-500: #6B7280    (辅助文字)
  --text-400: #9CA3AF    (提示/标签)

边框/阴影：
  --border: #E5E7EB
  --border-light: #F3F4F6
  --shadow-sm: 0 1px 2px rgba(0,0,0,0.05)
  --shadow-md: 0 4px 6px -1px rgba(0,0,0,0.07)
  --radius: 16px / --radius-sm: 12px
```

### 字体
- 中文：Noto Sans SC（本地文件 `NotoSansSC-Variable.ttf`）
- 英文：-apple-system, SF Pro Display, BlinkMacSystemFont
- 字重：标题 700-800, 正文 400-500

### 页面布局
- 每页 = 一个 `<section class="slide">` 全屏区块
- `min-height: 100vh` + `scroll-snap-type: y mandatory`
- 内容区 `width: min(1200px, 90vw)`
- 右侧导航圆点 + 键盘 ↑↓/空格翻页
- 右下角页码 `XX / NN`

### 组件规范

#### 标签 (tag)
- 小圆角药丸：`padding: 5px 14px; border-radius: 8px; font-size: 0.78rem`
- 颜色变体：tag-blue, tag-purple, tag-green, tag-pink, tag-dark
- LIVE DEMO 标签：红色 + 脉冲动画圆点

#### 卡片 (card)
- 白底 + 1px border + shadow-sm
- 圆角 16px
- hover 效果：shadow-md + translateY(-1px)
- 彩色顶边条：`border-top: 3px solid var(--color)`

#### 序号圆块 (num)
- 36x36px 圆角方块，白色数字
- 颜色跟随卡片主题色

#### 图片框 (img-frame)
- 圆角 12px + 1px border + bg-gray
- 图片 `width:100%; height:auto; object-fit:contain`（不裁切完整显示）
- 大图加 `max-height` 限制

#### 对比布局 (vs-container)
- 三列网格：内容 | 分割线 | 内容
- VS 分割线带文字标签

#### 引用条 (quote-bar)
- 左侧 4px 渐变竖线（blue → purple）
- 用于金句/核心观点页

#### 时间线 (timeline)
- 横向排列 flex
- 每步有图标圆块 + 连接线

### 页面类型

1. **封面页**：蓝色浅底 + Logo + 课程编号药丸 + 大标题 + 副标题 + 讲师
2. **提问页**：居中大号文字 + 高亮关键词
3. **数据页**：左右分栏或图片 + 统计数字
4. **工具卡片页**：3×2 网格卡片 + 彩色顶边
5. **对比页**：VS 双栏布局（红 vs 绿）
6. **LIVE DEMO 页**：bg-page 灰底 + 红色脉冲标签 + prompt 卡片
7. **图片对比页**：左右两图 + 年份标签
8. **金句页**：引用条 + 大号文字
9. **章节标题页**：渐变浅底 + CHAPTER 标签
10. **流程时间线页**：横向图标 + 连接线
11. **结尾页**：蓝色浅底 + 大号 The End

### 内容迁移规范
- **图片**：从PPTX提取所有图片（包含背景），完整显示不裁切
- **链接**：提取所有text hyperlink和shape click hyperlink
- **视频**：从PPTX zip中提取media文件，用 `<video>` 标签嵌入
- **提示词/代码**：放在 `script-block` 样式块中（灰底圆角框）
- **所有文字内容都必须保留**，不可简化或省略

### 动画
- 入场动画：`fadeUp` 0.5s，子元素 stagger 延迟 0.08s
- 卡片 hover：`translateY(-1px)` + shadow 加深
- LIVE DEMO 标签：红色脉冲 `pulse-live` 动画
