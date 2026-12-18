#!/usr/bin/env python3
"""
zvvnmod — 6 Surgical Evolutions of `neo-02-vertical-script.svg`
User insight: Keep neo-02's exact clean, rhythmic, modern vertical-bar aesthetic,
and simply sculpt authentic Mongolian writing-system strokes — a couple of clean
geometric bellies (肚子 / гэдэс) + crisp oblique teeth (牙 / шүд) — directly onto
the vertical bars! Zero literal font clutter, 100% modern + unmistakably Mongolian.
"""

import os

OUT_DIR = "/home/zorigt/em_workplace/zvvnmod-logo/neo02-mongol"
os.makedirs(OUT_DIR, exist_ok=True)


# Helper: Draw a clean rounded hollow Mongolian belly (肚子 / гэдэс) attached to a vertical bar!
# Bar right/left edge at x_edge, vertical center cy, outer radius R, inner counter radius r_in,
# side = "left" (bulges left of x_edge) or "right" (bulges right of x_edge).
def belly_loop(x_attach, cy, rx_out, ry_out, rx_in, ry_in, side="left", fill="#FFFFFF", cutout_fill=None):
    """
    Returns an evenodd path for a crisp geometric semicircular/oval Mongolian belly (гэдэс)
    attached cleanly to `x_attach` (overlapping slightly into the bar so zero hairline seam).
    Actually, returning a single `fill-rule="evenodd"` hollow D-ring path works on ANY gradient background!
    """
    if side == "left":
        # Outer D curving left from x_attach (overlap +4px right into bar, clean flat inner wall at x_attach)
        x0 = x_attach
        return (
            f'<path fill="{fill}" fill-rule="evenodd" d="'
            f'M {x0} {cy - ry_out} '
            f'C {x0 - rx_out * 1.32} {cy - ry_out}, {x0 - rx_out * 1.32} {cy + ry_out}, {x0} {cy + ry_out} Z '
            f'M {x0} {cy - ry_in} '
            f'C {x0 - rx_in * 1.32} {cy - ry_in}, {x0 - rx_in * 1.32} {cy + ry_in}, {x0} {cy + ry_in} Z"/>'
        )
    else:
        x0 = x_attach
        return (
            f'<path fill="{fill}" fill-rule="evenodd" d="'
            f'M {x0} {cy - ry_out} '
            f'C {x0 + rx_out * 1.32} {cy - ry_out}, {x0 + rx_out * 1.32} {cy + ry_out}, {x0} {cy + ry_out} Z '
            f'M {x0} {cy - ry_in} '
            f'C {x0 + rx_in * 1.32} {cy - ry_in}, {x0 + rx_in * 1.32} {cy + ry_in}, {x0} {cy + ry_in} Z"/>'
        )


def tooth_left(x_bar_left, y_top, proj=84, h=64, slant=38, fill="#FFFFFF", opacity="1"):
    """
    Crisp neo-02 style Mongolian oblique tooth (牙 / шүд) projecting UP-LEFT from `x_bar_left`
    at the EXACT parallel reed-pen slant angle of neo-02's vertical bars!
    """
    op = f' opacity="{opacity}"' if opacity != "1" else ""
    x1 = x_bar_left - proj
    # Top edge goes from (x1, y_top + slant) up-right to (x_bar_left + 4, y_top)
    # Bottom edge parallel, shifted down by h, with crisp oblique outer tip!
    return (
        f'<path fill="{fill}"{op} d="'
        f'M {x1} {y_top + slant} '
        f'L {x_bar_left + 4} {y_top} '
        f'V {y_top + h} '
        f'L {x1 + 14} {y_top + slant + h - 8} Z"/>'
    )


def bar_oblique(x, y1, y2, w=92, slant=44, fill="#FFFFFF", opacity="1"):
    """Exact neo-02 oblique-cut vertical bar: top slants up-right by `slant`, bottom parallel."""
    op = f' opacity="{opacity}"' if opacity != "1" else ""
    return (
        f'<path fill="{fill}"{op} d="'
        f'M {x} {y1 + slant} L {x + w} {y1} V {y2 - slant} L {x} {y2} Z"/>'
    )


