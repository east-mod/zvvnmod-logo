#!/usr/bin/env python3
"""
zvvnmod — Neo-02 3-Column East-Tree using the EXACT deepest green sampled from
`contemporary/feishu_style_steppe_tree_icon_simplified_v2_1797598961956.jpg`:
  - Deepest steppe/leaf green: #209040 -> #14802C (core dominant #1C8834)
  - Reference sky blue:        #3C98E8 -> #2074C0 (and neo-02 #148DFF -> #0060DC)
  - Warm wood / reference bark:#E88628 (amber wood) & #8C4B24 -> #6E3616 (walnut bark)
Creates NEW files in `neo02-east-tree/` without overwriting ANY existing image!
"""

import os

OUT_DIR = "/home/zorigt/em_workplace/zvvnmod-logo/neo02-east-tree"
os.makedirs(OUT_DIR, exist_ok=True)


def svg_blue_bg(gid, bg_top, bg_bot, leaf_top, leaf_bot, trunk_top, trunk_bot, rim_white=False):
    rim_attr = ' stroke="#FFFFFF" stroke-width="10" stroke-linejoin="miter"' if rim_white else ""
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1024 1024" fill="none">
  <defs>
    <linearGradient id="{gid}_bg" x1="0" y1="0" x2="1024" y2="1024" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="{bg_top}"/>
      <stop offset="100%" stop-color="{bg_bot}"/>
    </linearGradient>
    <linearGradient id="{gid}_leaf" x1="668" y1="184" x2="800" y2="682" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="{leaf_top}"/>
      <stop offset="100%" stop-color="{leaf_bot}"/>
    </linearGradient>
    <linearGradient id="{gid}_trunk" x1="668" y1="682" x2="800" y2="840" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="{trunk_top}"/>
      <stop offset="100%" stop-color="{trunk_bot}"/>
    </linearGradient>
  </defs>
  <rect width="1024" height="1024" fill="url(#{gid}_bg)"/>
  <g fill="#FFFFFF">
    <!-- Column 1 -->
    <path d="M 224 248 L 356 184 V 544 L 224 608 Z"/>
    <path d="M 224 672 L 356 608 V 776 L 224 840 Z" opacity="0.56"/>
    <!-- Column 2 -->
    <path d="M 446 248 L 578 184 V 330 L 446 394 Z" opacity="0.70"/>
    <path d="M 446 458 L 578 394 V 776 L 446 840 Z"/>
    <!-- Column 3: Deepest Steppe Green Leaf + Warm Wood Trunk -->
    <path d="M 668 248 L 800 184 V 618 L 668 682 Z" fill="url(#{gid}_leaf)"{rim_attr}/>
    <path d="M 668 746 L 800 682 V 776 L 668 840 Z" fill="url(#{gid}_trunk)"/>
  </g>
</svg>'''


def svg_light_bg(gid, bg_top, bg_bot, blue_top, blue_bot, leaf_top, leaf_bot, trunk_top, trunk_bot):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1024 1024" fill="none">
  <defs>
    <linearGradient id="{gid}_bg" x1="0" y1="0" x2="0" y2="1024" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="{bg_top}"/>
      <stop offset="100%" stop-color="{bg_bot}"/>
    </linearGradient>
    <linearGradient id="{gid}_blue" x1="224" y1="184" x2="578" y2="840" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="{blue_top}"/>
      <stop offset="100%" stop-color="{blue_bot}"/>
    </linearGradient>
    <linearGradient id="{gid}_leaf" x1="668" y1="184" x2="800" y2="682" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="{leaf_top}"/>
      <stop offset="100%" stop-color="{leaf_bot}"/>
    </linearGradient>
    <linearGradient id="{gid}_trunk" x1="668" y1="682" x2="800" y2="840" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="{trunk_top}"/>
      <stop offset="100%" stop-color="{trunk_bot}"/>
    </linearGradient>
  </defs>
  <rect width="1024" height="1024" fill="url(#{gid}_bg)"/>
  <g>
    <!-- Columns 1–2: Clean Sky Blue -->
    <path d="M 224 248 L 356 184 V 544 L 224 608 Z" fill="url(#{gid}_blue)"/>
    <path d="M 224 672 L 356 608 V 776 L 224 840 Z" fill="url(#{gid}_blue)" opacity="0.34"/>
    <path d="M 446 248 L 578 184 V 330 L 446 394 Z" fill="url(#{gid}_blue)" opacity="0.44"/>
    <path d="M 446 458 L 578 394 V 776 L 446 840 Z" fill="url(#{gid}_blue)"/>
    <!-- Column 3: Reference Deepest Steppe Green Leaf + Wood Trunk -->
    <path d="M 668 248 L 800 184 V 618 L 668 682 Z" fill="url(#{gid}_leaf)"/>
    <path d="M 668 746 L 800 682 V 776 L 668 840 Z" fill="url(#{gid}_trunk)"/>
  </g>
</svg>'''


