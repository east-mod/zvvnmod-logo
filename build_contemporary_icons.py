#!/usr/bin/env python3
"""
zvvnmod — 6 Contemporary Trend-Setting App Icon Concepts (2025–2026 Aesthetic)
Breaking free from text-cramming constraints: pure unforgettable silhouettes,
tactile minimalism, negative-space visual wit, and modern Neo-Mongolian heritage.
100% pure hand-crafted mathematical SVG geometry. Zero AI slop.
"""

import math
import os

OUT_DIR = "/home/zorigt/em_workplace/zvvnmod-logo/contemporary"
os.makedirs(OUT_DIR, exist_ok=True)


def fmt(v):
    return f"{v:.2f}".rstrip("0").rstrip(".")


# =============================================================================
# NEO 01: "折页之 Z · The Turning-Page Z"
# Aesthetic: Tactile Minimalism + Optical Wit (Arc / Stripe / Notion tier)
# Concept: A single monumental geometric `Z` sculpted as a crisp turning book
# page in mid-fold — top matte page, diagonal luminous cobalt turning leaf,
# warm amber reading-note ribbon tucked cleanly under the crease!
# Unmistakably `Z` (zvvnmod) + Open/Turning Book + Reading Note.
# =============================================================================
def build_neo_01():
    return '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1024 1024" fill="none">
  <defs>
    <linearGradient id="n1_bg" x1="0" y1="0" x2="1024" y2="1024" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#171B24"/>
      <stop offset="100%" stop-color="#0D1016"/>
    </linearGradient>
    <linearGradient id="n1_top" x1="210" y1="220" x2="810" y2="380" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#FFFFFF"/>
      <stop offset="100%" stop-color="#DCE6F5"/>
    </linearGradient>
    <linearGradient id="n1_diag" x1="780" y1="240" x2="240" y2="790" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#38A3FF"/>
      <stop offset="55%" stop-color="#0A7EF5"/>
      <stop offset="100%" stop-color="#005AD1"/>
    </linearGradient>
    <linearGradient id="n1_bot" x1="210" y1="670" x2="814" y2="804" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#EEF3FA"/>
      <stop offset="100%" stop-color="#CFDCEB"/>
    </linearGradient>
    <linearGradient id="n1_amber" x1="650" y1="540" x2="810" y2="680" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#F7A74B"/>
      <stop offset="100%" stop-color="#DC7D24"/>
    </linearGradient>
    <filter id="n1_sh" x="150" y="170" width="724" height="710" filterUnits="userSpaceOnUse">
      <feDropShadow dx="0" dy="26" stdDeviation="28" flood-color="#000000" flood-opacity="0.45"/>
    </filter>
  </defs>
  <rect width="1024" height="1024" fill="url(#n1_bg)"/>
  <!-- Subtle tactile matte architectural grid sheen -->
  <circle cx="512" cy="180" r="560" fill="#2A6EFF" opacity="0.07"/>

  <g filter="url(#n1_sh)">
    <!-- Subtle warm amber note/bookmark tab peeking from behind lower-right fold -->
    <path d="M 656 592 H 782 C 800 592, 814 606, 814 624 V 698 H 656 Z" fill="url(#n1_amber)"/>

    <!-- Top horizontal page plane of `Z` -->
    <path d="M 246 218 H 768 C 796 218, 814 236, 814 264 V 334 C 814 352, 800 366, 782 366 H 246 C 224 366, 210 350, 210 328 V 254 C 210 234, 226 218, 246 218 Z" fill="url(#n1_top)"/>

    <!-- Bottom horizontal page plane of `Z` -->
    <path d="M 242 658 H 778 C 798 658, 814 674, 814 694 V 770 C 814 790, 798 806, 778 806 H 256 C 228 806, 210 788, 210 760 V 690 C 210 672, 224 658, 242 658 Z" fill="url(#n1_bot)"/>

    <!-- Tactile crease shadows strictly beneath the blue diagonal fold -->
    <path d="M 618 238 L 768 238 L 620 366 L 516 366 Z" fill="#0B1930" opacity="0.14"/>
    <path d="M 404 658 L 508 658 L 360 786 L 222 786 Z" fill="#0B1930" opacity="0.14"/>

    <!-- Diagonal luminous turning-page ribbon connecting top-right to bottom-left -->
    <path d="M 654 218 H 768 C 804 218, 824 256, 802 288 L 406 786 C 392 800, 376 806, 356 806 H 256 C 220 806, 200 768, 222 736 L 618 238 C 628 225, 640 218, 654 218 Z" fill="url(#n1_diag)"/>

    <!-- Crisp 2px specular paper-edge highlight along turning fold -->
    <path d="M 642 232 L 244 734" stroke="#FFFFFF" stroke-width="4" stroke-linecap="round" opacity="0.34"/>
  </g>
