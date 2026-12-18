#!/usr/bin/env python3
"""
zvvnmod — Neo-02 3-Column Pure Blue & Deep-Green Series (ZERO Brown / Yellow / Amber)
Strictly uses:
  - Sky Blue & Soft Light Blue (#3696EC -> #1372D2 + translucent light-blue tints)
  - Deepest Steppe Green from user's Feishu reference (#209040 -> #14802C, plus mid leaf #38A854)
Does NOT overwrite any existing files!
"""

import os

OUT_DIR = "/home/zorigt/em_workplace/zvvnmod-logo/neo02-blue-green"
os.makedirs(OUT_DIR, exist_ok=True)


def make_white_bg_svg(gid, c3_top_fill, c3_bot_fill, c3_bot_op="1", extra_defs=""):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1024 1024" fill="none">
  <defs>
    <linearGradient id="{gid}_bg" x1="0" y1="0" x2="0" y2="1024" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#FFFFFF"/>
      <stop offset="100%" stop-color="#F4F7FA"/>
    </linearGradient>
    <linearGradient id="{gid}_blue" x1="224" y1="184" x2="578" y2="840" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#3696EC"/>
      <stop offset="100%" stop-color="#1372D2"/>
    </linearGradient>
    <linearGradient id="{gid}_dgreen" x1="668" y1="184" x2="800" y2="682" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#209040"/>
      <stop offset="100%" stop-color="#14802C"/>
    </linearGradient>
    {extra_defs}
  </defs>
  <rect width="1024" height="1024" fill="url(#{gid}_bg)"/>
  <g>
    <!-- Column 1 (Sky Blue + Soft Light Blue) -->
    <path d="M 224 248 L 356 184 V 544 L 224 608 Z" fill="url(#{gid}_blue)"/>
    <path d="M 224 672 L 356 608 V 776 L 224 840 Z" fill="url(#{gid}_blue)" opacity="0.34"/>
    <!-- Column 2 (Soft Light Blue + Sky Blue) -->
    <path d="M 446 248 L 578 184 V 330 L 446 394 Z" fill="url(#{gid}_blue)" opacity="0.42"/>
    <path d="M 446 458 L 578 394 V 776 L 446 840 Z" fill="url(#{gid}_blue)"/>
    <!-- Column 3 (East / Pure Green & Blue Harmony) -->
    <path d="M 668 248 L 800 184 V 618 L 668 682 Z" fill="{c3_top_fill}"/>
    <path d="M 668 746 L 800 682 V 776 L 668 840 Z" fill="{c3_bot_fill}" opacity="{c3_bot_op}"/>
  </g>
</svg>'''


bg_01 = make_white_bg_svg(
    "bg1",
    c3_top_fill="url(#bg1_dgreen)",
    c3_bot_fill="url(#bg1_dgreen)",
    c3_bot_op="0.34",
)

bg_02 = make_white_bg_svg(
    "bg2",
    c3_top_fill="url(#bg2_dgreen)",
    c3_bot_fill="url(#bg2_blue)",
    c3_bot_op="0.34",
)

bg_03 = make_white_bg_svg(
    "bg3",
    c3_top_fill="url(#bg3_mgreen)",
    c3_bot_fill="url(#bg3_rootgreen)",
    c3_bot_op="1",
    extra_defs='''<linearGradient id="bg3_mgreen" x1="668" y1="184" x2="800" y2="682" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#38A854"/>
      <stop offset="100%" stop-color="#209040"/>
    </linearGradient>
    <linearGradient id="bg3_rootgreen" x1="668" y1="682" x2="800" y2="840" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#197F32"/>
      <stop offset="100%" stop-color="#0F6323"/>
    </linearGradient>''',
)

# BG 04: Pure White + Soft Sky Blue + Deep Green on an airy Light-Blue tinted white-sky card OR Solid Sky Blue canvas!
# Let's make BG 04 solid Sky Blue (#3FA4FF -> #1278E6) with crisp White + Soft Ice Blue + Deep Steppe Green (zero brown/yellow)!
bg_04 = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1024 1024" fill="none">
  <defs>
    <linearGradient id="bg4_bg" x1="0" y1="0" x2="1024" y2="1024" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#42A6FF"/>
      <stop offset="100%" stop-color="#1278E6"/>
    </linearGradient>
    <linearGradient id="bg4_dgreen" x1="668" y1="184" x2="800" y2="682" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#209040"/>
      <stop offset="100%" stop-color="#14802C"/>
    </linearGradient>
  </defs>
  <rect width="1024" height="1024" fill="url(#bg4_bg)"/>
  <g fill="#FFFFFF">
    <!-- Column 1 -->
    <path d="M 224 248 L 356 184 V 544 L 224 608 Z"/>
    <path d="M 224 672 L 356 608 V 776 L 224 840 Z" opacity="0.46"/>
    <!-- Column 2 -->
    <path d="M 446 248 L 578 184 V 330 L 446 394 Z" opacity="0.56"/>
    <path d="M 446 458 L 578 394 V 776 L 446 840 Z"/>
    <!-- Column 3: Deep Steppe Green + Crisp Translucent White/Light-Blue bottom -->
    <path d="M 668 248 L 800 184 V 618 L 668 682 Z" fill="url(#bg4_dgreen)"/>
    <path d="M 668 746 L 800 682 V 776 L 668 840 Z" opacity="0.46"/>
  </g>
</svg>'''

