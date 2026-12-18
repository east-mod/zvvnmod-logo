#!/usr/bin/env python3
"""
zvvnmod — Neo-02 3-Column Pure-White Canvas × Blue & Deep-Green Mix Explorations
Starts with the exact Left-Right swap of `neo-02-bg-01-white-blue-green-twin.svg`
(putting Deep Green on the LEFT = Mongolian `Зүүн` East/Left!) plus 5 creative
Blue × Deep-Green color-mixing surprises, ALL on pure clean white canvas.
Does NOT overwrite any existing files!
"""

import os

OUT_DIR = "/home/zorigt/em_workplace/zvvnmod-logo/neo02-white-mix"
os.makedirs(OUT_DIR, exist_ok=True)


def build_white_mix_svg(
    gid,
    c1_t_fill, c1_t_op,
    c1_b_fill, c1_b_op,
    c2_t_fill, c2_t_op,
    c2_b_fill, c2_b_op,
    c3_t_fill, c3_t_op,
    c3_b_fill, c3_b_op,
    swap_lr=True,
    extra_defs="",
):
    """
    When swap_lr=True: Col 1 gets the taller split (618/682) and Col 3 gets the 544/608 split
    — exact horizontal mirror of `bg-01`'s left & right columns so Green sits naturally on the Left!
    """
    if swap_lr:
        c1_tr, c1_tl, c1_br, c1_bl = 618, 682, 682, 746
        c3_tr, c3_tl, c3_br, c3_bl = 544, 608, 608, 672
    else:
        c1_tr, c1_tl, c1_br, c1_bl = 544, 608, 608, 672
        c3_tr, c3_tl, c3_br, c3_bl = 618, 682, 682, 746

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1024 1024" fill="none">
  <defs>
    <linearGradient id="{gid}_bg" x1="0" y1="0" x2="0" y2="1024" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#FFFFFF"/>
      <stop offset="100%" stop-color="#F4F7FA"/>
    </linearGradient>
    <linearGradient id="{gid}_blue" x1="224" y1="184" x2="800" y2="840" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#3696EC"/>
      <stop offset="100%" stop-color="#1372D2"/>
    </linearGradient>
    <linearGradient id="{gid}_dgreen" x1="224" y1="184" x2="800" y2="840" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#209040"/>
      <stop offset="100%" stop-color="#14802C"/>
    </linearGradient>
    {extra_defs}
  </defs>
  <rect width="1024" height="1024" fill="url(#{gid}_bg)"/>
  <g>
    <!-- Column 1 (Left, x=224..356) -->
    <path d="M 224 248 L 356 184 V {c1_tr} L 224 {c1_tl} Z" fill="{c1_t_fill}" opacity="{c1_t_op}"/>
    <path d="M 224 {c1_bl} L 356 {c1_br} V 776 L 224 840 Z" fill="{c1_b_fill}" opacity="{c1_b_op}"/>
    <!-- Column 2 (Center, x=446..578) -->
    <path d="M 446 248 L 578 184 V 330 L 446 394 Z" fill="{c2_t_fill}" opacity="{c2_t_op}"/>
    <path d="M 446 458 L 578 394 V 776 L 446 840 Z" fill="{c2_b_fill}" opacity="{c2_b_op}"/>
    <!-- Column 3 (Right, x=668..800) -->
    <path d="M 668 248 L 800 184 V {c3_tr} L 668 {c3_tl} Z" fill="{c3_t_fill}" opacity="{c3_t_op}"/>
    <path d="M 668 {c3_bl} L 800 {c3_br} V 776 L 668 840 Z" fill="{c3_b_fill}" opacity="{c3_b_op}"/>
  </g>