</svg>'''


# =============================================================================
# NEO 02: "竖卷流光 · Mongolian Vertical Script Columns (Kinetic Swiss)"
# Aesthetic: Kinetic Precision Geometry (Linear / MUBI / Teenage Engineering tier)
# Concept: Translates Traditional Mongolian Vertical Script (`ᠮᠣᠩᠭᠣᠯ ᠪᠢᠴᠢᠭ`)
# into 4 ultra-clean architectural vertical columns with authentic 32° reed-pen
# oblique cuts & a floating warm amber dot (`төгсгөл` / reading bookmark):
#   - Global audience sees: iconic modern book-spines / audio-waves / minimalist art
#   - Mongolian readers instantly feel: the unmistakable rhythm of vertical script!
#   - The 4 columns' diagonal negative-space flow subtly traces an ascending East horizon!
# =============================================================================
def build_neo_02():
    # 4 stately vertical script spines on rich matte warm-white OR vibrant Tengri Blue!
    # Let's make Neo 02 in crisp luminous Tengri Blue (#0C84FA -> #005FD4) with pure white
    # calligraphic columns + 1 luminous warm-amber reed-pen diamond dot!
    # Column x positions: 204, 374, 544, 714 (width 106 each, gap 64 — exact Swiss grid!)
    # Each column has authentic Mongolian reed-pen 28° oblique top/bottom cuts and rhythmic
    # calligraphic teeth/splits (suggesting vertical words, book spines & sound bars!)
    return '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1024 1024" fill="none">
  <defs>
    <linearGradient id="n2_bg" x1="0" y1="0" x2="1024" y2="1024" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#148DFF"/>
      <stop offset="100%" stop-color="#0060DC"/>
    </linearGradient>
    <linearGradient id="n2_dot" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#FFBA63"/>
      <stop offset="100%" stop-color="#E88628"/>
    </linearGradient>
  </defs>
  <rect width="1024" height="1024" fill="url(#n2_bg)"/>

  <!-- 4 Rhythmic Vertical Mongolian-Script Columns (Book Spines × Vertical Text × Audiobook Wave) -->
  <g fill="#FFFFFF">
    <!-- Column 1 (leftmost): tall grounded spine + short lower word segment -->
    <path d="M 208 232 L 306 184 V 592 L 208 640 Z"/>
    <path d="M 208 696 L 306 648 V 792 L 208 840 Z" opacity="0.58"/>

    <!-- Column 2: upper crown segment + long flowing central spine -->
    <path d="M 376 232 L 474 184 V 338 L 376 386 Z" opacity="0.72"/>
    <path d="M 376 442 L 474 394 V 792 L 376 840 Z"/>

    <!-- Column 3: poised central tall spine (longest rhythm) -->
    <path d="M 544 232 L 642 184 V 668 L 544 716 Z"/>
    <!-- Warm amber calligraphic `tseg` / bookmark accent at bottom of Column 3 -->
    <path d="M 544 770 L 642 722 V 792 L 544 840 Z" fill="url(#n2_dot)"/>

    <!-- Column 4 (easternmost): airy ascending dual-segment finishing on right -->
    <path d="M 712 232 L 810 184 V 480 L 712 528 Z"/>
    <path d="M 712 584 L 810 536 V 692 L 712 740 Z" opacity="0.62"/>
  </g>
</svg>'''