variants = [
    (
        "bg-01-white-blue-green-twin",
        "BG 01 / 纯白底 · 蓝淡蓝 × 深绿淡绿（最统一克制·强烈推荐！）",
        "彻底去掉棕/黄，全图严守「实色 + 淡色」统一语法：前两列晴空蓝配淡蓝，第三列深绿（#209040 → #14802C）配同色系淡绿，视觉节奏 100% 对称高级！",
        ["#FFFFFF", "#2B88DF", "#9CC8F5", "#1C8834", "#9FD0AC"],
        bg_01,
    ),
    (
        "bg-02-white-single-green-hero",
        "BG 02 / 纯白底 · 蓝淡蓝 × 单笔深绿点睛（最极简锐利）",
        "第三列底部也回归淡蓝色，全图只留唯一一笔深绿（#209040 → #14802C）作为东侧视觉焦点，像一片长生天与湖水间独自挺立的东木。",
        ["#FFFFFF", "#2B88DF", "#9CC8F5", "#1C8834"],
        bg_02,
    ),
    (
        "bg-03-white-layered-green",
        "BG 03 / 纯白底 · 蓝淡蓝 × 双层绿（亮叶绿上 + 最深绿下）",
        "第三列全绿分层：上半段取参考图中叶绿（#38A854 → #209040），下半段沉降为最深森林绿（#197F32 → #0F6323），用深浅绿区分树冠与树根，零棕黄介入。",
        ["#FFFFFF", "#2B88DF", "#9CC8F5", "#2E9D4B", "#14722B"],
        bg_03,
    ),
    (
        "bg-04-sky-blue-canvas",
        "BG 04 / 天蓝底 · 纯白淡蓝 × 深绿点睛（实底蓝图标版）",
        "如果更喜欢实色蓝底 App 图标：通透草原天蓝底 + 纯白与半透浅蓝前两列 + 右列深绿配浅蓝底块，纯蓝绿白三色干净利落。",
        ["#2B8FF4", "#FFFFFF", "#8CC4FA", "#1C8834"],
        bg_04,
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
<title>zvvnmod — Neo-02 三列 · 纯净蓝绿配色方案（零棕黄）</title>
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
      <h1>zvvnmod — Neo-02 三列 · 纯净蓝绿配色专题（零棕黄）</h1>
      <p>严守「深绿（#209040 → #14802C）+ 晴空蓝 + 淡蓝」纯净色系，彻底去除棕色与黄色，极致清爽高级</p>
    </div>
    <div class="meta">4 PURE BLUE &amp; GREEN · PURE SVG</div>
  </header>
  <main class="grid">
    {"".join(cards_html)}
  </main>
</body>
</html>'''

with open(os.path.join(OUT_DIR, "neo02-blue-green-showcase.html"), "w", encoding="utf-8") as f:
    f.write(html)

print("Generated 4 pure Blue & Green Neo-02 SVGs in:", OUT_DIR)