variants = [
    (
        "deep-01-white-amber-trunk",
        "Deep 01 / 纯白底 × 飞书最深绿叶 × 暖木树干（最协调通透·力荐！）",
        "深绿（#209040 → #14802C）在白底上零发闷、最接近参考图的高级清爽感：前两列取参考图晴空蓝（#3C98E8 → #1676D4），第三列用最深绿叶 + 原版暖木琥珀树干。",
        ["#FFFFFF", "#2B88DF", "#1C8834", "#E68A2E"],
        svg_light_bg(
            "dg1",
            bg_top="#FFFFFF", bg_bot="#F4F7FA",
            blue_top="#3696EC", blue_bot="#1372D2",
            leaf_top="#209040", leaf_bot="#14802C",
            trunk_top="#F4AA5A", trunk_bot="#D97D24",
        ),
    ),
    (
        "deep-02-white-walnut-trunk",
        "Deep 02 / 纯白底 × 100% 飞书原图吸色（最深绿 + 深胡桃木干）",
        "完整 1:1 吸取参考图的全部三色：天空蓝（#3C98E8 → #2074C0）+ 最深绿叶（#209040 → #14802C）+ 参考图原色树干棕（#8C4B24 → #6E3616），浑然天成。",
        ["#FFFFFF", "#2E86D4", "#1C8834", "#7C401C"],
        svg_light_bg(
            "dg2",
            bg_top="#FFFFFF", bg_bot="#F6F7F9",
            blue_top="#3C98E8", blue_bot="#2074C0",
            leaf_top="#209040", leaf_bot="#14802C",
            trunk_top="#8E4D26", trunk_bot="#6E3516",
        ),
    ),
    (
        "deep-03-blue-bg-direct",
        "Deep 03 / 原晴空蓝底 × 最深绿叶（直涂版）",
        "保留原版 neo-02 晴空蓝底（#148DFF → #0060DC）与纯白前两列，第三列直接应用参考图最深绿（#209040 → #14802C）+ 暖琥珀树干。",
        ["#148DFF", "#FFFFFF", "#1C8834", "#E88628"],
        svg_blue_bg(
            "dg3",
            bg_top="#148DFF", bg_bot="#0060DC",
            leaf_top="#209040", leaf_bot="#14802C",
            trunk_top="#FFBA63", trunk_bot="#E88628",
            rim_white=False,
        ),
    ),
    (
        "deep-04-light-sky-blue-bg",
        "Deep 04 / 浅晴空蓝底 × 最深绿叶（蓝底提亮校准版）",
        "为了解决深绿贴在深蓝底上明度接近略偏暗的问题，把蓝底微调为更通透的「草原天蓝（#46A8FF → #167AE6）」，让最深绿（#209040 → #14802C）在蓝底上依然边界锐利、不发闷。",
        ["#3094F4", "#FFFFFF", "#1C8834", "#F09738"],
        svg_blue_bg(
            "dg4",
            bg_top="#46A8FF", bg_bot="#147AE6",
            leaf_top="#209040", leaf_bot="#14802C",
            trunk_top="#FFC06B", trunk_bot="#E88424",
            rim_white=False,
        ),
    ),
]

for slug, title, desc, swatches, svg_code in variants:
    with open(os.path.join(OUT_DIR, f"neo-02-{slug}.svg"), "w", encoding="utf-8") as f:
        f.write(svg_code)

