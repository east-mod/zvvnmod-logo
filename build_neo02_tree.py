#!/usr/bin/env python3
"""
zvvnmod — 3-Column `neo-02` "East Tree" (东木) Color Harmony Variants
Does NOT overwrite any existing files in `contemporary/`!
Explores harmonious Leaf-Green (top of Column 3) + Warm Wood-Trunk (bottom of Column 3)
colorways on top of the exact 3-column `neo-02-vertical-script.svg` geometry.
"""

import os

OUT_DIR = "/home/zorigt/em_workplace/zvvnmod-logo/neo02-east-tree"
os.makedirs(OUT_DIR, exist_ok=True)


def build_tree_svg(
    gid,
    bg_top,
    bg_bot,
    leaf_top,
    leaf_bot,
    trunk_top,
    trunk_bot,
    col1_dim_op="0.56",
    col2_dim_op="0.70",
    taller_trunk=False,
    col3_y_split=618,
):
    """
    Exact 3-column `neo-02` geometry (x: 224..356, 446..578, 668..800; slant=64).
    Column 3 upper = Leaf Canopy; Column 3 lower = Warm Wood Trunk.
    """
    if taller_trunk:
        # 2/3 Leaf Canopy (184..552) + 1/3 Wood Trunk (616..840) — clearer tree proportion!
        c3_top_r = 552
        c3_top_l = 552 + 64  # 616
        c3_bot_r = 616
        c3_bot_l = 616 + 64  # 680
    else:
        # 100% identical geometry to 3-column `neo-02-vertical-script.svg`
        c3_top_r = col3_y_split
        c3_top_l = col3_y_split + 64  # 682
        c3_bot_r = col3_y_split + 64  # 682
        c3_bot_l = col3_y_split + 128 # 746

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1024 1024" fill="none">
  <defs>
    <linearGradient id="{gid}_bg" x1="0" y1="0" x2="1024" y2="1024" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="{bg_top}"/>
      <stop offset="100%" stop-color="{bg_bot}"/>
    </linearGradient>
    <linearGradient id="{gid}_leaf" x1="668" y1="184" x2="800" y2="{c3_top_l}" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="{leaf_top}"/>
      <stop offset="100%" stop-color="{leaf_bot}"/>
    </linearGradient>
    <linearGradient id="{gid}_trunk" x1="668" y1="{c3_bot_r}" x2="800" y2="840" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="{trunk_top}"/>
      <stop offset="100%" stop-color="{trunk_bot}"/>
    </linearGradient>
  </defs>
  <rect width="1024" height="1024" fill="url(#{gid}_bg)"/>

  <!-- 3 Rhythmic Vertical Columns: Col 1–2 (White Script) + Col 3 (East Tree: Leaf Canopy + Wood Trunk) -->
  <g fill="#FFFFFF">
    <!-- Column 1 (Left, x=224..356) -->
    <path d="M 224 248 L 356 184 V 544 L 224 608 Z"/>
    <path d="M 224 672 L 356 608 V 776 L 224 840 Z" opacity="{col1_dim_op}"/>

    <!-- Column 2 (Center, x=446..578) -->
    <path d="M 446 248 L 578 184 V 330 L 446 394 Z" opacity="{col2_dim_op}"/>
    <path d="M 446 458 L 578 394 V 776 L 446 840 Z"/>

    <!-- Column 3 (East / Right, x=668..800): Leaf Canopy (top) + Wood Trunk (bottom) -->
    <path d="M 668 248 L 800 184 V {c3_top_r} L 668 {c3_top_l} Z" fill="url(#{gid}_leaf)"/>
    <path d="M 668 {c3_bot_l} L 800 {c3_bot_r} V 776 L 668 840 Z" fill="url(#{gid}_trunk)"/>
  </g>