# =============================================================================
# EVO 01: "微雕三柱 · Pure 3-Column Neo-02 + 2 Teeth & 2 Bellies"
# Cleanest, boldest evolution of neo-02:
#   - Col 1 (Left):   neo-02 bar with 2 crisp parallel left teeth (`牙 / шүд`) + soft lower block
#   - Col 2 (Center): neo-02 spine with 1 iconic left hollow belly (`肚子 / гэдэс`) + warm amber lower block
#   - Col 3 (Right):  neo-02 spine with 1 balanced right hollow belly (`拱 / нум`) + soft lower block
# Preserves 100% of neo-02's Swiss/Linear rhythm, instantly whispers "Traditional Mongolian Script"!
# =============================================================================
def build_evo_01():
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1024 1024" fill="none">
  <defs>
    <linearGradient id="e1_bg" x1="0" y1="0" x2="1024" y2="1024" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#148DFF"/>
      <stop offset="100%" stop-color="#005EDB"/>
    </linearGradient>
    <linearGradient id="e1_amb" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#FFBE66"/>
      <stop offset="100%" stop-color="#E68422"/>
    </linearGradient>
  </defs>
  <rect width="1024" height="1024" fill="url(#e1_bg)"/>

  <g transform="translate(22, 0)">
  <!-- Column 1 (Left, x=254..346): Vertical spine + 2 crisp parallel left teeth (牙) -->
  {bar_oblique(254, 184, 646, w=90, slant=44)}
  {tooth_left(254, 246, proj=88, h=64, slant=40)}
  {tooth_left(254, 384, proj=88, h=64, slant=40)}
  {bar_oblique(254, 658, 840, w=90, slant=44, opacity="0.54")}

  <!-- Column 2 (Center, x=506..596): Vertical spine + 1 iconic left hollow belly (肚子) + warm amber base -->
  {bar_oblique(506, 184, 710, w=90, slant=44)}
  {belly_loop(508, 456, rx_out=106, ry_out=108, rx_in=48, ry_in=48, side="left")}
  {bar_oblique(506, 722, 840, w=90, slant=44, fill="url(#e1_amb)")}

  <!-- Column 3 (Right, x=678..768): Upper short bar + lower spine with 1 right belly (右拱) -->
  {bar_oblique(678, 184, 336, w=90, slant=44, opacity="0.62")}
  {bar_oblique(678, 348, 840, w=90, slant=44)}
  {belly_loop(766, 560, rx_out=96, ry_out=98, rx_in=42, ry_in=44, side="right")}
  </g>
</svg>'''


# =============================================================================
# EVO 02: "四列极简 · Exact 4-Column Neo-02 + Just 1 Tooth & 1 Belly!"
# LITERALLY neo-02's exact 4-bar layout with the MOST SURGICAL touch possible:
#   - Bar 1: unchanged top + 1 crisp left tooth (牙) + translucent bottom
#   - Bar 2: translucent top + lower spine with 1 crisp left tooth (牙)
#   - Bar 3: central tall spine + 1 iconic round left belly (肚子) + warm amber bottom!
#   - Bar 4: clean neo-02 right rhythm + subtle lower segment
# Maximum fidelity to original neo-02!
# =============================================================================
def build_evo_02():
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1024 1024" fill="none">
  <defs>
    <linearGradient id="e2_bg" x1="0" y1="0" x2="1024" y2="1024" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#148DFF"/>
      <stop offset="100%" stop-color="#005EDB"/>
    </linearGradient>
    <linearGradient id="e2_amb" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#FFBE66"/>
      <stop offset="100%" stop-color="#E68422"/>
    </linearGradient>
  </defs>
  <rect width="1024" height="1024" fill="url(#e2_bg)"/>

  <g transform="translate(22, 0)">
  <!-- Bar 1 (x=222..304): neo-02 spine + 2 crisp left teeth (牙) -->
  {bar_oblique(222, 184, 636, w=82, slant=40)}
  {tooth_left(222, 250, proj=76, h=56, slant=36)}
  {tooth_left(222, 372, proj=76, h=56, slant=36)}
  {bar_oblique(222, 652, 840, w=82, slant=40, opacity="0.55")}

  <!-- Bar 2 (x=378..460): neo-02 top accent + clean lower bar -->
  {bar_oblique(378, 184, 344, w=82, slant=40, opacity="0.68")}
  {bar_oblique(378, 360, 840, w=82, slant=40)}

  <!-- Bar 3 (x=594..676): neo-02 central spine + 1 iconic round left belly (肚子) + warm amber base! -->
  {bar_oblique(594, 184, 704, w=82, slant=40)}
  {belly_loop(596, 444, rx_out=100, ry_out=102, rx_in=44, ry_in=44, side="left")}
  {bar_oblique(594, 720, 840, w=82, slant=40, fill="url(#e2_amb)")}

  <!-- Bar 4 (x=750..832): clean neo-02 right finishing column -->
  {bar_oblique(750, 184, 514, w=82, slant=40)}
  {bar_oblique(750, 530, 744, w=82, slant=40, opacity="0.58")}
  </g>
</svg>'''


