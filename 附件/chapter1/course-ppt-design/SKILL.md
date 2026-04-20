---
name: pptx-to-html
description: >
  Convert PPTX presentations into beautiful, modern HTML slide decks with a Light Mode
  Silicon Valley minimal design system (white background, blue #3B82F6 primary, card-based
  layouts, scroll-snap navigation). Extracts ALL content from PPTX: text, images, videos,
  hyperlinks, and media — nothing is omitted. Use this skill whenever the user wants to:
  convert a PPTX/PPT to HTML, optimize or redesign a presentation as a web page, create
  an HTML version of slides, or improve the design of existing PPT content.

  Trigger on: pptx转html, ppt转html, pptx to html, 转换ppt, convert pptx, 优化ppt,
  ppt优化, 做一个更好的html, PPT转网页, 把ppt做成html, slides to html, presentation to web
---

# PPTX → HTML Slide Deck Converter

Convert PowerPoint presentations into polished, self-contained HTML slide decks. The result must look better than the original while preserving **every single piece of content**.

## Golden Rule: Never Drop Content

Every text paragraph, every image, every hyperlink, every embedded video from the PPTX MUST appear in the final HTML. This is the #1 failure mode — users will immediately notice missing links, images, or text. When in doubt, include it.

## Step-by-Step Workflow

### Step 1: Run the extraction script

Run the bundled extraction script to pull everything from the PPTX:

```bash
python3 ~/.claude/skills/course-ppt-design/scripts/extract_pptx.py "INPUT.pptx" OUTPUT_DIR
```

This script:
- Extracts all text, images (>500 bytes), hyperlinks (both text and shape-click), and media relationships
- Extracts video files from the PPTX zip archive
- Copies the Noto Sans SC font to the output directory
- Prints a per-slide content inventory
- Saves `extracted.json` with structured data

**Review the inventory output carefully.** It tells you exactly what each slide contains. You will use this as your checklist.

### Step 2: Read the CSS template and reference implementation

Two critical files to read before generating HTML:

1. **CSS template** (copy directly into `<style>` block):
   `~/.claude/skills/course-ppt-design/assets/template.css`

2. **Reference implementation** (study the layout patterns):
   `~/.claude/skills/course-ppt-design/references/ai_course_html_reference/index.html`

The CSS template contains the complete design system: variables, typography, cards, tags, image frames, comparisons, quote bars, timelines, pills, navigation, animations, and responsive breakpoints. Use it as-is — do not reinvent the styles.

### Step 3: Generate the HTML

Create `index.html` in the output directory. Structure:

```html
<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>TITLE</title>
<style>
  /* PASTE ENTIRE template.css HERE */
</style>
</head>
<body>

<nav class="slide-nav" id="slideNav"></nav>

<!-- One section per slide -->
<section class="slide" id="s1">
  <div class="slide-inner stagger">
    <!-- slide content -->
  </div>
  <span class="page-num">01 / NN</span>
</section>

<!-- ... more slides ... -->

<script>
/* PASTE navigation.js HERE — update slide count */
</script>
</body>
</html>
```

The navigation JS is at: `~/.claude/skills/course-ppt-design/assets/navigation.js`
Update the slide count in the `for` loop: `for (let i = 1; i <= TOTAL_SLIDES; i++)`

### Step 4: Choose layout per slide

Analyze each slide's content from `extracted.json` and pick the right layout:

| Content Pattern | Layout | Key Classes |
|---|---|---|
| Title + subtitle + speaker | Cover | `style="background:var(--bg-blue)"`, centered |
| Single big question | Question | Large centered h1, `.text-blue` / `.text-orange` |
| Multiple items (3-6) | Card grid | `.card-grid .card-grid-3`, colored `border-top: 3px solid` |
| Before/After comparison | VS layout | `.vs-container` + `.vs-divider` |
| "LIVE DEMO" text | Demo page | `background:var(--bg-page)`, `.tag-red` with pulse |
| Key quote/insight | Quote | `.quote-bar` |
| Chapter divider | Chapter | gradient background, `.tag-dark` CHAPTER badge |
| Sequential steps | Timeline | `.timeline` + `.timeline-step` + `.timeline-icon` |
| Side-by-side images | Compare | `.compare-pair` |
| Prompt/code text | Script block | `.script-block` |
| Closing | End page | `style="background:var(--bg-blue)"`, large The End |