</svg>'''


variants = [
    (
        "tree-01-mint-jade",
        "Tree 01 / 晴空青翠 · Fresh Mint-Jade Leaf（最通透现代·推荐）",
        "保留原版晴空蓝底，叶子取「冷调薄荷翡翠绿（#62F2B6 → #26C88B）」与蓝底共享冷青色相、零刺眼冲突，树干调成更温润的「雪松木色（#F2A85C → #D47E2C）」。",
        ["#148DFF", "#3DD99C", "#E28F40"],
        build_tree_svg(
            "t1",
            bg_top="#148DFF", bg_bot="#0060DC",
            leaf_top="#64F2B8", leaf_bot="#24C88B",
            trunk_top="#F4AA5E", trunk_bot="#D47D2C",
        ),
    ),
    (
        "tree-02-spring-sprout",
        "Tree 02 / 东晨春芽 · Sunlit Young-Leaf Green（最有生机暖意）",
        "叶子取「晨光嫩芽绿（#9EF07D → #4BCE6E）」，通过微暖黄调同时桥接晴空蓝底与木质树干（#F09E4B → #CE7324），像清晨第一缕阳光照在东木新叶上。",
        ["#148DFF", "#74DF74", "#DF8734"],
        build_tree_svg(
            "t2",
            bg_top="#148DFF", bg_bot="#0060DC",
            leaf_top="#A4F282", leaf_bot="#49CC6D",
            trunk_top="#F2A04E", trunk_bot="#CE7424",
        ),
    ),
    (
        "tree-03-deep-sky-pine",
        "Tree 03 / 深空松绿 · Deep Sky × Steppe Pine（最沉稳高级）",
        "把背景蓝略微压深沉静半档（#107BE6 → #004EC2），让「草原青松绿（#68E6A4 → #2FC07B）」与「胡杨木棕（#EB9F52 → #C66F26）」像高端北欧/日本设计海报一样稳重耐看。",
        ["#0864D4", "#4AD28E", "#D8853A"],
        build_tree_svg(
            "t3",
            bg_top="#107BE6", bg_bot="#004EC2",
            leaf_top="#6AE8A6", leaf_bot="#2EC07B",
            trunk_top="#EDA054", trunk_bot="#C46E25",
        ),
    ),
    (
        "tree-04-balanced-trunk",
        "Tree 04 / 东木比例版 · 2/3 树冠 + 1/3 树干（树形意象最清晰）",
        "同套最协调的「晴空青翠 + 雪松木」配色，仅把第三列的树干高度微微拉长到 1/3（60% 绿叶树冠 + 40% 暖木树干），一眼就能读出「立在东侧的一棵树」。",
        ["#148DFF", "#3DD99C", "#DF8B3B"],
        build_tree_svg(
            "t4",
            bg_top="#148DFF", bg_bot="#0060DC",
            leaf_top="#64F2B8", leaf_bot="#24C88B",
            trunk_top="#F4AA5E", trunk_bot="#D47D2C",
            taller_trunk=True,
        ),
    ),
    (
        "tree-05-obsidian-forest",
        "Tree 05 / 夜览东木 · Obsidian Night × Jade Leaf × Cedar（暗夜质感）",
        "附赠站内夜览磨砂炭黑底版（#181D28 → #0D1017）：纯白前两列 + 温润玉绿树冠 + 暖雪松树干，蓝/绿/木三色零干扰，质感极其高级。",
        ["#131720", "#38CE8D", "#E28B39"],
        build_tree_svg(
            "t5",
            bg_top="#181D28", bg_bot="#0D1017",
            leaf_top="#58E8AA", leaf_bot="#22B87A",
            trunk_top="#F2A456", trunk_bot="#D07624",
            col1_dim_op="0.46", col2_dim_op="0.58",
        ),
    ),
    (
        "tree-06-paper-botanical",
        "Tree 06 / 暖纸东木 · Archival Paper × Blue Script × Leaf & Wood",
        "附赠站内阅读暖纸底版（#FDFBF7 → #F2ECE0）：前两列回归品牌晴空蓝（#0E84F5），第三列以森林绿叶（#27AE76）+ 胡杨木干（#D9822B）点题「东木」，清爽治愈。",
        ["#F8F4EC", "#27AE76", "#D9822B"],
        f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1024 1024" fill="none">
  <defs>
    <linearGradient id="t6_bg" x1="0" y1="0" x2="0" y2="1024" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#FDFBF7"/>
      <stop offset="100%" stop-color="#F2ECE0"/>
    </linearGradient>
    <linearGradient id="t6_blue" x1="224" y1="184" x2="578" y2="840" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#198FFF"/>
      <stop offset="100%" stop-color="#0064DB"/>
    </linearGradient>
    <linearGradient id="t6_leaf" x1="668" y1="184" x2="800" y2="682" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#36C284"/>
      <stop offset="100%" stop-color="#1E9664"/>
    </linearGradient>
    <linearGradient id="t6_trunk" x1="668" y1="682" x2="800" y2="840" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#E5923E"/>
      <stop offset="100%" stop-color="#C46E22"/>
    </linearGradient>
  </defs>
  <rect width="1024" height="1024" fill="url(#t6_bg)"/>
  <g>
    <path d="M 224 248 L 356 184 V 544 L 224 608 Z" fill="url(#t6_blue)"/>
    <path d="M 224 672 L 356 608 V 776 L 224 840 Z" fill="url(#t6_blue)" opacity="0.34"/>
    <path d="M 446 248 L 578 184 V 330 L 446 394 Z" fill="url(#t6_blue)" opacity="0.44"/>
    <path d="M 446 458 L 578 394 V 776 L 446 840 Z" fill="url(#t6_blue)"/>
    <path d="M 668 248 L 800 184 V 618 L 668 682 Z" fill="url(#t6_leaf)"/>
    <path d="M 668 746 L 800 682 V 776 L 668 840 Z" fill="url(#t6_trunk)"/>
  </g>
</svg>''',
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
<title>zvvnmod — Neo-02 三列「东木」寓意配色方案（树冠绿叶 + 暖木树干）</title>
<style>
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  body {{
    font-family: -apple-system, BlinkMacSystemFont, "SF Pro Display", "Inter", "PingFang SC", sans-serif;
    background: #eff0ed;
    color: #151619;
    padding: 36px 34px 56px;
    -webkit-font-smoothing: antialiased;
  }}
  .top {{
    max-width: 1380px; margin: 0 auto 26px;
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
  .sw i {{ width: 10px; height: 10px; border-radius: 3px; display: inline-block; border: 1px solid rgba(0,0,0,0.1); }}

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
      <h1>zvvnmod — Neo-02 三列「东木」寓意配色专题（未覆盖旧图）</h1>
      <p>第三列（东侧）上半段渲染为协调的绿叶树冠、下半段承接暖木树干，让极简几何三竖柱自然暗含「东木（ZvvnMod）」寓意</p>
    </div>
    <div class="meta">6 HARMONIOUS EAST-TREE PALETTES · PURE SVG</div>
  </header>
  <main class="grid">
    {"".join(cards_html)}
  </main>
</body>
</html>'''

with open(os.path.join(OUT_DIR, "neo02-tree-showcase.html"), "w", encoding="utf-8") as f:
    f.write(html)

print("Generated 6 East-Tree Neo-02 SVGs and board in:", OUT_DIR)
