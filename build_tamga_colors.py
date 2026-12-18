#!/usr/bin/env python3
"""
App 04 (东木方印 · Neo-Mongolian Seal) — 6 Site-Harmonized Colorway Variants
Grounded 100% in east-mod-web's actual CSS token palette (src/index.css):
  Light: --accent-color #0084ff, --bg-note-card #fcfaf4, --note-accent-bar #d9822b, --text-primary #1a1a1a
  Dark:  --bg-page #121315, --bg-surface #1c1d20, --accent-color #4a9eff, --note-accent-bar #d9923e
  Kids:  --accent-color #168fa3, --bg-page #faf6ee, --kids-warm #eb7d34
"""

import os
import sys

sys.path.insert(0, "/home/zorigt/em_workplace/zvvnmod-logo")
from build_logos import fmt
from build_app_icons import build_geo_row_zvvn, build_geo_row_mod

OUT_DIR = "/home/zorigt/em_workplace/zvvnmod-logo/app-04-colors"
os.makedirs(OUT_DIR, exist_ok=True)

# Build the exact master geometry of App 04 once so all colorways share identical 100% precision paths
S, H = 12.4, 10.6
r1_p, _, w1 = build_geo_row_zvvn(S=S, H=H, condensed=True)
r2_p, w2 = build_geo_row_mod(S=S, H=H, condensed=True)

sc = 3.22
tx1 = (1024.0 - w1 * sc) / 2.0
tx2 = (1024.0 - w2 * sc) / 2.0
dy = 106.0
total_h = (102.0 + dy) - 28.0
y_off = (1024.0 - total_h * sc) / 2.0 - 28.0 * sc


def render_tamga_svg(
    grad_id,
    bg_top,
    bg_bot,
    frame_color,
    text_color,
    frame_opacity="0.92",
    frame_width="22",
    inner_accent_dot=None,
    row2_color=None,
):
    r2_fill = row2_color if row2_color else text_color
    dot_el = ""
    if inner_accent_dot:
        # Optional subtle cultural seal mark / accent? Keep clean unless specified
        dot_el = inner_accent_dot
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1024 1024" fill="none">
  <defs>
    <linearGradient id="{grad_id}" x1="0" y1="0" x2="1024" y2="1024" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="{bg_top}"/>
      <stop offset="100%" stop-color="{bg_bot}"/>
    </linearGradient>
  </defs>
  <rect width="1024" height="1024" fill="url(#{grad_id})"/>
  <rect x="108" y="108" width="808" height="808" rx="112" stroke="{frame_color}" stroke-width="{frame_width}" opacity="{frame_opacity}"/>
  <g fill-rule="evenodd">
    <g transform="translate({fmt(tx1)}, {fmt(y_off)}) scale({fmt(sc)})" fill="{text_color}">
      {"".join(f'<path d="{p}"/>' for p in r1_p)}
    </g>
    <g transform="translate({fmt(tx2)}, {fmt(y_off + dy * sc)}) scale({fmt(sc)})" fill="{r2_fill}">
      {"".join(f'<path d="{p}"/>' for p in r2_p)}
    </g>
  </g>
  {dot_el}
