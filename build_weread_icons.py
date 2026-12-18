#!/usr/bin/env python3
"""
zvvnmod — 4 "WeRead-Spirit × zvvnmod Soul" App Icon Concepts (1024x1024 Pure SVG)
Combines the iconic clarity & warmth of top reading apps (WeRead / Apple Books / Readwise)
with zvvnmod's actual product & visual DNA:
  - Reading books + taking notes (warm amber note-bar #d9822b / #fcfaf4 note card)
  - Brand sky blue (#0084ff) + Dark reading ink (#121315)
  - Traditional Mongolian vertical-scroll typography (`zvvn` | `mod`)
Zero AI 3D gloss, zero clutter — 100% crisp geometric vector paths.
"""

import os
import sys

sys.path.insert(0, "/home/zorigt/em_workplace/zvvnmod-logo")
from build_logos import fmt, ellipse_path, build_geo_m, build_geo_d
from build_app_icons import build_geo_row_zvvn, build_geo_row_mod

OUT_DIR = "/home/zorigt/em_workplace/zvvnmod-logo/weread-style"
os.makedirs(OUT_DIR, exist_ok=True)


# =============================================================================
# READ 01: "双页东木 · Open Book (`zvvn` | `mod`)"
# Pure WeRead-level airy white background (#FFFFFF -> #F4F7FB).
# Center hero: A crisp, modern sky-blue open book (#0E88FF -> #0066E0) with
# subtle architectural page depth and a warm amber reading-note bookmark (#E89238)
# peeking from the right page!
# Left page carries clean white `zvvn`, Right page carries clean white `mod` —
# the central book spine naturally splits the two syllables `zvvn | mod`!
# =============================================================================
def build_read_01():
    # Condensed crisp glyphs so `zvvn` fits cleanly on Left Page and `mod` on Right Page!
    S, H = 13.0, 11.2
    r1_p, _, w1 = build_geo_row_zvvn(S=S, H=H, condensed=True)  # w1 ~ 178, y: 28..102
    r2_p, w2 = build_geo_row_mod(S=S, H=H, condensed=True)      # w2 ~ 186, y: 6..102

    # Book geometry inside 1024x1024:
    # Total book width: x = 114 .. 910 (width 796), y = 210 .. 810 (height 600)
    # Center spine x = 512!
    # Left page:  x = 128 .. 512 (width 384)
    # Right page: x = 512 .. 896 (width 384)
    # Slight graceful architectural book curve at top & bottom spine!
    # Scale `zvvn` & `mod` identically to fit generously inside each 384px page (~286px wide!)
    sc = 1.54
    # Center `zvvn` on left page (center x = 316), baseline aligned with `mod` on right page (center x = 708)!
    tx1 = 316.0 - (w1 * sc) / 2.0
    tx2 = 708.0 - (w2 * sc) / 2.0
    # Vertical baseline alignment: y_mid of x-height (65.0) at book visual center y = 524
    ty = 528.0 - 65.0 * sc

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1024 1024" fill="none">
  <defs>
    <linearGradient id="bgR1" x1="0" y1="0" x2="0" y2="1024" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#FFFFFF"/>
      <stop offset="100%" stop-color="#F2F6FC"/>
    </linearGradient>
    <linearGradient id="leftPg" x1="128" y1="220" x2="512" y2="800" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#1E94FF"/>
      <stop offset="100%" stop-color="#0070EC"/>
    </linearGradient>
    <linearGradient id="rightPg" x1="512" y1="220" x2="896" y2="800" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#0A7EF5"/>
      <stop offset="100%" stop-color="#005CD6"/>
    </linearGradient>
    <linearGradient id="spineShadow" x1="476" y1="0" x2="512" y2="0" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#003E99" stop-opacity="0"/>
      <stop offset="100%" stop-color="#003580" stop-opacity="0.28"/>
    </linearGradient>
    <filter id="bookDrop" x="80" y="180" width="864" height="690" filterUnits="userSpaceOnUse">
      <feDropShadow dx="0" dy="22" stdDeviation="24" flood-color="#0055CC" flood-opacity="0.16"/>
    </filter>
  </defs>
  <rect width="1024" height="1024" fill="url(#bgR1)"/>

  <!-- Subtle stacked paper deck behind book bottom -->
  <path d="M 134 794 C 240 778, 396 782, 512 824 C 628 782, 784 778, 890 794 V 814 C 784 798, 628 804, 512 846 C 396 804, 240 798, 134 814 Z" fill="#C9DCF7"/>

  <g filter="url(#bookDrop)">
    <!-- Left Open Page -->
    <path d="M 166 232 C 266 226, 412 238, 512 282 V 812 C 412 768, 266 756, 166 762 C 138 764, 122 746, 122 720 V 274 C 122 248, 138 234, 166 232 Z" fill="url(#leftPg)"/>
    <!-- Right Open Page -->
    <path d="M 858 232 C 758 226, 612 238, 512 282 V 812 C 612 768, 758 756, 858 762 C 886 764, 902 746, 902 720 V 274 C 902 248, 886 234, 858 232 Z" fill="url(#rightPg)"/>
    <!-- Subtle inner gutter crease -->
    <path d="M 476 266 L 512 282 V 812 L 476 796 Z" fill="url(#spineShadow)"/>
    <line x1="512" y1="282" x2="512" y2="812" stroke="#FFFFFF" stroke-width="4" opacity="0.22"/>
    <!-- Warm amber reading-note bookmark ribbon on top-right page (site note accent #d9822b!) -->
    <path d="M 738 231 L 814 231 V 342 L 776 314 L 738 342 Z" fill="#F09A3E"/>
  </g>

  <!-- Left Page: crisp white `zvvn` | Right Page: crisp white `mod` -->
  <g fill="#FFFFFF" fill-rule="evenodd">
    <g transform="translate({fmt(tx1)}, {fmt(ty)}) scale({fmt(sc)})">
      {"".join(f'<path d="{p}"/>' for p in r1_p)}
    </g>
    <g transform="translate({fmt(tx2)}, {fmt(ty)}) scale({fmt(sc)})">
      {"".join(f'<path d="{p}"/>' for p in r2_p)}
    </g>
  </g>
</svg>'''
    return svg


# =============================================================================
# READ 02: "折页便签 · Reading Page & Note Highlight (`zvvnmod`)"
# Brand Sky-Blue background (#0E88FF -> #0064DF), framing a single crisp, tactile
# warm-cream reading & note page (#FDFBF6) with a softly folded bottom-right page
# corner + the site's signature warm-amber vertical note-highlight bar (#E69034)
# on the left margin! Inside the page sits our sharp dark-ink `zvvn` / `mod`.
# Instantly communicates: "Read Books + Highlight Notes + zvvnmod"!
# =============================================================================
def build_read_02():
    S, H = 12.6, 10.8
    r1_p, _, w1 = build_geo_row_zvvn(S=S, H=H, condensed=True)
    r2_p, w2 = build_geo_row_mod(S=S, H=H, condensed=True)

    # Page card: x = 166..858 (w = 692), y = 136..888 (h = 752), rx = 76, folded corner bottom-right!
    # Left amber note bar inside page: x = 224, y = 228..796, width = 22
    # Text block centered cleanly in remaining page area (x: 274 .. 810 -> center 542)
    sc = 2.48
    tx1 = 544.0 - (w1 * sc) / 2.0
    tx2 = 544.0 - (w2 * sc) / 2.0
    dy = 108.0
    total_h = (102.0 + dy) - 28.0
    y_off = 512.0 - (total_h * sc) / 2.0 - 28.0 * sc

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1024 1024" fill="none">
  <defs>
    <linearGradient id="bgR2" x1="0" y1="0" x2="1024" y2="1024" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#1993FF"/>
      <stop offset="100%" stop-color="#0066E6"/>
    </linearGradient>
    <linearGradient id="paperR2" x1="166" y1="136" x2="858" y2="888" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#FFFFFF"/>
      <stop offset="100%" stop-color="#F7F2E7"/>
    </linearGradient>
    <filter id="pageDrop" x="120" y="100" width="784" height="844" filterUnits="userSpaceOnUse">
      <feDropShadow dx="0" dy="20" stdDeviation="24" flood-color="#003B99" flood-opacity="0.26"/>
    </filter>
  </defs>
  <rect width="1024" height="1024" fill="url(#bgR2)"/>

  <!-- Tactile Reading & Note Page Card with soft dog-ear page turn at bottom-right -->
  <g filter="url(#pageDrop)">
    <path d="M 238 136 H 786 C 826 136, 858 168, 858 208 V 740 L 710 888 H 238 C 198 888, 166 856, 166 816 V 208 C 166 168, 198 136, 238 136 Z" fill="url(#paperR2)"/>
    <!-- Crisp page-turn curl triangle at bottom-right -->
    <path d="M 858 740 L 710 888 V 786 C 710 760, 730 740, 756 740 Z" fill="#DDE6F5"/>
    <!-- Subtle shadow edge under curled corner -->
    <path d="M 710 888 L 710 786 C 710 760, 730 740, 756 740 L 858 740" stroke="#0052BF" stroke-width="2" opacity="0.10"/>
  </g>

  <!-- Signature zvvnmod Reading-Note Vertical Amber Highlight Bar (matches site --note-accent-bar!) -->
  <rect x="228" y="238" width="22" height="548" rx="11" fill="#E58D32"/>

  <!-- Bespoke Vertical-Scroll `zvvn` / `mod` printed on the page in deep ink blue-black -->
  <g fill="#12233D" fill-rule="evenodd">
    <g transform="translate({fmt(tx1)}, {fmt(y_off)}) scale({fmt(sc)})">
      {"".join(f'<path d="{p}"/>' for p in r1_p)}
    </g>
    <g transform="translate({fmt(tx2)}, {fmt(y_off + dy * sc)}) scale({fmt(sc)})">
      {"".join(f'<path d="{p}"/>' for p in r2_p)}
    </g>
  </g>
</svg>'''
    return svg


# =============================================================================
# READ 03: "白底蓝书 · Minimal WeRead-Spirit Hardcover + Tamga Typography"
# Pure bright white background (WeRead / Apple Books / Bear home-screen freshness!),
# centered sky-blue minimalist hardcover book (#128BFF -> #006CEB) with a clean
# lighter-blue left binding spine, a warm amber bookmark ribbon peeking out top,
# and our beloved crisp condensed `zvvn` / `mod` stamped directly on the cover!
# =============================================================================
def build_read_03():
    S, H = 12.6, 10.8
    r1_p, _, w1 = build_geo_row_zvvn(S=S, H=H, condensed=True)
    r2_p, w2 = build_geo_row_mod(S=S, H=H, condensed=True)

    # Hardcover book: x = 186 .. 838 (w = 652), y = 132 .. 892 (h = 760)
    # Spine left band: x = 186 .. 278 (w = 92)
    # Cover face: x = 278 .. 838 (w = 560, center = 558)
    sc = 2.38
    tx1 = 558.0 - (w1 * sc) / 2.0
    tx2 = 558.0 - (w2 * sc) / 2.0
    dy = 108.0
    total_h = (102.0 + dy) - 28.0
    y_off = 526.0 - (total_h * sc) / 2.0 - 28.0 * sc

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1024 1024" fill="none">
  <defs>
    <linearGradient id="bgR3" x1="0" y1="0" x2="0" y2="1024" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#FFFFFF"/>
      <stop offset="100%" stop-color="#F4F6FA"/>
    </linearGradient>
    <linearGradient id="coverR3" x1="278" y1="132" x2="838" y2="892" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#1993FF"/>
      <stop offset="100%" stop-color="#0069E5"/>
    </linearGradient>
    <linearGradient id="spineR3" x1="186" y1="132" x2="278" y2="892" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#0A76EB"/>
      <stop offset="100%" stop-color="#0055C4"/>
    </linearGradient>
    <filter id="bookR3Drop" x="140" y="104" width="744" height="840" filterUnits="userSpaceOnUse">
      <feDropShadow dx="0" dy="20" stdDeviation="24" flood-color="#0056CC" flood-opacity="0.18"/>
    </filter>
  </defs>
  <rect width="1024" height="1024" fill="url(#bgR3)"/>

  <g filter="url(#bookR3Drop)">
    <!-- White paper block peeking subtly along right edge (depth cue!) -->
    <rect x="216" y="156" width="636" height="712" rx="56" fill="#E3ECFA"/>
    <!-- Main Blue Hardcover Book -->
    <path d="M 244 132 H 782 C 813 132, 838 157, 838 188 V 836 C 838 867, 813 892, 782 892 H 244 C 212 892, 186 866, 186 834 V 190 C 186 158, 212 132, 244 132 Z" fill="url(#coverR3)"/>
    <!-- Left Spine Band -->
    <path d="M 244 132 H 278 V 892 H 244 C 212 892, 186 866, 186 834 V 190 C 186 158, 212 132, 244 132 Z" fill="url(#spineR3)"/>
    <!-- Crisp tactile hinge groove -->
    <rect x="278" y="132" width="4" height="760" fill="#003E99" opacity="0.24"/>
    <rect x="282" y="132" width="3" height="760" fill="#FFFFFF" opacity="0.20"/>
    <!-- Warm amber bookmark ribbon -->
    <path d="M 692 132 H 760 V 248 L 726 222 L 692 248 Z" fill="#F29B3E"/>
  </g>

  <!-- Crisp pure-white Tamga-style `zvvn` / `mod` on the cover -->
  <g fill="#FFFFFF" fill-rule="evenodd">
    <g transform="translate({fmt(tx1)}, {fmt(y_off)}) scale({fmt(sc)})">
      {"".join(f'<path d="{p}"/>' for p in r1_p)}
    </g>
    <g transform="translate({fmt(tx2)}, {fmt(y_off + dy * sc)}) scale({fmt(sc)})">
      {"".join(f'<path d="{p}"/>' for p in r2_p)}
    </g>
  </g>
</svg>'''
    return svg


# =============================================================================
# READ 04: "翻页双峰书 · Book-Pages Formed by `vv` + `zvvnmod`"
# The ultimate original brand icon in WeRead's clean white-and-blue universe:
# Pure bright white icon canvas. In the upper center, a crisp geometric open-book
# / twin-page emblem shaped natively from our signature `vv` (left sky-blue page,
# right deeper cobalt page, warm amber note-pen nib / bookmark dot nestled at the
# central fold!). Below it sits the clean dark-ink `zvvnmod` signature.
# Zero similarity to WeRead's silhouette, 100% same level of modern clarity!
# =============================================================================
def build_read_04():
    # Build crisp full `zvvnmod` wordmark for lower band
    S, H = 14.4, 12.4
    z_r1, z_acc, w_r1 = build_geo_row_zvvn(S=S, H=H, folio_split=True)
    m_p, m_end = build_geo_m(w_r1 + 11.5, 21.5, S, H, 40.0, 100.0, 1.8)
    ox = m_end + 10.5
    ow = 61.0
    o_p = (
        ellipse_path(ox + ow / 2.0, 70.0, ow / 2.0, 31.8, False) + " " +
        ellipse_path(ox + ow / 2.0, 70.0, ow / 2.0 - S, 31.8 - H, True)
    )
    d_p, full_w = build_geo_d(ox + ow + 9.5, 59.5, S, H, 40.0, 100.0, 12.0, 1.8)

    sc_wm = 758.0 / full_w
    tx_wm = (1024.0 - full_w * sc_wm) / 2.0
    ty_wm = 720.0 - 40.0 * sc_wm

    # Construct an ultra-clean architectural Open Book whose fanned pages literally read as twin `vv` peaks!
    # Center x = 512, top ~ 196, bottom spine ~ 580
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1024 1024" fill="none">
  <defs>
    <linearGradient id="bgR4" x1="0" y1="0" x2="0" y2="1024" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#FFFFFF"/>
      <stop offset="100%" stop-color="#F3F6FB"/>
    </linearGradient>
    <linearGradient id="blueA" x1="180" y1="190" x2="512" y2="590" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#289BFF"/>
      <stop offset="100%" stop-color="#0074F0"/>
    </linearGradient>
    <linearGradient id="blueB" x1="512" y1="190" x2="844" y2="590" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#0A7DF2"/>
      <stop offset="100%" stop-color="#0055CC"/>
    </linearGradient>
  </defs>
  <rect width="1024" height="1024" fill="url(#bgR4)"/>

  <!-- Sculptural Open-Book `vv` Emblem: two crisp folded pages forming twin V-valleys -->
  <g>
    <!-- Left Open Page (forms first V-fold with clean rounded architectural corners) -->
    <path d="M 184 226 C 184 206, 200 192, 220 194 L 352 214 L 494 494 L 380 562 C 362 572, 340 564, 330 546 L 188 248 C 185 241, 184 233, 184 226 Z" fill="url(#blueA)"/>
    <!-- Inner left rising page highlight -->
    <path d="M 356 214 L 462 198 C 482 195, 498 210, 498 230 V 494 Z" fill="#8DC6FF"/>

    <!-- Right Open Page (forms second V-fold symmetrically!) -->
    <path d="M 840 226 C 840 206, 824 192, 804 194 L 672 214 L 530 494 L 644 562 C 662 572, 684 564, 694 546 L 836 248 C 839 241, 840 233, 840 226 Z" fill="url(#blueB)"/>
    <!-- Inner right rising page highlight (warmer amber note-page peek!) -->
    <path d="M 668 214 L 562 198 C 542 195, 526 210, 526 230 V 494 Z" fill="#F29B3E"/>
  </g>

  <!-- Crisp full `zvvnmod` bespoke wordmark below -->
  <g transform="translate({fmt(tx_wm)}, {fmt(ty_wm)}) scale({fmt(sc_wm)})" fill="#131924" fill-rule="evenodd">
    {"".join(f'<path d="{p}"/>' for p in z_r1)}
    {"".join(f'<path d="{p}" fill="#007AF5"/>' for p in z_acc)}
    <path d="{m_p}"/>
    <path d="{o_p}"/>
    <path d="{d_p}"/>
  </g>
</svg>'''
    return svg


concepts = [
    (
        "read-01-open-book-split",
        "Read 01 / 翻开东木 · Open Book (`zvvn` | `mod`)",
        "最接近「微信读书」的极简白底+晴空蓝翻开书造型：左页印 zvvn、右页印 mod，书脊中缝天然断词，右上点缀站内同款暖琥珀笔记书签。",
        build_read_01(),
    ),
    (
        "read-02-note-page",
        "Read 02 / 书页批注 · Reading Page & Note",
        "同时点题「看书 + 写笔记」：晴空蓝底托起一张微卷折角的暖纸书页，左侧直接植入站内笔记卡标志性的琥珀批注竖线，高级且独一无二。",
        build_read_02(),
    ),
    (
        "read-03-blue-hardcover",
        "Read 03 / 白底蓝精装 · Clean Hardcover + 方印字",
        "融合你喜欢的 App 04 修长方印字体 + 微信读书式清爽白底蓝书：高呼吸感白底上立一本晴空蓝精装书 + 暖琥珀书签，极度耐看。",
        build_read_03(),
    ),
    (
        "read-04-folio-vv-book",
        "Read 04 / 双峰翻页书 · Geometric `vv` Book + `zvvnmod`",
        "抽象几何进化版：两页翻开的书页自然构成双峰 `vv` 造型（配一页暖琥珀笔记折页），下方托起完整 `zvvnmod`，图形记忆点极强。",
        build_read_04(),
    ),
]

for slug, title, desc, svg_code in concepts:
    with open(os.path.join(OUT_DIR, f"{slug}.svg"), "w", encoding="utf-8") as f:
        f.write(svg_code)

# Build real-world iOS Home Screen + WeRead Comparison & Site Harmony Board!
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
          <span class="sub">1024px · iOS App Icon</span>
        </div>

        <div class="right-col">
          <!-- iOS Home Screen sitting right next to Reading / Notes / Calendar apps -->
          <div class="wall lw">
            <span class="wtag">iOS 浅色桌面实测</span>
            <div class="dock">
              <div class="app-slot">
                <div class="sq sm-sq">{svg_code}</div>
                <span>zvvnmod</span>
              </div>
              <div class="app-slot">
                <div class="dummy d-wr"><i></i><i></i></div>
                <span>读书类</span>
              </div>
              <div class="app-slot">
                <div class="dummy d-nt"></div>
                <span>备忘录</span>
              </div>
              <div class="app-slot">
                <div class="dummy d-bk"></div>
                <span>图书</span>
              </div>
            </div>
          </div>

          <div class="wall dw">
            <span class="wtag">iOS 深色桌面实测</span>
            <div class="dock">
              <div class="app-slot">
                <div class="sq sm-sq">{svg_code}</div>
                <span>zvvnmod</span>
              </div>
              <div class="app-slot">
                <div class="dummy d-wr"><i></i><i></i></div>
                <span>读书类</span>
              </div>
              <div class="app-slot">
                <div class="dummy d-nt"></div>
                <span>备忘录</span>
              </div>
              <div class="app-slot">
                <div class="dummy d-bk"></div>
                <span>图书</span>
              </div>
            </div>
          </div>

          <!-- Scale & Site Header Check -->
          <div class="site-strip">
            <div class="mini-nav light-n">
              <div class="sq xs-sq">{svg_code}</div>
              <b>ZvvnMod</b>
              <span class="dot-b"></span>
            </div>
            <div class="mini-nav dark-n">
              <div class="sq xs-sq">{svg_code}</div>
              <b>ZvvnMod</b>
              <span class="dot-a"></span>
            </div>
            <div class="mini-scales">
              <div class="sq s36">{svg_code}</div>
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
<title>zvvnmod — 微信读书气质 × 看书与笔记 App Icon 方案</title>
<style>
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  body {{
    font-family: -apple-system, BlinkMacSystemFont, "SF Pro Display", "Inter", "PingFang SC", sans-serif;
    background: #f1f3f6;
    color: #15171c;
    padding: 36px 34px 54px;
    -webkit-font-smoothing: antialiased;
  }}
  .top {{
    max-width: 1380px; margin: 0 auto 26px;
    display: flex; justify-content: space-between; align-items: flex-end;
    border-bottom: 1px solid #dce0e7; padding-bottom: 16px;
  }}
  .top h1 {{ font-size: 24px; font-weight: 650; letter-spacing: -0.02em; }}
  .top p {{ font-size: 13px; color: #636874; margin-top: 5px; }}
  .meta {{ font-size: 11px; color: #828794; letter-spacing: 0.08em; text-transform: uppercase; }}

  .grid {{
    max-width: 1380px; margin: 0 auto;
    display: grid; grid-template-columns: 1fr 1fr; gap: 22px;
  }}
  .card {{
    background: #ffffff; border: 1px solid #e3e6ec; border-radius: 18px;
    padding: 22px 24px 24px; box-shadow: 0 1px 3px rgba(0,0,0,0.03);
  }}
  .head {{ margin-bottom: 18px; }}
  .title {{ font-size: 16px; font-weight: 650; letter-spacing: -0.01em; }}
  .desc {{ font-size: 12.4px; color: #646974; margin-top: 4px; line-height: 1.5; }}

  .row {{ display: grid; grid-template-columns: 168px 1fr; gap: 18px; align-items: center; }}
  .hero-col {{ display: flex; flex-direction: column; align-items: center; gap: 9px; }}
  .sq {{
    overflow: hidden; border-radius: 22.5%;
    box-shadow: 0 10px 26px rgba(0,40,100,0.12), 0 1px 3px rgba(0,0,0,0.08), inset 0 0 0 0.5px rgba(0,0,0,0.07);
    flex-shrink: 0;
  }}
  .sq svg, .circ svg {{ display: block; width: 100%; height: 100%; }}
  .hero-sq {{ width: 160px; height: 160px; }}
  .sub {{ font-size: 10.5px; color: #878c96; font-weight: 500; }}

  .right-col {{ display: flex; flex-direction: column; gap: 10px; }}
  .wall {{ border-radius: 14px; padding: 11px 14px 9px; position: relative; }}
  .lw {{ background: linear-gradient(135deg, #e8f0fa 0%, #f5efe7 55%, #e7f3ee 100%); border: 1px solid #e1e6ef; }}
  .dw {{ background: linear-gradient(135deg, #161b26 0%, #1b1826 55%, #11161f 100%); }}
  .wtag {{ position: absolute; top: 6px; right: 10px; font-size: 8.5px; font-weight: 700; opacity: 0.48; }}
  .dw .wtag {{ color: #fff; }}

  .dock {{ display: flex; gap: 16px; margin-top: 5px; }}
  .app-slot {{ display: flex; flex-direction: column; align-items: center; gap: 4px; }}
  .app-slot span {{ font-size: 10px; font-weight: 500; color: #22262e; }}
  .dw .app-slot span {{ color: #edf0f7; }}
  .sm-sq {{ width: 52px; height: 52px; box-shadow: 0 4px 10px rgba(0,0,0,0.14); }}

  .dummy {{
    width: 52px; height: 52px; border-radius: 22.5%; opacity: 0.52;
    display: flex; align-items: center; justify-content: center; gap: 3px;
  }}
  .d-wr {{ background: #ffffff; border: 1px solid rgba(0,0,0,0.08); padding: 12px; }}
  .d-wr i {{ display: block; width: 12px; height: 22px; border-radius: 3px; background: #1e90ff; }}
  .d-nt {{ background: linear-gradient(180deg, #f3c130 0%, #f3c130 28%, #ffffff 28%); }}
  .d-bk {{ background: linear-gradient(135deg, #ff9933, #f06e1f); }}

  .site-strip {{ display: grid; grid-template-columns: 1fr 1fr auto; gap: 8px; align-items: center; }}
  .mini-nav {{
    height: 38px; border-radius: 10px; padding: 0 10px;
    display: flex; align-items: center; gap: 7px; font-size: 11.5px;
  }}
  .light-n {{ background: #ffffff; border: 1px solid #e6e8ee; color: #0084ff; }}
  .dark-n {{ background: #1c1d20; border: 1px solid #2b2d34; color: #4a9eff; }}
  .mini-nav b {{ font-family: ui-monospace, monospace; font-weight: 700; }}
  .xs-sq {{ width: 22px; height: 22px; border-radius: 6px; box-shadow: 0 1px 3px rgba(0,0,0,0.12); }}
  .dot-b {{ margin-left: auto; width: 8px; height: 8px; border-radius: 99px; background: #0084ff; opacity: 0.35; }}
  .dot-a {{ margin-left: auto; width: 8px; height: 8px; border-radius: 99px; background: #d9923e; opacity: 0.7; }}
  .mini-scales {{ display: flex; gap: 8px; align-items: center; padding-left: 4px; }}
  .s36 {{ width: 36px; height: 36px; box-shadow: 0 2px 6px rgba(0,0,0,0.12); }}
  .circ {{ border-radius: 50%; overflow: hidden; flex-shrink: 0; }}
</style>
</head>
<body>
  <header class="top">
    <div>
      <h1>zvvnmod — 微信读书气质 × 看书与笔记 App Icon 探索</h1>
      <p>极简白纸与晴空蓝（#0084ff）+ 站内书摘暖琥珀（#d9822b）+ 原创英文名 zvvnmod · 让用户一眼认出「这是我的蒙古文书房」</p>
    </div>
    <div class="meta">4 READING-APP CONCEPTS · PURE SVG</div>
  </header>
  <main class="grid">
    {"".join(cards_html)}
  </main>
</body>
</html>'''

with open(os.path.join(OUT_DIR, "weread-showcase.html"), "w", encoding="utf-8") as f:
    f.write(html)

print("Generated 4 WeRead-style zvvnmod App Icons in:", OUT_DIR)