# =============================================================================
# NEO 03: "东木成书 · The East-Tree Open Book"
# Aesthetic: Negative-Space Visual Double-Entendre (Paul Rand / Muji / Bear tier)
# Concept: `ZvvnMod` = East Tree (东木) + Reading App.
# On warm tactile archival paper (#FAF6EE), ONE razor-simple geometric silhouette:
# Two symmetrical pairs of crisp open book pages stacked vertically along a
# clean central book-spine/trunk — at first glance an iconic geometric TREE (`mod`),
# at the exact same instant stacked OPEN BOOKS, with a serene rising Eastern Sun
# circle (`zvvn`) glowing quietly at upper-right!
# Pure Bauhaus/Muji 4-shape perfection. Zero clipart.
# =============================================================================
def build_neo_03():
    return '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1024 1024" fill="none">
  <defs>
    <linearGradient id="n3_bg" x1="0" y1="0" x2="0" y2="1024" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#FDFBF7"/>
      <stop offset="100%" stop-color="#F2ECE0"/>
    </linearGradient>
    <linearGradient id="n3_blue" x1="200" y1="200" x2="820" y2="820" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#198EFF"/>
      <stop offset="100%" stop-color="#005FD4"/>
    </linearGradient>
    <linearGradient id="n3_dark" x1="512" y1="200" x2="820" y2="820" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#1B2E4B"/>
      <stop offset="100%" stop-color="#101D33"/>
    </linearGradient>
  </defs>
  <rect width="1024" height="1024" fill="url(#n3_bg)"/>

  <!-- Rising Eastern Sun (`zvvn` = East) — serene warm amber orb on upper right -->
  <circle cx="742" cy="264" r="74" fill="#E88B30"/>

  <!-- Grounded central Tree Trunk / Vertical Book Spine -->
  <rect x="488" y="704" width="48" height="142" rx="14" fill="#16253E"/>

  <!-- Tier 1 (Upper Crown): Clean architectural conifer/open-book chevron rising to a crisp apex -->
  <path d="M 494 218 L 284 446 C 272 459, 281 480, 298 480 H 494 Z" fill="url(#n3_blue)"/>
  <path d="M 530 218 L 740 446 C 752 459, 743 480, 726 480 H 530 Z" fill="url(#n3_dark)"/>

  <!-- Tier 2 (Lower Open-Book Spread): Wider architectural tree tier & fanned book pages -->
  <path d="M 494 434 L 204 714 C 192 726, 200 746, 218 746 H 494 Z" fill="url(#n3_dark)"/>
  <path d="M 530 434 L 820 714 C 832 726, 824 746, 806 746 H 530 Z" fill="url(#n3_blue)"/>
</svg>'''


# =============================================================================
# NEO 04: "双页成峰 · Sculptural Origami `VV` Mark"
# Aesthetic: Iconic Tech Monogram (Figma / Vercel / Wise / Linear tier)
# Concept: Distills `zvvnmod` into its single rarest visual fingerprint on Earth:
# the twin `VV` — sculpted as a tactile folded-paper origami ribbon on deep
# architectural obsidian. Pure geometric planes catch directional light (white +
# electric cobalt + subtle sky reflection + warm amber edge), ZERO blurry glow!
# =============================================================================
def build_neo_04():
    return '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1024 1024" fill="none">
  <defs>
    <linearGradient id="n4_bg" x1="0" y1="0" x2="1024" y2="1024" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#191D26"/>
      <stop offset="100%" stop-color="#0E1117"/>
    </linearGradient>
    <linearGradient id="n4_w" x1="180" y1="260" x2="480" y2="760" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#FFFFFF"/>
      <stop offset="100%" stop-color="#D7E2F2"/>
    </linearGradient>
    <linearGradient id="n4_b" x1="360" y1="260" x2="840" y2="760" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#3BA4FF"/>
      <stop offset="100%" stop-color="#006CE6"/>
    </linearGradient>
    <linearGradient id="n4_a" x1="650" y1="260" x2="840" y2="760" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#F6A94F"/>
      <stop offset="100%" stop-color="#DC7E24"/>
    </linearGradient>
    <filter id="n4_sh" x="100" y="210" width="824" height="620" filterUnits="userSpaceOnUse">
      <feDropShadow dx="0" dy="24" stdDeviation="26" flood-color="#000000" flood-opacity="0.45"/>
    </filter>
  </defs>
  <rect width="1024" height="1024" fill="url(#n4_bg)"/>

  <g filter="url(#n4_sh)">
    <!-- First `V` (Left): clearly separated from second `V` (60px central valley so ZERO `W` illusion!) -->
    <!-- Downstroke 1 (x: 138..354) -->
    <path d="M 138 278 H 248 L 352 746 H 248 L 138 278 Z" fill="url(#n4_w)"/>
    <!-- Upstroke 1 (x: 334..478) -->
    <path d="M 388 278 H 480 L 386 648 L 340 458 Z" fill="url(#n4_b)"/>

    <!-- Second `V` (Right): symmetrical crisp twin fold (starts at x=544 -> 64px clean center channel!) -->
    <!-- Downstroke 2 -->
    <path d="M 544 278 H 654 L 758 746 H 654 L 544 278 Z" fill="url(#n4_w)"/>
    <!-- Upstroke 2 (warm amber note-page fold!) -->
    <path d="M 794 278 H 886 L 792 648 L 746 458 Z" fill="url(#n4_a)"/>
  </g>
</svg>'''