# =============================================================================
# EVO 03: "双腹三柱 · 3-Column Neo-02: Teeth | Double Belly | Clean Spine" (FLAGSHIP!)
# Look how iconic, symmetrical-yet-dynamic, and unmistakably Mongolian this is:
#   - Col 1 (Left):   neo-02 bar + 2 crisp parallel left teeth (`牙 / шүд`) + soft bottom
#   - Col 2 (Center): neo-02 tall spine + 2 stacked iconic left bellies (`双肚子 / гэдэс × 2`) + warm amber base!
#   - Col 3 (Right):  pure clean neo-02 split pillar (modern Swiss counterbalance!)
# At 48px and 24px it is BOLD, airy, razor-sharp, and 100% Mongolian script + Linear minimalism!
# =============================================================================
def build_evo_03(bg_top="#148DFF", bg_bot="#005EDB", main_fill="#FFFFFF", sec_fill="#FFFFFF", sec_op="0.56", amb_top="#FFBE66", amb_bot="#E68422", gid="e3"):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1024 1024" fill="none">
  <defs>
    <linearGradient id="{gid}_bg" x1="0" y1="0" x2="1024" y2="1024" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="{bg_top}"/>
      <stop offset="100%" stop-color="{bg_bot}"/>
    </linearGradient>
    <linearGradient id="{gid}_amb" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="{amb_top}"/>
      <stop offset="100%" stop-color="{amb_bot}"/>
    </linearGradient>
  </defs>
  <rect width="1024" height="1024" fill="url(#{gid}_bg)"/>

  <g transform="translate(22, 0)">
  <!-- Column 1 (Left, x=254..342): Neo-02 vertical spine + 2 crisp Mongolian oblique teeth (双牙) -->
  {bar_oblique(254, 180, 646, w=88, slant=42, fill=main_fill)}
  {tooth_left(254, 244, proj=88, h=62, slant=38, fill=main_fill)}
  {tooth_left(254, 382, proj=88, h=62, slant=38, fill=main_fill)}
  {bar_oblique(254, 662, 844, w=88, slant=42, fill=sec_fill, opacity=sec_op)}

  <!-- Column 2 (Center, x=538..626): Neo-02 tall spine + 2 stacked iconic Mongolian bellies (双肚子) + warm amber base -->
  {bar_oblique(538, 180, 710, w=88, slant=42, fill=main_fill)}
  {belly_loop(540, 344, rx_out=98, ry_out=92, rx_in=42, ry_in=38, side="left", fill=main_fill)}
  {belly_loop(540, 558, rx_out=98, ry_out=92, rx_in=42, ry_in=38, side="left", fill=main_fill)}
  {bar_oblique(538, 726, 844, w=88, slant=42, fill=f"url(#{gid}_amb)")}

  <!-- Column 3 (Right, x=724..812): Pure modern neo-02 vertical rhythm column -->
  {bar_oblique(724, 180, 344, w=88, slant=42, fill=sec_fill, opacity=sec_op)}
  {bar_oblique(724, 360, 770, w=88, slant=42, fill=main_fill)}
  </g>