### Step 5: Image rules (critical)

The most common source of user complaints. Follow exactly:

```html
<div class="img-frame">
  <img src="images/FILE.png" alt="DESC"
       style="width:100%; height:auto; display:block; max-height:340px; object-fit:contain;">
</div>
```

- **Always `object-fit: contain`** — never `cover` (cover crops images)
- **Always `max-height`** — prevent images from overflowing the viewport
- **Natural proportions** — let width:100% + height:auto handle it
- **Extract ALL images** — the extraction script skips <500 byte placeholders, everything else matters

### Step 6: Links and media

- **Text hyperlinks**: `<a href="URL" style="color:var(--blue-500);text-decoration:none;">TEXT</a>`
- **Shape click links**: Apply to the most visible element (heading, card title, etc.)
- **Videos**:
  ```html
  <div style="border-radius:12px;overflow:hidden;border:1px solid var(--border);max-width:480px;">
    <video src="images/media1.mp4" controls style="width:100%;display:block;" preload="metadata"></video>
  </div>
  ```
- **URL text in slides**: Keep full URL visible AND make it a clickable link

### Step 7: Verify completeness

Cross-check against the extraction inventory. For each slide confirm:
- [ ] All text blocks present (compare count AND compare each text string)
- [ ] All images present (compare count)
- [ ] All hyperlinks present and clickable (compare count)
- [ ] All media/videos embedded
- [ ] No content was reworded, simplified, or omitted
- [ ] Decorative elements preserved (dividers like "————", section labels like "任务说明：")

**Common omissions to watch for:**
- Decorative divider lines (e.g. "————————————") — include as styled `<div>` elements
- Section sub-labels (e.g. "任务说明：", "画布模板") — these are separate text blocks in the PPTX, don't merge or drop them
- Duplicate text entries (e.g. "Claude" appearing twice) — check if intentional in PPTX layout before deduplicating
- Text that looks like emoji-only entries (e.g. "🧠", "🔌") — these are tag/icon elements, must be represented

**Consistency checklist (match previous chapter outputs):**
- [ ] "The End" closing slide added (even if not in PPTX) — standard for all chapters
- [ ] CSS uses ONLY template.css classes — do NOT add custom CSS like `.level-bar`, `.card-grid-4`
- [ ] If new layout patterns are needed, compose them from existing classes (`.card`, `.num`, `.pill`, `.tag`, inline styles)
- [ ] Page numbers format: `XX / NN` where NN includes the added "The End" slide
- [ ] Navigation JS loop count matches total slides including "The End"

### Step 8: Preview

```bash
cd OUTPUT_DIR && python3 -m http.server 8765 &
open http://localhost:8765
```

Open in browser to verify navigation, images, and overall appearance.

## Component Reference

Read these from the reference implementation when needed:

| Component | How to Find |
|---|---|
| Cover page | Search `s1` in reference HTML |
| Card grid with numbers | Search `card-grid` + `num` |
| VS comparison | Search `vs-container` |
| LIVE DEMO page | Search `tag-red` |
| Quote bar | Search `quote-bar` |
| Timeline flow | Search `timeline` |
| Image display | Search `img-frame` |

## Files in This Skill

```
course-ppt-design/
├── SKILL.md                     ← You are here
├── scripts/
│   └── extract_pptx.py          ← Run this first to extract PPTX content
├── assets/
│   ├── template.css             ← Complete CSS design system (paste into <style>)
│   └── navigation.js            ← Slide navigation JS (paste into <script>)
└── references/
    ├── design-system.md         ← Full design specification document
    └── ai_course_html_reference/
        └── index.html           ← Complete working reference implementation
```

## Reference Implementation

Complete working example (bundled in skill directory, won't break if external files are moved/deleted):
`~/.claude/skills/course-ppt-design/references/ai_course_html_reference/index.html`

Read this file to understand exact HTML patterns for each slide type.