# =============================================================================
# NEO 05: "一页晨光 · Luminous Reading Horizon"
# Aesthetic: Luminous Neo-Skeuomorphism / Apple Journal / Linear / Calm
# Concept: `Zvvn` (East Sunrise) + `Mod` (Book / Sanctuary).
# Deep midnight-prussian sky (#0E1B33). Two ultra-clean intersecting geometric
# book pages form a tranquil horizon valley, from which a luminous warm-cream
# & morning-amber Eastern sun gently rises — creating a serene, poetic,
# immediately collectible flagship icon with ZERO text!
# =============================================================================
def build_neo_05():
    return '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1024 1024" fill="none">
  <defs>
    <linearGradient id="n5_bg" x1="0" y1="0" x2="0" y2="1024" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#13294B"/>
      <stop offset="65%" stop-color="#0D1D38"/>
      <stop offset="100%" stop-color="#081224"/>
    </linearGradient>
    <linearGradient id="n5_sun" x1="512" y1="216" x2="512" y2="590" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#FFF2D6"/>
      <stop offset="55%" stop-color="#F6B05A"/>
      <stop offset="100%" stop-color="#DC7724"/>
    </linearGradient>
    <linearGradient id="n5_pgL" x1="136" y1="450" x2="512" y2="830" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#2A9DFF"/>
      <stop offset="100%" stop-color="#0066E0"/>
    </linearGradient>
    <linearGradient id="n5_pgR" x1="512" y1="450" x2="888" y2="830" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#FAF6EE"/>
      <stop offset="100%" stop-color="#DCE4F0"/>
    </linearGradient>
    <clipPath id="n5_sunClip">
      <rect x="0" y="0" width="1024" height="584"/>
    </clipPath>
  </defs>
  <rect width="1024" height="1024" fill="url(#n5_bg)"/>

  <!-- Subtle serene radial morning glow behind horizon (restrained, architectural) -->
  <circle cx="512" cy="460" r="320" fill="#F29E44" opacity="0.14"/>

  <!-- Rising Eastern Sun Orb emerging cleanly above the open book valley -->
  <g clip-path="url(#n5_sunClip)">
    <circle cx="512" cy="436" r="196" fill="url(#n5_sun)"/>
  </g>

  <!-- Minimalist Architectural Open-Book Horizon cradling the rising sun -->
  <!-- Left Page (Luminous Brand Blue) -->
  <path d="M 148 474 C 272 478, 412 522, 512 604 V 836 C 412 754, 272 710, 148 706 C 128 705, 116 692, 116 672 V 506 C 116 486, 128 473, 148 474 Z" fill="url(#n5_pgL)"/>
  <!-- Right Page (Warm Archival Cream Paper) -->
  <path d="M 876 474 C 752 478, 612 522, 512 604 V 836 C 612 754, 752 710, 876 706 C 896 705, 908 692, 908 672 V 506 C 908 486, 896 473, 876 474 Z" fill="url(#n5_pgR)"/>
  <!-- Subtle central vertical reading spine hairline -->
  <rect x="510" y="604" width="4" height="232" fill="#0B1930" opacity="0.22"/>