</svg>'''


# =============================================================================
# EVO 04: "一腹一牙一甩尾 · Ultra-Pure Minimalist (One Tooth, One Belly, One Tail)"
# Peak Paul-Rand restraint on neo-02's 3-column grid:
#   - Col 1 (Left):   clean neo-02 spine + 2 subtle teeth (牙)
#   - Col 2 (Center): tall neo-02 spine + 1 generous iconic left belly (大肚子) + crisp rightward diagonal tail (甩尾)!
#   - Col 3 (Right):  short clean neo-02 spine + warm amber floating `цэг` oblique block!
# =============================================================================
def build_evo_04():
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1024 1024" fill="none">
  <defs>
    <linearGradient id="e4_bg" x1="0" y1="0" x2="1024" y2="1024" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#148DFF"/>
      <stop offset="100%" stop-color="#005EDB"/>
    </linearGradient>
    <linearGradient id="e4_amb" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#FFBE66"/>
      <stop offset="100%" stop-color="#E68422"/>
    </linearGradient>
  </defs>
  <rect width="1024" height="1024" fill="url(#e4_bg)"/>

  <g transform="translate(18, 0)">
  <!-- Column 1 (Left, x=254..342): Neo-02 spine + 2 crisp left teeth (牙) -->
  {bar_oblique(254, 180, 628, w=88, slant=42)}
  {tooth_left(254, 248, proj=86, h=62, slant=38)}
  {tooth_left(254, 388, proj=86, h=62, slant=38)}
  {bar_oblique(254, 646, 844, w=88, slant=42, opacity="0.54")}

  <!-- Column 2 (Center, x=536..624): Neo-02 spine + 1 iconic left belly (肚子) + crisp neo-02 geometric rightward tail (甩尾)! -->
  {bar_oblique(536, 180, 692, w=88, slant=42)}
  {belly_loop(538, 434, rx_out=106, ry_out=106, rx_in=48, ry_in=48, side="left")}
  <!-- Crisp geometric Mongolian `орхиц` diagonal tail sweeping down-right from spine base -->
  <path d="M 536 692 L 624 650 L 824 756 L 776 838 L 536 710 Z" fill="#FFFFFF"/>

  <!-- Column 3 (Right, x=724..812): Short neo-02 spine + warm amber `цэг` accent -->
  {bar_oblique(724, 180, 480, w=88, slant=42, opacity="0.60")}
  {bar_oblique(724, 498, 618, w=88, slant=42, fill="url(#e4_amb)")}
  </g>
</svg>'''


# =============================================================================
# EVO 05: "炭黑双腹 · Evo 03 in Midnight Obsidian + Brand Blue + Warm Amber"
# Tests the exact flagship `neo-02 + 双肚子 + 双牙` in your Dark Reading palette!
# =============================================================================
def build_evo_05():
    return build_evo_03(
        bg_top="#181D28",
        bg_bot="#0D1017",
        main_fill="#FFFFFF",
        sec_fill="#2F9BFF",
        sec_op="0.92",
        amb_top="#FFBE66",
        amb_bot="#E68422",
        gid="e5",
    )


# =============================================================================
# EVO 06: "暖纸双腹 · Evo 03 on Archival Reading Paper + Brand Blue + Ink"
# Tests the exact flagship `neo-02 + 双肚子 + 双牙` in your Light Reading Paper palette!
# =============================================================================
def build_evo_06():
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1024 1024" fill="none">
  <defs>
    <linearGradient id="e6_bg" x1="0" y1="0" x2="0" y2="1024" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#FDFBF7"/>
      <stop offset="100%" stop-color="#F2ECE0"/>
    </linearGradient>
    <linearGradient id="e6_blue" x1="200" y1="180" x2="820" y2="844" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#148BFF"/>
      <stop offset="100%" stop-color="#005FD6"/>
    </linearGradient>
  </defs>
  <rect width="1024" height="1024" fill="url(#e6_bg)"/>

  <g transform="translate(22, 0)">
  <!-- Column 1 (Left): Brand Blue spine + 2 crisp teeth (双牙) -->
  {bar_oblique(254, 180, 646, w=88, slant=42, fill="url(#e6_blue)")}
  {tooth_left(254, 244, proj=88, h=62, slant=38, fill="url(#e6_blue)")}
  {tooth_left(254, 382, proj=88, h=62, slant=38, fill="url(#e6_blue)")}
  {bar_oblique(254, 662, 844, w=88, slant=42, fill="#162236", opacity="0.22")}

  <!-- Column 2 (Center): Deep Ink spine + 2 stacked iconic bellies (双肚子) + warm amber base -->
  {bar_oblique(538, 180, 710, w=88, slant=42, fill="#162236")}
  {belly_loop(540, 344, rx_out=98, ry_out=92, rx_in=42, ry_in=38, side="left", fill="#162236")}
  {belly_loop(540, 558, rx_out=98, ry_out=92, rx_in=42, ry_in=38, side="left", fill="#162236")}
  {bar_oblique(538, 726, 844, w=88, slant=42, fill="#E6882C")}

  <!-- Column 3 (Right): Brand Blue neo-02 rhythm bar -->
  {bar_oblique(724, 180, 344, w=88, slant=42, fill="url(#e6_blue)", opacity="0.32")}
  {bar_oblique(724, 360, 770, w=88, slant=42, fill="url(#e6_blue)")}
  </g>