</svg>'''


variants = [
    (
        "mix-01-left-green-swap",
        "Mix 01 / 左绿右蓝 · BG 01 左右对调版（严格按你要求·蒙古语左即东！）",
        "直接把 BG 01 左右两列完整对调：最左列放深绿 + 淡绿（在蒙古语里「左」本身就是 Зүүн 东！），中列与右列回归晴空蓝 + 淡蓝，干净利落。",
        ["#1C8834", "#9FD0AC", "#9CC8F5", "#2B88DF"],
        build_white_mix_svg(
            "m1",
            "url(#m1_dgreen)", "1",    "url(#m1_dgreen)", "0.34",
            "url(#m1_blue)",   "0.42", "url(#m1_blue)",   "1",
            "url(#m1_blue)",   "1",    "url(#m1_blue)",   "0.34",
            swap_lr=True,
        ),
    ),
    (
        "mix-02-diagonal-weave",
        "Mix 02 / 蓝绿交织 · Diagonal Cross-Weave（惊喜搭配 #1）",
        "三列全部蓝绿交错：左上深绿 + 左下淡蓝 → 中上淡绿 + 中下晴蓝 → 右上晴蓝 + 右下深绿，形成一条灵动的对角绿脉与蓝河交汇，辨识度瞬间起飞！",
        ["#1C8834", "#9FD0AC", "#2B88DF", "#9CC8F5"],
        build_white_mix_svg(
            "m2",
            "url(#m2_dgreen)", "1",    "url(#m2_blue)",   "0.34",
            "url(#m2_dgreen)", "0.38", "url(#m2_blue)",   "1",
            "url(#m2_blue)",   "1",    "url(#m2_dgreen)", "0.95",
            swap_lr=True,
        ),
    ),
    (
        "mix-03-left-to-right-fade",
        "Mix 03 / 绿入蓝天 · Left-to-Right Organic Blend（惊喜搭配 #2）",
        "左列深绿+淡绿 → 中列淡绿冠衔接晴蓝长柱 → 右列晴蓝+淡蓝，从左到右完成极其柔和自然的「草原绿 → 晴空蓝」视觉过渡。",
        ["#1C8834", "#9FD0AC", "#2B88DF", "#9CC8F5"],
        build_white_mix_svg(
            "m3",
            "url(#m3_dgreen)", "1",    "url(#m3_dgreen)", "0.34",
            "url(#m3_dgreen)", "0.40", "url(#m3_blue)",   "1",
            "url(#m3_blue)",   "1",    "url(#m3_blue)",   "0.34",
            swap_lr=True,
        ),
    ),
    (
        "mix-04-sky-above-steppe",
        "Mix 04 / 蓝天绿地 · Blue Sky Above, Green Steppe Below（惊喜搭配 #3·最有诗意！）",
        "把长生天（蓝在上）与绿草原（绿在下）藏进三竖柱：上层全走晴空蓝/淡蓝，下层全走深绿/淡绿——中列深绿自下而上挺立冲入蓝天，像极了一棵树！",
        ["#2B88DF", "#9CC8F5", "#1C8834", "#9FD0AC"],
        build_white_mix_svg(
            "m4",
            "url(#m4_blue)",   "1",    "url(#m4_dgreen)", "0.36",
            "url(#m4_blue)",   "0.42", "url(#m4_dgreen)", "1",
            "url(#m4_blue)",   "1",    "url(#m4_dgreen)", "0.92",
            swap_lr=False,
        ),
    ),
    (
        "mix-05-center-emerald",
        "Mix 05 / 蓝映中绿 · Twin Blue Flanks × Center Deep Green（惊喜搭配 #4·对称建筑感）",
        "左右两列统一用晴空蓝 + 淡蓝对称护翼，正中央立起一根「淡绿冠 + 深绿主干」的翡翠中轴，极度稳重、对称、像国际建筑事务所标志。",
        ["#2B88DF", "#9CC8F5", "#1C8834", "#9FD0AC"],
        build_white_mix_svg(
            "m5",
            "url(#m5_blue)",   "1",    "url(#m5_blue)",   "0.34",
            "url(#m5_dgreen)", "0.40", "url(#m5_dgreen)", "1",
            "url(#m5_blue)",   "1",    "url(#m5_blue)",   "0.34",
            swap_lr=False,
        ),
    ),
    (
        "mix-06-green-teal-blue",
        "Mix 06 / 三阶光谱 · Deep Green → Lake Teal → Sky Blue（惊喜搭配 #5·飞书级渐变）",
        "纯蓝绿光谱的自然桥接：左列深绿（#209040→#14802C）→ 中列过渡湖青蓝（#16928C→#0F7788，恰合你儿童站主色 #168fa3！）→ 右列晴空蓝，高级感炸裂！",
        ["#1C8834", "#12858A", "#2B88DF", "#9CC8F5"],
        build_white_mix_svg(
            "m6",
            "url(#m6_dgreen)", "1",    "url(#m6_dgreen)", "0.34",
            "url(#m6_teal)",   "0.42", "url(#m6_teal)",   "1",
            "url(#m6_blue)",   "1",    "url(#m6_blue)",   "0.34",
            swap_lr=True,
            extra_defs='''<linearGradient id="m6_teal" x1="446" y1="184" x2="578" y2="840" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#199B93"/>
      <stop offset="100%" stop-color="#0E768A"/>
    </linearGradient>''',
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
<title>zvvnmod — Neo-02 纯白底 · 左绿对调 + 蓝绿混搭惊喜专题</title>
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
      <h1>zvvnmod — 纯白底 · 左绿对调 &amp; 蓝绿混搭惊喜专题</h1>
      <p>全系列锁定纯白底 + 晴空蓝/淡蓝 + 参考图最深绿（#209040 → #14802C），探索 6 种不同节奏的蓝绿组合（均未覆盖旧图）</p>
    </div>
    <div class="meta">6 WHITE-CANVAS BLUE × GREEN MIXES · PURE SVG</div>
  </header>
  <main class="grid">
    {"".join(cards_html)}
  </main>
</body>
</html>'''

with open(os.path.join(OUT_DIR, "neo02-white-mix-showcase.html"), "w", encoding="utf-8") as f:
    f.write(html)

print("Generated 6 White-Canvas Blue × Green Mix SVGs in:", OUT_DIR)