cards_html = []
for slug, title, desc, swatches, svg_code in variants:
    sw_html = "".join(f'<span class="sw"><i style="background:{c}"></i>{c}</span>' for c in swatches)
    cards_html.append(f'''
    <article class="card">
      <div class="head">
        <div class="title">{title}</div>
        <div class="desc">{desc}</div>
        <div class="swatches">{sw_html}</div>
      </div>
      <div class="row">
        <div class="hero-col">
          <div class="sq hero-sq">{svg_code}</div>
          <span class="cap">1024px · Pure SVG</span>
        </div>
        <div class="right-col">
          <div class="wall lw">
            <span class="wtag">iOS 浅色桌面同框</span>
            <div class="dock">
              <div class="slot"><div class="sq sm-sq">{svg_code}</div><span>zvvnmod</span></div>
              <div class="slot"><div class="peer p-notion">N</div><span>Notion</span></div>
              <div class="slot"><div class="peer p-linear"><i></i></div><span>Linear</span></div>
              <div class="slot"><div class="peer p-books"><i></i></div><span>图书</span></div>
            </div>
          </div>
          <div class="wall dw">
            <span class="wtag">iOS 深色桌面同框</span>
            <div class="dock">
              <div class="slot"><div class="sq sm-sq">{svg_code}</div><span>zvvnmod</span></div>
              <div class="slot"><div class="peer p-notion">N</div><span>Notion</span></div>
              <div class="slot"><div class="peer p-linear"><i></i></div><span>Linear</span></div>
              <div class="slot"><div class="peer p-books"><i></i></div><span>图书</span></div>
            </div>
          </div>
          <div class="site-strip">
            <div class="mini-nav light-n">
              <div class="sq xs-sq">{svg_code}</div>
              <b>ZvvnMod</b>
            </div>
            <div class="mini-nav dark-n">
              <div class="sq xs-sq">{svg_code}</div>
              <b>ZvvnMod</b>
            </div>
            <div class="m-scales">
              <div class="sq s34">{svg_code}</div>
              <div class="circ s34">{svg_code}</div>
            </div>
          </div>
        </div>
      </div>
    </article>
    ''')