</svg>'''


concepts = [
    (
        "evo-01-left-right-bellies",
        "Evo 01 / 双牙双腹 · 3-Column Neo-02（左牙 · 中左腹 · 右拱腹）",
        "最均衡的 3 列 Neo-02 布局：左柱长出两颗同倾角斜牙，中柱长出一颗饱满左圆腹 + 暖琥珀底块，右柱长出一颗右拱腹——呼吸感极佳。",
        build_evo_01(),
    ),
    (
        "evo-02-four-bars-minimal",
        "Evo 02 / 四柱微雕 · 原版 4 列 Neo-02 最小改动版",
        "几乎原封不动保留你最喜欢的 4 列 Neo-02 节奏，仅在左柱轻添双牙、三柱轻添一颗圆肚子，克制到极致，一眼仍是极简现代图标。",
        build_evo_02(),
    ),
    (
        "evo-03-double-belly-flagship",
        "Evo 03 / 双牙双肚 · Neo-02 竖脊 × 叠肚旗舰版（最推荐！）",
        "左柱双牙（шүд）、中柱经典上下双圆肚（гэдэс × 2）配暖琥珀底块、右柱纯干净 Neo-02 竖柱收尾——现代极简与传统蒙文书写系统 100% 黄金平衡！",
        build_evo_03(),
    ),
    (
        "evo-04-belly-tooth-tail",
        "Evo 04 / 牙肚甩尾 · Neo-02 + 双牙 + 单肚 + 几何甩尾",
        "中柱只留一颗大气的圆肚子，底部顺势劈出一刀 Neo-02 几何斜切甩尾（орхиц），右柱短竖 + 暖琥珀块收束，动势极强。",
        build_evo_04(),
    ),
    (
        "evo-05-obsidian-flagship",
        "Evo 05 / 炭黑旗舰 · Evo 03 夜览炭黑配色版",
        "同款「双牙双肚」黄金骨架换上站内夜览磨砂炭黑底 + 纯白主脊 + 晴空蓝副块 + 暖琥珀，高级感直接对标 Linear / Raycast。",
        build_evo_05(),
    ),
    (
        "evo-06-paper-flagship",
        "Evo 06 / 暖纸旗舰 · Evo 03 阅读纸面配色版",
        "同款「双牙双肚」骨架换上站内暖米纸底 + 品牌蓝/深墨双色竖脊 + 暖琥珀点睛，放进纯白站内顶栏与浅色桌面毫无违和感。",
        build_evo_06(),
    ),
]

for slug, title, desc, svg_code in concepts:
    with open(os.path.join(OUT_DIR, f"{slug}.svg"), "w", encoding="utf-8") as f:
        f.write(svg_code)

cards_html = []
for slug, title, desc, svg_code in concepts:
    cards_html.append(f'''
    <article class="card">
      <div class="head">
        <div class="title">{title}</div>
        <div class="desc">{desc}</div>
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
<title>zvvnmod — Neo-02 精准进化：原汁原味现代竖柱 + 蒙古文肚子与牙</title>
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
  .top h1 {{ font-size: 25px; font-weight: 650; letter-spacing: -0.025em; }}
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
  .head {{ margin-bottom: 18px; }}
  .title {{ font-size: 16px; font-weight: 650; letter-spacing: -0.01em; }}
  .desc {{ font-size: 12.4px; color: #656974; margin-top: 4px; line-height: 1.5; }}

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
      <h1>zvvnmod — Neo-02 精准进化：原汁原味现代竖柱 + 蒙古文肚子（гэдэс）与牙（шүд）</h1>
      <p>完全保留 Neo-02 干净利落的现代几何竖柱语言，仅在竖脊上精准长出蒙古文书写系统最具辨识度的「圆肚子」与「斜牙」——不拼真字、极简高级、一眼蒙古语！</p>
    </div>
    <div class="meta">6 SURGICAL NEO-02 EVOLUTIONS · PURE SVG</div>
  </header>
  <main class="grid">
    {"".join(cards_html)}
  </main>
</body>
</html>'''

with open(os.path.join(OUT_DIR, "neo02-mongol-showcase.html"), "w", encoding="utf-8") as f:
    f.write(html)

print("Generated 6 Neo-02 Surgical Mongolian Evolutions in:", OUT_DIR)