</svg>'''


variants = [
    (
        "01-tengri-cobalt",
        "方案 A / 腾格里蓝印 · Tengri Cobalt（最推荐·血脉同源）",
        "取站内主色 #0084ff 做青金石沉静化校准（#0C82F8 → #005FD1），契合蒙古「长生天之蓝」；点开 App 进主站零色温跳变。",
        ["#0C82F8", "#005FD1", "#F7F9FC"],
        render_tamga_svg("g_a", "#0C82F8", "#005FD1", "#F7F9FC", "#FFFFFF", "0.90"),
    ),
    (
        "02-lapis-ink",
        "方案 B / 青金墨蓝 · Lapis Ink（书香稳重·昼夜通吃）",
        "融合浅色标签蓝（#39739d）与夜览墨黑（#121315）的深青金石底（#173A68 → #0E2342）+ 书摘宣纸白字，最有高端阅读器质感。",
        ["#173A68", "#0E2342", "#FAF6EE"],
        render_tamga_svg("g_b", "#173A68", "#0E2342", "#FAF6EE", "#FAF6EE", "0.88"),
    ),
    (
        "03-obsidian-blue-frame",
        "方案 C / 炭墨蓝框 · Obsidian × Brand Blue（现代科技·酷感）",
        "直接取站内夜览磨砂炭黑（#1C1F26 → #121315）作印底，用站内主蓝（#2F95FF）勾勒方印外框 + 纯白刻字，把全站两大核心色融于一枚。",
        ["#1C1F26", "#121315", "#2F95FF"],
        render_tamga_svg("g_c", "#1C1F26", "#121315", "#2F95FF", "#F5F7FA", "0.96"),
    ),
    (
        "04-paper-blue-seal",
        "方案 D / 宣纸蓝印 · Archival Blue Stamp（清爽通透·白底藏书印）",
        "直接取站内书摘暖纸（#FDFBF6 → #F3EDE0）作底，以深沉晴空蓝（#0072E5）做阳文方印——像盖在书扉页上的蓝色藏书印，与白底阅读页浑然一体。",
        ["#FDFBF6", "#F3EDE0", "#0072E5"],
        render_tamga_svg("g_d", "#FDFBF6", "#F3EDE0", "#0072E5", "#0072E5", "0.94"),
    ),
    (
        "05-ink-amber-seal",
        "方案 E / 炭墨琥珀 · Ink × Steppe Amber（保留东方暖印温度）",
        "想保留原版朱砂印的东方暖意又不违和？直接取站内书摘已有暖色 --note-accent-bar（#D9822B / #E0923E）配夜览炭黑底，零引入新色系！",
        ["#1B1A19", "#121211", "#DF8E38"],
        render_tamga_svg("g_e", "#1B1A19", "#121211", "#DF8E38", "#FAF5EC", "0.94"),
    ),
    (
        "06-kids-meadow-teal",
        "附赠 / 儿童站姊妹印 · Kids Teal Seal（品牌家族延展）",
        "同套方印骨架直接套用儿童站主色 --accent-color: #168fa3（草原晴空青）+ 奶纸白 #FAF6EE，未来主站与儿童端天然形成统一家族体系。",
        ["#199BB0", "#0F7487", "#FAF6EE"],
        render_tamga_svg("g_f", "#199BB0", "#0F7487", "#FAF6EE", "#FAF6EE", "0.92"),
    ),
]

for slug, title, desc, swatches, svg_code in variants:
    with open(os.path.join(OUT_DIR, f"tamga-{slug}.svg"), "w", encoding="utf-8") as f:
        f.write(svg_code)

# Build a Side-by-Side Site Harmony Board showing each icon right next to actual zvvnmod Light + Dark UI!
cards_html = []
for slug, title, desc, swatches, svg_code in variants:
    sw_html = "".join(
        f'<span class="swatch"><i style="background:{c}"></i>{c}</span>' for c in swatches
    )
    cards_html.append(f'''
    <article class="card">
      <div class="card-head">
        <div class="title">{title}</div>
        <div class="desc">{desc}</div>
        <div class="swatches">{sw_html}</div>
      </div>

      <div class="body-grid">
        <!-- Hero App Icon -->
        <div class="hero-col">
          <div class="sq hero-sq">{svg_code}</div>
          <div class="home-pair">
            <div class="mini-wall lw"><div class="sq sm-sq">{svg_code}</div><span>iOS 浅</span></div>
            <div class="mini-wall dw"><div class="sq sm-sq">{svg_code}</div><span>iOS 深</span></div>
          </div>
        </div>

        <!-- Site UI Harmony Check: App Icon sitting directly inside actual zvvnmod Light & Dark header/card! -->
        <div class="ui-col">
          <div class="site-mock site-light">
            <div class="site-bar">
              <div class="bar-left">
                <div class="sq nav-sq">{svg_code}</div>
                <span class="site-brand">ZvvnMod</span>
              </div>
              <div class="bar-pills">
                <span class="pill-act"></span>
                <span class="pill-dim"></span>
              </div>
            </div>
            <div class="site-body">
              <div class="mock-card note-card">
                <div class="note-bar"></div>
                <div class="lines"><i class="w70"></i><i class="w45"></i></div>
              </div>
              <div class="mock-card">
                <div class="tag-chip"></div>
                <div class="lines"><i class="w80"></i><i class="w55"></i></div>
              </div>
            </div>
            <span class="mock-tag">主站浅色 · #FFFFFF + #0084FF + #FCFAF4</span>
          </div>

          <div class="site-mock site-dark">
            <div class="site-bar">
              <div class="bar-left">
                <div class="sq nav-sq">{svg_code}</div>
                <span class="site-brand">ZvvnMod</span>
              </div>
              <div class="bar-pills">
                <span class="pill-act"></span>
                <span class="pill-dim"></span>
              </div>
            </div>
            <div class="site-body">
              <div class="mock-card note-card">
                <div class="note-bar"></div>
                <div class="lines"><i class="w70"></i><i class="w45"></i></div>
              </div>
              <div class="mock-card">
                <div class="tag-chip"></div>
                <div class="lines"><i class="w80"></i><i class="w55"></i></div>
              </div>
            </div>
            <span class="mock-tag">主站夜览 · #121315 + #4A9EFF + #D9923E</span>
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
<title>App 04 东木方印 · 站内配色融合方案</title>
<style>
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  body {{
    font-family: -apple-system, BlinkMacSystemFont, "SF Pro Display", "Inter", "PingFang SC", sans-serif;
    background: #f1f2f4;
    color: #16171a;
    padding: 34px 32px 52px;
    -webkit-font-smoothing: antialiased;
  }}
  .top {{
    max-width: 1400px;
    margin: 0 auto 24px;
    display: flex;
    justify-content: space-between;
    align-items: flex-end;
    border-bottom: 1px solid #dcdfe4;
    padding-bottom: 16px;
  }}
  .top h1 {{ font-size: 24px; font-weight: 650; letter-spacing: -0.02em; }}
  .top p {{ font-size: 13px; color: #646873; margin-top: 5px; }}
  .meta {{ font-size: 11px; color: #828792; letter-spacing: 0.08em; text-transform: uppercase; }}

  .grid {{
    max-width: 1400px;
    margin: 0 auto;
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 20px;
  }}
  .card {{
    background: #ffffff;
    border: 1px solid #e3e5ea;
    border-radius: 18px;
    padding: 20px 22px 22px;
    box-shadow: 0 1px 3px rgba(0,0,0,0.03);
  }}
  .card-head {{ margin-bottom: 16px; }}
  .title {{ font-size: 15.5px; font-weight: 650; letter-spacing: -0.01em; }}
  .desc {{ font-size: 12.2px; color: #656973; margin-top: 4px; line-height: 1.48; }}
  .swatches {{ display: flex; gap: 10px; margin-top: 9px; flex-wrap: wrap; }}
  .swatch {{
    display: inline-flex; align-items: center; gap: 5px;
    font-size: 11px; font-family: ui-monospace, SFMono-Regular, monospace;
    color: #555962; background: #f5f6f8; padding: 2px 7px; border-radius: 6px;
  }}
  .swatch i {{
    width: 10px; height: 10px; border-radius: 3px; display: inline-block;
    border: 1px solid rgba(0,0,0,0.12);
  }}

  .body-grid {{
    display: grid;
    grid-template-columns: 168px 1fr;
    gap: 16px;
    align-items: stretch;
  }}
  .hero-col {{
    display: flex; flex-direction: column; align-items: center; justify-content: space-between; gap: 12px;
  }}
  .sq {{
    overflow: hidden;
    border-radius: 22.5%;
    box-shadow: 0 8px 22px rgba(0,0,0,0.13), inset 0 0 0 0.5px rgba(0,0,0,0.08);
    flex-shrink: 0;
  }}
  .sq svg {{ display: block; width: 100%; height: 100%; }}
  .hero-sq {{ width: 156px; height: 156px; }}
  .home-pair {{ display: grid; grid-template-columns: 1fr 1fr; gap: 8px; width: 100%; }}
  .mini-wall {{
    border-radius: 11px; padding: 9px 6px 7px;
    display: flex; flex-direction: column; align-items: center; gap: 5px;
    font-size: 9.5px; font-weight: 500;
  }}
  .mini-wall.lw {{ background: linear-gradient(135deg, #e7eef8, #f4ede6); color: #363940; }}
  .mini-wall.dw {{ background: linear-gradient(135deg, #161b24, #1e1c28); color: #d8dce6; }}
  .sm-sq {{ width: 44px; height: 44px; box-shadow: 0 3px 8px rgba(0,0,0,0.16); }}

  .ui-col {{ display: flex; flex-direction: column; gap: 10px; justify-content: space-between; }}
  .site-mock {{
    border-radius: 12px; overflow: hidden; padding-bottom: 6px; position: relative;
  }}
  .site-light {{ background: #f6f6f6; border: 1px solid #e6e6e6; }}
  .site-dark {{ background: #121315; border: 1px solid #26282e; }}

  .site-bar {{
    height: 38px; padding: 0 12px; display: flex; align-items: center; justify-content: space-between;
  }}
  .site-light .site-bar {{ background: #ffffff; border-bottom: 1px solid #ebebeb; }}
  .site-dark .site-bar {{ background: #1c1d20; border-bottom: 1px solid #26282e; }}
  .bar-left {{ display: flex; align-items: center; gap: 8px; }}
  .nav-sq {{ width: 24px; height: 24px; border-radius: 6px; box-shadow: 0 1px 3px rgba(0,0,0,0.14); }}
  .site-brand {{ font-family: ui-monospace, monospace; font-size: 13px; font-weight: 700; }}
  .site-light .site-brand {{ color: #0084ff; }}
  .site-dark .site-brand {{ color: #4a9eff; }}
  .bar-pills {{ display: flex; gap: 6px; }}
  .bar-pills span {{ height: 8px; border-radius: 99px; display: inline-block; }}
  .site-light .pill-act {{ width: 32px; background: #0084ff; }}
  .site-light .pill-dim {{ width: 22px; background: #e6e6e6; }}
  .site-dark .pill-act {{ width: 32px; background: #4a9eff; }}
  .site-dark .pill-dim {{ width: 22px; background: #2b2d33; }}

  .site-body {{ display: grid; grid-template-columns: 1fr 1fr; gap: 8px; padding: 9px 10px 4px; }}
  .mock-card {{ border-radius: 8px; padding: 8px 9px; position: relative; }}
  .site-light .mock-card {{ background: #ffffff; border: 1px solid #ececec; }}
  .site-light .mock-card.note-card {{ background: #fcfaf4; border: 1px solid #eadfc8; }}
  .site-dark .mock-card {{ background: #23252a; border: 1px solid rgba(255,255,255,0.05); }}
  .site-dark .mock-card.note-card {{ background: #242321; border: 1px solid rgba(217,146,62,0.24); }}
  .note-bar {{ width: 18px; height: 3px; border-radius: 2px; margin-bottom: 6px; }}
  .site-light .note-bar {{ background: #d9822b; }}
  .site-dark .note-bar {{ background: #d9923e; }}
  .tag-chip {{ width: 28px; height: 7px; border-radius: 3px; margin-bottom: 5px; }}
  .site-light .tag-chip {{ background: #e1ecf4; }}
  .site-dark .tag-chip {{ background: rgba(74,158,255,0.2); }}
  .lines {{ display: flex; flex-direction: column; gap: 4px; }}
  .lines i {{ display: block; height: 4px; border-radius: 2px; }}
  .site-light .lines i {{ background: #dfe2e7; }}
  .site-dark .lines i {{ background: #383b44; }}
  .w80 {{ width: 80%; }} .w70 {{ width: 70%; }} .w55 {{ width: 55%; }} .w45 {{ width: 45%; }}

  .mock-tag {{
    display: block; text-align: right; padding: 2px 10px 0;
    font-size: 8.5px; letter-spacing: 0.04em; opacity: 0.55;
  }}
  .site-dark .mock-tag {{ color: #c8ccd6; }}
</style>
</head>
<body>
  <header class="top">
    <div>
      <h1>App 04 东木方印 · 站内色系融合方案对比</h1>
      <p>严格取色自 east-mod-web 真实 CSS Token（浅色 #0084ff / 书摘 #fcfaf4 + #d9822b / 夜览 #121315 + #4a9eff / 儿童站 #168fa3），直连真站界面验证零违和感</p>
    </div>
    <div class="meta">6 SITE-HARMONIZED PALETTES</div>
  </header>
  <main class="grid">
    {"".join(cards_html)}
  </main>
</body>
</html>'''

with open(os.path.join(OUT_DIR, "tamga-color-showcase.html"), "w", encoding="utf-8") as f:
    f.write(html)

print("Generated 6 site-harmonized Tamga Seal colorways in:", OUT_DIR)