html = f'''<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>zvvnmod — Neo-02 三列 × 参考图最深绿（#209040 → #14802C）专题</title>
<style>
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  body {{
    font-family: -apple-system, BlinkMacSystemFont, "SF Pro Display", "Inter", "PingFang SC", sans-serif;
    background: #eff0ed;
    color: #151619;
    padding: 36px 34px 52px;
    -webkit-font-smoothing: antialiased;
  }}
  .top {{
    max-width: 1380px; margin: 0 auto 24px;
    display: flex; justify-content: space-between; align-items: flex-end;
    border-bottom: 1px solid #d9dad4; padding-bottom: 16px;
  }}
  .top h1 {{ font-size: 24px; font-weight: 650; letter-spacing: -0.025em; }}
  .top p {{ font-size: 13px; color: #646872; margin-top: 5px; }}
  .meta {{ font-size: 11px; color: #828691; letter-spacing: 0.08em; text-transform: uppercase; }}

  .grid {{
    max-width: 1380px; margin: 0 auto;
    display: grid; grid-template-columns: 1fr 1fr; gap: 22px;
  }}
  .card {{
    background: #ffffff; border: 1px solid #e3e4de; border-radius: 18px;
    padding: 22px 24px 24px; box-shadow: 0 1px 3px rgba(0,0,0,0.03);
  }}
  .head {{ margin-bottom: 16px; }}
  .title {{ font-size: 15.5px; font-weight: 650; letter-spacing: -0.01em; }}
  .desc {{ font-size: 12.2px; color: #656974; margin-top: 4px; line-height: 1.48; }}
  .swatches {{ display: flex; gap: 8px; margin-top: 8px; flex-wrap: wrap; }}
  .sw {{
    display: inline-flex; align-items: center; gap: 5px;
    font-size: 10.5px; font-family: ui-monospace, monospace;
    color: #555a64; background: #f4f5f7; padding: 2px 7px; border-radius: 6px;
  }}
  .sw i {{ width: 10px; height: 10px; border-radius: 3px; display: inline-block; border: 1px solid rgba(0,0,0,0.12); }}

  .row {{ display: grid; grid-template-columns: 166px 1fr; gap: 18px; align-items: center; }}
  .hero-col {{ display: flex; flex-direction: column; align-items: center; gap: 9px; }}
  .sq {{
    overflow: hidden; border-radius: 22.5%;
    box-shadow: 0 12px 28px rgba(0,0,0,0.14), 0 1px 3px rgba(0,0,0,0.08), inset 0 0 0 0.5px rgba(0,0,0,0.08);
    flex-shrink: 0;
  }}
  .sq svg, .circ svg {{ display: block; width: 100%; height: 100%; }}
  .hero-sq {{ width: 158px; height: 158px; }}
  .cap {{ font-size: 10.5px; color: #878c96; font-weight: 500; }}

  .right-col {{ display: flex; flex-direction: column; gap: 10px; }}
  .wall {{ border-radius: 14px; padding: 11px 14px 9px; position: relative; }}
  .lw {{ background: linear-gradient(135deg, #e9eff8 0%, #f5efe7 55%, #e8f2ec 100%); border: 1px solid #e1e5ed; }}
  .dw {{ background: linear-gradient(135deg, #141822 0%, #1b1725 55%, #10151d 100%); }}
  .wtag {{ position: absolute; top: 6px; right: 10px; font-size: 8.5px; font-weight: 700; opacity: 0.45; }}
  .dw .wtag {{ color: #fff; }}

  .dock {{ display: flex; gap: 16px; margin-top: 5px; }}
  .slot {{ display: flex; flex-direction: column; align-items: center; gap: 4px; }}
  .slot span {{ font-size: 10px; font-weight: 500; color: #22262e; }}
  .dw .slot span {{ color: #eef1f7; }}
  .sm-sq {{ width: 52px; height: 52px; box-shadow: 0 4px 10px rgba(0,0,0,0.16); }}

  .peer {{
    width: 52px; height: 52px; border-radius: 22.5%; opacity: 0.62;
    display: flex; align-items: center; justify-content: center; font-weight: 800; font-size: 22px;
  }}
  .p-notion {{ background: #ffffff; color: #1a1a1a; border: 1.5px solid rgba(0,0,0,0.14); font-family: Georgia, serif; }}
  .p-linear {{ background: linear-gradient(135deg, #2b2f42, #181a24); }}
  .p-linear i {{ display: block; width: 24px; height: 24px; border-radius: 50%; background: linear-gradient(135deg, #7e8ce0 50%, #4b55a8 50%); }}
  .p-books {{ background: linear-gradient(135deg, #ff9933, #ee6c1e); }}
  .p-books i {{ display: block; width: 24px; height: 18px; border-radius: 3px; background: rgba(255,255,255,0.88); }}

  .site-strip {{ display: grid; grid-template-columns: 1fr 1fr auto; gap: 8px; align-items: center; }}
  .mini-nav {{
    height: 38px; border-radius: 10px; padding: 0 10px;
    display: flex; align-items: center; gap: 7px; font-size: 11.5px;
  }}
  .light-n {{ background: #ffffff; border: 1px solid #e6e8ee; color: #0084ff; }}
  .dark-n {{ background: #1c1d20; border: 1px solid #2b2d34; color: #4a9eff; }}
  .mini-nav b {{ font-family: ui-monospace, monospace; font-weight: 700; }}
  .xs-sq {{ width: 22px; height: 22px; border-radius: 6px; box-shadow: 0 1px 3px rgba(0,0,0,0.12); }}
  .m-scales {{ display: flex; gap: 8px; align-items: center; padding-left: 2px; }}
  .s34 {{ width: 34px; height: 34px; box-shadow: 0 2px 6px rgba(0,0,0,0.12); }}
  .circ {{ border-radius: 50%; overflow: hidden; flex-shrink: 0; }}
</style>
</head>
<body>
  <header class="top">
    <div>
      <h1>zvvnmod — Neo-02 三列 × 参考图最深绿（#209040 → #14802C）</h1>
      <p>精确吸色自 feishu_style_steppe_tree_icon_simplified_v2_1797598961956.jpg 最深绿（核心 #1C8834 / #209040 → #14802C），对比白底与蓝底 4 种协调落位（未覆盖旧图）</p>
    </div>
    <div class="meta">4 DEEP-GREEN VARIANTS · PURE SVG</div>
  </header>
  <main class="grid">
    {"".join(cards_html)}
  </main>
</body>
</html>'''

with open(os.path.join(OUT_DIR, "neo02-deep-green-showcase.html"), "w", encoding="utf-8") as f:
    f.write(html)

print("Generated 4 deep-green Neo-02 SVGs and board in:", OUT_DIR)
