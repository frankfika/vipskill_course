# Skill: 配图生成

## 触发条件
当内容写作完成，`output/article.md` 文件已生成时触发。

## 输入
- 读取 `output/article.md` 中的文章内容
- 识别所有 `[IMAGE: 描述]` 标记

## 执行步骤

1. **分析配图需求**：读取文章，找到所有 `[IMAGE: 描述]` 标记，提取每个标记的描述文字。

2. **生成图片 Prompt**：为每个配图需求生成适合 AI 图片生成的英文 prompt：
   - 风格统一：科技感、扁平化插画风格
   - 配色方案：蓝紫色调为主，白色背景
   - 尺寸：16:9 横版
   - 每个 prompt 包含：主体描述 + 风格描述 + 技术参数

3. **调用图片生成**：运行 `scripts/gen_image.py` 脚本：
   ```bash
   cd ~/content-factory
   python scripts/gen_image.py --prompt "生成的prompt" --output "output/images/img_01.png"
   ```
   为每个 `[IMAGE: 描述]` 标记生成对应的图片。

4. **更新文章引用**：将文章中的 `[IMAGE: 描述]` 替换为实际的图片 Markdown 引用：
   ```markdown
   ![描述](images/img_01.png)
   ```

## 输出
- 图片文件保存到 `output/images/` 目录
- 更新 `output/article.md` 中的图片引用

## 注意事项
- 如果图片生成 API 不可用，使用占位图片（placeholder）
- 图片文件名使用 img_01.png、img_02.png 递增命名
- 确保生成的图片与文章内容相关