</svg>'''


# =============================================================================
# NEO 06: "墨书印记 · Anti-AI Tactile Ink Book-Z (Notion / Bear / Kinfolk)"
# Aesthetic: Anti-AI Warm Human Editorial (The #1 Luxury Trend of 2025–2026)
# Concept: Warm tactile archival paper (#FAF7F0). Pure confident Sumi-Ink
# (#15171A) bold architectural outline of an open book whose pages fold inside
# into a single bold calligraphic Mongolian reed-pen stroke (`Z` / bookmark),
# punctuated by ONE crisp cobalt-blue dot. Feels timeless, intellectual,
# human, calm — sits right alongside Notion & Bear on a designer's dock!
# =============================================================================
def build_neo_06():
    return '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1024 1024" fill="none">
  <defs>
    <linearGradient id="n6_bg" x1="0" y1="0" x2="0" y2="1024" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#FDFBF7"/>
      <stop offset="100%" stop-color="#F2EDE2"/>
    </linearGradient>
  </defs>
  <rect width="1024" height="1024" fill="url(#n6_bg)"/>

  <!-- Tactile Sumi-Ink Editorial Mark: Rounded Square Book Frame + Bold Diagonal Z-Ribbon + Cobalt Seal Dot -->
  <g>
    <!-- Crisp thick architectural book-cover frame (Notion-grade bold clean linework!) -->
    <rect x="176" y="176" width="672" height="672" rx="136" stroke="#15171C" stroke-width="56" fill="#FFFFFF"/>

    <!-- Sculpted Mongolian Reed-Pen `Z` carved boldly inside the frame -->
    <path d="M 332 342 L 692 342 L 692 414 L 464 606 L 692 606 L 664 684 L 332 684 L 332 612 L 560 420 L 360 420 Z" fill="#15171C"/>

    <!-- Single crisp Cobalt Brand-Blue bookmark/sun circle nestled cleanly at upper-left interior?
         Actually, even smarter: a crisp vertical cobalt bookmark ribbon clipped cleanly over the top-right book frame! -->
    <path d="M 624 148 H 726 V 312 L 675 274 L 624 312 Z" fill="#007BF5"/>
  </g>
</svg>'''


concepts = [
    (
        "neo-01-folded-z",
        "Neo 01 / 折页之 Z · The Turning-Page Z",
        "【触感极简 × 视觉双关】Arc / Stripe 级别审美：一个字母 `Z` 同时是一页正在翻开的立体书页，折缝下藏一抹站内暖琥珀笔记签。极简、国际、3米外一眼认出。",
        build_neo_01(),
    ),
    (
        "neo-02-vertical-script",
        "Neo 02 / 竖卷流光 · Mongolian Vertical Columns",
        "【文化现代转译 × 几何韵律】Linear / Teenage Engineering 级先锋感：用 4 列带蒙古芦苇笔切角的现代竖脊柱，同时隐喻「传统蒙文竖排 + 书脊 + 有声书声波」，零文字堆砌。",
        build_neo_02(),
    ),
    (
        "neo-03-east-tree-book",
        "Neo 03 / 东木成书 · East Tree × Open Book",
        "【负空间巧思 × 无印/北欧禅意】把「东木（ZvvnMod）」和「翻开的书」融为同一个 4 笔画几何体：层叠翻开的书页长成一棵树，右上升起东方暖日，毫无传统素材俗气。",
        build_neo_03(),
    ),
    (
        "neo-04-origami-vv",
        "Neo 04 / 双峰折纸 · Sculptural Origami VV",
        "【标志性科技单标】Figma / Vercel 级品牌感：把全词最稀缺的 `VV` 基因雕琢成深炭底上的高光折纸双峰（白纸面 + 晴空蓝折翼 + 暖琥珀笔记边），极度利落现代。",
        build_neo_04(),
    ),
    (
        "neo-05-morning-horizon",
        "Neo 05 / 一页晨光 · Luminous Reading Horizon",
        "【诗意微质感】Apple Journal / Calm 级高级审美：午夜蓝底上，蓝白两页书构成宁静地平线，一轮东方暖日从书谷升起——点题「东（Zvvn）+ 阅读净土」，越看越治愈。",
        build_neo_05(),
    ),
    (
        "neo-06-editorial-ink-z",
        "Neo 06 / 墨书蓝签 · Anti-AI Editorial Ink",
        "【反 AI 温润编辑风】Notion / Bear / Kinfolk 2025–2026 最火高级感：米白纸底 + 浑厚墨黑书框与芦苇切 `Z` + 一枚穿框而过的品牌蓝书签，冷静、克制、知识分子审美拉满。",
        build_neo_06(),
    ),
]

