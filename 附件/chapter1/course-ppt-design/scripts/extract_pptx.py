#!/usr/bin/env python3
"""
Extract ALL content from a PPTX file: text, images, hyperlinks, media.
Usage: python extract_pptx.py input.pptx output_dir
"""
import sys, os, json, zipfile
from pptx import Presentation

def extract(pptx_path, output_dir):
    os.makedirs(os.path.join(output_dir, 'images'), exist_ok=True)
    prs = Presentation(pptx_path)
    total_slides = len(prs.slides)
    slides_data = []

    for i, slide in enumerate(prs.slides):
        slide_info = {
            'slide_num': i + 1,
            'texts': [],
            'images': [],
            'links': [],
            'media': []
        }

        for shape in slide.shapes:
            # --- TEXT ---
            if shape.has_text_frame:
                for para in shape.text_frame.paragraphs:
                    if para.text.strip():
                        slide_info['texts'].append(para.text.strip())
                    # Text hyperlinks
                    for run in para.runs:
                        if run.hyperlink and run.hyperlink.address:
                            slide_info['links'].append({
                                'type': 'text',
                                'text': run.text,
                                'url': run.hyperlink.address
                            })

            # --- SHAPE CLICK HYPERLINKS ---
            if shape.click_action and shape.click_action.hyperlink and shape.click_action.hyperlink.address:
                slide_info['links'].append({
                    'type': 'shape_click',
                    'shape': shape.name,
                    'url': shape.click_action.hyperlink.address
                })

            # --- IMAGES ---
            if hasattr(shape, 'image'):
                try:
                    img = shape.image
                    blob = img.blob
                    if len(blob) < 500:
                        continue  # Skip tiny placeholders
                    ext = img.content_type.split('/')[-1]
                    if ext == 'jpeg':
                        ext = 'jpg'
                    fname = f"slide{i+1}_{shape.name.replace(' ', '_').replace('/', '_')}.{ext}"
                    fpath = os.path.join(output_dir, 'images', fname)
                    with open(fpath, 'wb') as f:
                        f.write(blob)
                    slide_info['images'].append({
                        'name': shape.name,
                        'file': f"images/{fname}",
                        'size': len(blob),
                        'content_type': img.content_type
                    })
                except Exception as e:
                    print(f"  WARN: skip image {shape.name} on slide {i+1}: {e}")

        # --- MEDIA (video/audio) via relationships ---
        for rel in slide.part.rels.values():
            reltype = str(rel.reltype).lower()
            if 'video' in reltype or 'media' in reltype:
                target = rel.target_ref
                if target not in [m['target'] for m in slide_info['media']]:
                    slide_info['media'].append({
                        'type': reltype,
                        'target': target
                    })

        slides_data.append(slide_info)

    # --- EXTRACT VIDEOS from zip ---
    video_files = []
    with zipfile.ZipFile(pptx_path, 'r') as z:
        for name in z.namelist():
            if 'media' in name and any(name.lower().endswith(ext) for ext in ['.mp4', '.mov', '.avi', '.webm', '.m4v']):
                basename = os.path.basename(name)
                target = os.path.join(output_dir, 'images', basename)
                with open(target, 'wb') as f:
                    f.write(z.read(name))
                video_files.append(f"images/{basename}")
                print(f"  VIDEO: {basename} ({os.path.getsize(target)} bytes)")

    # --- COPY FONT ---
    font_src = os.path.expanduser('~/Library/Fonts/NotoSansSC-Variable.ttf')
    font_dst = os.path.join(output_dir, 'NotoSansSC.ttf')
    if os.path.exists(font_src) and not os.path.exists(font_dst):
        import shutil
        shutil.copy2(font_src, font_dst)
        print(f"  FONT: copied NotoSansSC-Variable.ttf")

    # --- PRINT INVENTORY ---
    print(f"\n{'='*60}")
    print(f"PPTX CONTENT INVENTORY: {total_slides} slides")
    print(f"{'='*60}")
    total_texts = total_images = total_links = total_media = 0
    for s in slides_data:
        t, im, l, m = len(s['texts']), len(s['images']), len(s['links']), len(s['media'])
        total_texts += t; total_images += im; total_links += l; total_media += m
        print(f"  Slide {s['slide_num']:2d}: {t:2d} texts, {im:2d} images, {l:2d} links, {m:2d} media")
    print(f"{'='*60}")
    print(f"  TOTAL: {total_texts} texts, {total_images} images, {total_links} links, {total_media} media, {len(video_files)} video files")

    # --- SAVE JSON ---
    result = {
        'total_slides': total_slides,
        'slides': slides_data,
        'video_files': video_files
    }
    json_path = os.path.join(output_dir, 'extracted.json')
    with open(json_path, 'w', encoding='utf-8') as f:
        json.dump(result, f, ensure_ascii=False, indent=2)
    print(f"\n  Saved: {json_path}")
    return result

if __name__ == '__main__':
    if len(sys.argv) < 3:
        print("Usage: python extract_pptx.py <input.pptx> <output_dir>")
        sys.exit(1)
    extract(sys.argv[1], sys.argv[2])