for slug, title, desc, svg_code in concepts:
    with open(os.path.join(OUT_DIR, f"{slug}.svg"), "w", encoding="utf-8") as f:
        f.write(svg_code)

# Build a Museum-Grade Contemporary App Icon Showcase with real-world dock comparison!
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
          <span class="cap">1024px Master</span>
        </div>
        <div class="right-col">
          <div class="wall lw">
            <span class="wtag">iOS 浅色桌面 · 设计师首屏同框</span>
            <div class="dock">
              <div class="slot"><div class="sq sm-sq">{svg_code}</div><span>zvvnmod</span></div>
              <div class="slot"><div class="peer p-notion">N</div><span>Notion</span></div>
              <div class="slot"><div class="peer p-linear"><i></i></div><span>Linear</span></div>
              <div class="slot"><div class="peer p-books"><i></i></div><span>图书</span></div>
            </div>
          </div>
          <div class="wall dw">
            <span class="wtag">iOS 深色桌面 · 设计师首屏同框</span>
            <div class="dock">
              <div class="slot"><div class="sq sm-sq">{svg_code}</div><span>zvvnmod</span></div>
              <div class="slot"><div class="peer p-notion">N</div><span>Notion</span></div>
              <div class="slot"><div class="peer p-linear"><i></i></div><span>Linear</span></div>
              <div class="slot"><div class="peer p-books"><i></i></div><span>图书</span></div>
            </div>
          </div>
          <div class="micro-bar">
            <span class="mtag">微尺寸 &amp; 站内实测</span>
            <div class="m-items">
              <div class="sq s36">{svg_code}</div>
              <div class="sq s24">{svg_code}</div>
              <div class="circ s36">{svg_code}</div>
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
<title>zvvnmod — 2025–2026 前沿创意审美 App Icon 提案（完全跳出限制）</title>
<style>
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  body {{
    font-family: -apple-system, BlinkMacSystemFont, "SF Pro Display", "Inter", "PingFang SC", sans-serif;
    background: #efefec;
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

  .micro-bar {{
    background: #f6f6f3; border: 1px solid #e9e9e3; border-radius: 11px;
    padding: 7px 14px; display: flex; align-items: center; justify-content: space-between;
  }}
  .mtag {{ font-size: 9px; font-weight: 700; letter-spacing: 0.06em; color: #848891; }}
  .m-items {{ display: flex; align-items: center; gap: 12px; }}
  .s36 {{ width: 36px; height: 36px; box-shadow: 0 2px 6px rgba(0,0,0,0.12); }}
  .s24 {{ width: 24px; height: 24px; border-radius: 6px; box-shadow: 0 1px 4px rgba(0,0,0,0.12); }}
  .circ {{ border-radius: 50%; overflow: hidden; flex-shrink: 0; }}
</style>
</head>
<body>
  <header class="top">
    <div>
      <h1>zvvnmod — 2025–2026 前沿创意审美 App Icon 提案（完全跳出限制）</h1>
      <p>放弃在图标里硬塞 7 个字母，回归顶级当代应用图标本质：一个过目不忘的纯粹剪影 × 触感极简 × 负空间双关 × 蒙古文化现代转译</p>
    </div>
    <div class="meta">6 CONTEMPORARY CONCEPTS · PURE SVG</div>
  </header>
  <main class="grid">
    {"".join(cards_html)}
  </main>
</body>
</html>'''

with open(os.path.join(OUT_DIR, "contemporary-showcase.html"), "w", encoding="utf-8") as f:
    f.write(html)

print("Generated 6 Contemporary App Icons in:", OUT_DIR)
