#!/usr/bin/env python3
"""
zvvnmod — 5 Bespoke Pure-SVG Brand Wordmark Concepts (V2 Master Refinement)
100% hand-crafted mathematical Bezier paths. Zero system fonts. Zero AI gradients.
"""

import math
import os

OUT_DIR = "/home/zorigt/em_workplace/zvvnmod-logo"
os.makedirs(OUT_DIR, exist_ok=True)


def fmt(v):
    return f"{v:.2f}".rstrip("0").rstrip(".")


def ellipse_path(cx, cy, rx, ry, ccw=False):
    k = 0.55228475
    if not ccw:
        return (
            f"M {fmt(cx)} {fmt(cy - ry)} "
            f"C {fmt(cx + rx*k)} {fmt(cy - ry)}, {fmt(cx + rx)} {fmt(cy - ry*k)}, {fmt(cx + rx)} {fmt(cy)} "
            f"C {fmt(cx + rx)} {fmt(cy + ry*k)}, {fmt(cx + rx*k)} {fmt(cy + ry)}, {fmt(cx)} {fmt(cy + ry)} "
            f"C {fmt(cx - rx*k)} {fmt(cy + ry)}, {fmt(cx - rx)} {fmt(cy + ry*k)}, {fmt(cx - rx)} {fmt(cy)} "
            f"C {fmt(cx - rx)} {fmt(cy - ry*k)}, {fmt(cx - rx*k)} {fmt(cy - ry)}, {fmt(cx)} {fmt(cy - ry)} Z"
        )
    else:
        return (
            f"M {fmt(cx)} {fmt(cy - ry)} "
            f"C {fmt(cx - rx*k)} {fmt(cy - ry)}, {fmt(cx - rx)} {fmt(cy - ry*k)}, {fmt(cx - rx)} {fmt(cy)} "
            f"C {fmt(cx - rx)} {fmt(cy + ry*k)}, {fmt(cx - rx*k)} {fmt(cy + ry)}, {fmt(cx)} {fmt(cy + ry)} "
            f"C {fmt(cx + rx*k)} {fmt(cy + ry)}, {fmt(cx + rx)} {fmt(cy + ry*k)}, {fmt(cx + rx)} {fmt(cy)} "
            f"C {fmt(cx + rx)} {fmt(cy - ry*k)}, {fmt(cx + rx*k)} {fmt(cy - ry)}, {fmt(cx)} {fmt(cy - ry)} Z"
        )


def rotated_ellipse_path(cx, cy, rx, ry, deg, ccw=False):
    k = 0.55228475
    ang = math.radians(deg)
    ca, sa = math.cos(ang), math.sin(ang)

    def rp(u, v):
        return (cx + u * ca - v * sa, cy + u * sa + v * ca)

    pT, pR, pB, pL = rp(0, -ry), rp(rx, 0), rp(0, ry), rp(-rx, 0)
    if not ccw:
        c1a, c1b = rp(rx*k, -ry), rp(rx, -ry*k)
        c2a, c2b = rp(rx, ry*k), rp(rx*k, ry)
        c3a, c3b = rp(-rx*k, ry), rp(-rx, ry*k)
        c4a, c4b = rp(-rx, -ry*k), rp(-rx*k, -ry)
        return (
            f"M {fmt(pT[0])} {fmt(pT[1])} "
            f"C {fmt(c1a[0])} {fmt(c1a[1])}, {fmt(c1b[0])} {fmt(c1b[1])}, {fmt(pR[0])} {fmt(pR[1])} "
            f"C {fmt(c2a[0])} {fmt(c2a[1])}, {fmt(c2b[0])} {fmt(c2b[1])}, {fmt(pB[0])} {fmt(pB[1])} "
            f"C {fmt(c3a[0])} {fmt(c3a[1])}, {fmt(c3b[0])} {fmt(c3b[1])}, {fmt(pL[0])} {fmt(pL[1])} "
            f"C {fmt(c4a[0])} {fmt(c4a[1])}, {fmt(c4b[0])} {fmt(c4b[1])}, {fmt(pT[0])} {fmt(pT[1])} Z"
        )
    else:
        c1a, c1b = rp(-rx*k, -ry), rp(-rx, -ry*k)
        c2a, c2b = rp(-rx, ry*k), rp(-rx*k, ry)
        c3a, c3b = rp(rx*k, ry), rp(rx, ry*k)
        c4a, c4b = rp(rx, -ry*k), rp(rx*k, -ry)
        return (
            f"M {fmt(pT[0])} {fmt(pT[1])} "
            f"C {fmt(c1a[0])} {fmt(c1a[1])}, {fmt(c1b[0])} {fmt(c1b[1])}, {fmt(pL[0])} {fmt(pL[1])} "
            f"C {fmt(c2a[0])} {fmt(c2a[1])}, {fmt(c2b[0])} {fmt(c2b[1])}, {fmt(pB[0])} {fmt(pB[1])} "
            f"C {fmt(c3a[0])} {fmt(c3a[1])}, {fmt(c3b[0])} {fmt(c3b[1])}, {fmt(pR[0])} {fmt(pR[1])} "
            f"C {fmt(c4a[0])} {fmt(c4a[1])}, {fmt(c4b[0])} {fmt(c4b[1])}, {fmt(pT[0])} {fmt(pT[1])} Z"
        )


def build_geo_n(nx, nw, S, H, top, base, ov, shear=0.0):
    """Sculpted geometric grotesque `n` with optional reed-pen top shear & subtle junction thinning."""
    y_ov = top - ov
    s_in_top = y_ov + H
    r_in = nx + nw - S
    cx_in = nx + S + (r_in - (nx + S)) * 0.52
    top_l = top + shear
    top_r = top - shear * 0.32
    return (
        f"M {fmt(nx)} {fmt(top_l)} "
        f"L {fmt(nx + S - 0.6)} {fmt(top_r)} "
        f"V {fmt(top + 10.5)} "
        f"C {fmt(nx + S + 3.0)} {fmt(y_ov + 2.6)}, {fmt(nx + S + 11.0)} {fmt(y_ov)}, {fmt(nx + S + 19.5)} {fmt(y_ov)} "
        f"C {fmt(nx + nw - 5.5)} {fmt(y_ov)}, {fmt(nx + nw)} {fmt(top + 8.5)}, {fmt(nx + nw)} {fmt(top + 23.0)} "
        f"V {fmt(base)} "
        f"H {fmt(r_in)} "
        f"V {fmt(top + 23.5)} "
        f"C {fmt(r_in)} {fmt(s_in_top + 4.0)}, {fmt(r_in - 4.0)} {fmt(s_in_top)}, {fmt(cx_in + 1.5)} {fmt(s_in_top)} "
        f"C {fmt(nx + S + 5.5)} {fmt(s_in_top)}, {fmt(nx + S)} {fmt(s_in_top + 5.5)}, {fmt(nx + S)} {fmt(top + 23.5)} "
        f"V {fmt(base)} "
        f"H {fmt(nx)} Z"
    )


def build_geo_m(mx, counter_w, S, H, top, base, ov, shear=0.0):
    """Sculpted geometric grotesque `m` returning (path, right_x)."""
    y_ov = top - ov
    m_in_top = y_ov + H
    S_mid = S * 0.96
    s1_l, s1_r = mx, mx + S
    s2_l, s2_r = s1_r + counter_w, s1_r + counter_w + S_mid
    s3_l, s3_r = s2_r + counter_w, s2_r + counter_w + S
    top_l = top + shear
    top_r = top - shear * 0.32

    path = (
        f"M {fmt(s1_l)} {fmt(top_l)} "
        f"L {fmt(s1_r - 0.6)} {fmt(top_r)} "
        f"V {fmt(top + 10.0)} "
        f"C {fmt(s1_r + 2.5)} {fmt(y_ov + 2.4)}, {fmt(s1_r + 8.5)} {fmt(y_ov)}, {fmt(s1_r + counter_w*0.66)} {fmt(y_ov)} "
        f"C {fmt(s2_r - 3.6)} {fmt(y_ov)}, {fmt(s2_r - 0.3)} {fmt(top + 4.5)}, {fmt(s2_r - 0.3)} {fmt(top + 11.2)} "
        f"C {fmt(s2_r + 2.5)} {fmt(y_ov + 2.4)}, {fmt(s2_r + 8.5)} {fmt(y_ov)}, {fmt(s2_r + counter_w*0.66)} {fmt(y_ov)} "
        f"C {fmt(s3_r - 5.0)} {fmt(y_ov)}, {fmt(s3_r)} {fmt(top + 8.5)}, {fmt(s3_r)} {fmt(top + 22.0)} "
        f"V {fmt(base)} "
        f"H {fmt(s3_l)} "
        f"V {fmt(top + 22.5)} "
        f"C {fmt(s3_l)} {fmt(m_in_top + 3.8)}, {fmt(s3_l - 3.2)} {fmt(m_in_top)}, {fmt((s2_r + s3_l)/2.0 + 0.8)} {fmt(m_in_top)} "
        f"C {fmt(s2_r + 4.2)} {fmt(m_in_top)}, {fmt(s2_r)} {fmt(m_in_top + 5.2)}, {fmt(s2_r)} {fmt(top + 22.5)} "
        f"V {fmt(base)} "
        f"H {fmt(s2_l)} "
        f"V {fmt(top + 22.5)} "
        f"C {fmt(s2_l)} {fmt(m_in_top + 3.8)}, {fmt(s2_l - 3.2)} {fmt(m_in_top)}, {fmt((s1_r + s2_l)/2.0 + 0.8)} {fmt(m_in_top)} "
        f"C {fmt(s1_r + 4.2)} {fmt(m_in_top)}, {fmt(s1_r)} {fmt(m_in_top + 5.2)}, {fmt(s1_r)} {fmt(top + 22.5)} "
        f"V {fmt(base)} "
        f"H {fmt(s1_l)} Z"
    )
    return path, s3_r


def build_geo_d(dx, dw, S, H, top, base, asc, ov, shear=0.0):
    """Sculpted geometric grotesque `d` returning (path, right_x)."""
    d_sr = dx + dw
    d_sl = d_sr - S
    ocy = (top + base) / 2.0
    ory = (base - top) / 2.0 + ov
    d_bcx = dx + (dw - S * 0.35) * 0.52
    d_iry = ory - H
    d_icx = dx + S + (d_sl - (dx + S)) * 0.52
    top_l = asc + shear
    top_r = asc

    outer = (
        f"M {fmt(d_sl)} {fmt(top_l)} "
        f"L {fmt(d_sr)} {fmt(top_r)} "
        f"V {fmt(base)} "
        f"H {fmt(d_sl + 0.5)} "
        f"V {fmt(base - 9.0)} "
        f"C {fmt(d_sl - 3.2)} {fmt(base + ov - 0.8)}, {fmt(d_bcx + 8.0)} {fmt(base + ov)}, {fmt(d_bcx - 1.0)} {fmt(base + ov)} "
        f"C {fmt(dx + 9.5)} {fmt(base + ov)}, {fmt(dx)} {fmt(ocy + 15.0)}, {fmt(dx)} {fmt(ocy)} "
        f"C {fmt(dx)} {fmt(ocy - 15.0)}, {fmt(dx + 9.5)} {fmt(top - ov)}, {fmt(d_bcx - 1.0)} {fmt(top - ov)} "
        f"C {fmt(d_bcx + 8.0)} {fmt(top - ov)}, {fmt(d_sl - 3.2)} {fmt(top - ov + 0.8)}, {fmt(d_sl)} {fmt(top + 9.0)} Z"
    )
    inner = (
        f"M {fmt(d_icx)} {fmt(ocy - d_iry)} "
        f"C {fmt(dx + S + 4.8)} {fmt(ocy - d_iry)}, {fmt(dx + S)} {fmt(ocy - 11.0)}, {fmt(dx + S)} {fmt(ocy)} "
        f"C {fmt(dx + S)} {fmt(ocy + 11.0)}, {fmt(dx + S + 4.8)} {fmt(ocy + d_iry)}, {fmt(d_icx)} {fmt(ocy + d_iry)} "
        f"C {fmt(d_sl - 3.6)} {fmt(ocy + d_iry)}, {fmt(d_sl)} {fmt(ocy + 11.0)}, {fmt(d_sl)} {fmt(ocy)} "
        f"C {fmt(d_sl)} {fmt(ocy - 11.0)}, {fmt(d_sl - 3.6)} {fmt(ocy - d_iry)}, {fmt(d_icx)} {fmt(ocy - d_iry)} Z"
    )
    return outer + " " + inner, d_sr


# =============================================================================
# CONCEPT 01: "翻页双峰 · Open Folio"
# Bold, ultra-confident geometric display wordmark (Stripe / Linear / Figma grade).
# ONE BRILLIANT IDEA:
#   The signature `vv` bigram (Mongolian long vowel üü) is sculpted into a
#   pair of architectural open book-pages / twin wings:
#   - Each `v` has a bold outer structural stroke paired with a razor-clean,
#     fanned inner page-edge separated by a subtle surgical diagonal slit near
#     the vertex (like folded paper catching light!) — leaving a crisp symmetrical
#     open-book silhouette right at the heart of `zvvnmod`, while staying 100%
#     unmistakably readable as `v` + `v` (NEVER `w`) at every size down to 14px!
# =============================================================================
def build_concept_1():
    top = 40.0
    base = 100.0
    xh = 60.0
    asc = 10.0
    S = 14.0     # bold confident display weight!
    H = 12.2     # optically compensated horizontal
    ov = 1.9

    paths = []
    accent_paths = []

    # --- z (bold, tight display z) ---
    zx, zw = 0.0, 48.0
    z_diag = 17.0
    paths.append(
        f"M {fmt(zx + 1)} {fmt(top)} H {fmt(zx + zw)} V {fmt(top + H * 0.90)} "
        f"L {fmt(zx + z_diag)} {fmt(base - H)} H {fmt(zx + zw)} V {fmt(base)} "
        f"H {fmt(zx)} V {fmt(base - H * 0.90)} "
        f"L {fmt(zx + zw - z_diag)} {fmt(top + H)} H {fmt(zx + 1)} Z"
    )

    # --- Sculpted Open-Folio `vv` (Left V + Right V as mirrored architectural book folds!) ---
    # Left V: strong outer-left spine falling steeply, right wing rising cleanly toward center with a crisp
    # diagonal ribbon slice (4.2px negative-space light gap separating left stroke from rising page wing!)
    # Wait: let's make BOTH `v`s carry the exact same architectural ribbon fold:
    # Left stroke = solid primary slant (`\`), Right stroke = clean rising diagonal (`/`) detached
    # at the bottom inner corner by a crisp 3.6px parallel slit (like an origami page / ribbon crease!).
    # Let's check legibility: a `v` whose right upstroke rises cleanly beside the left downstroke with
    # a 3.4px crisp razor slit looks ULTRA-MODERN, architectural, unmistakable as `v` + `v`, and zero AI cheese!
    def build_folio_v(vx, vw=47.0, mirror_accent=False):
        st_l = 14.2
        st_r = 12.4
        cx = vx + vw * 0.50
        # Left arm (thick `\`) goes from (vx, top) -> (cx + 1.8, base)
        # Wait: keep bottom flat and poised!
        # Left polygon: (vx, top) -> (vx + st_l, top) -> (cx + 4.8, base) -> (cx - 7.8, base)
        # Right rising wing: starts cleanly with a crisp 3.8px diagonal light gap off the right edge of left arm!
        # Right polygon: bottom tip at (cx + 7.2, base - 16.5) -> rises smoothly to (vx + vw - st_r, top) -> (vx + vw, top) -> (cx + 8.6, base - 2.0)?
        # Let's verify optically: if right wing starts near the bottom (y = base - 10) or goes all the way down
        # parallel to the left arm's inner slope, it reads INSTANTLY as a sharp geometric `v` with a signature diagonal crease!
        # Let's compute exact parallel slit!
        # Left arm outer-right line: from (vx + st_l, top) to (cx + 3.2, base)
        # Slit width = 3.8px perpendicular -> ~4.2px horizontal shift!
        # Wait: let's keep the two strokes meeting cleanly at the bottom apex OR slit cleanly on the right arm:
        # Actually, test slit on the RIGHT arm (the rising stroke!):
        # Left arm: solid `\` from top-left to bottom apex `(cx - 6.2, base)` .. `(cx + 5.8, base)` (12px flat base)
        # Right arm: rises cleanly from a crisp diagonal cut just above the right edge of the left arm!
        p_left = (
            f"M {fmt(vx)} {fmt(top)} "
            f"H {fmt(vx + st_l)} "
            f"L {fmt(cx + 5.2)} {fmt(base)} "
            f"H {fmt(cx - 6.8)} Z"
        )
        # Compute right arm rising cleanly from the slit parallel to left arm's right edge:
        # Left arm right edge: P1=(vx + st_l, top), P2=(cx + 5.2, base). Slope dx/dy = (cx + 5.2 - vx - st_l) / 60
        # At y = base - 26 (mid-lower), x_edge = vx + st_l + (dx/dy)*(60 - 26)
        # Let right arm inner-left edge go from (vx + vw - st_r, top) down-left to intersect (x_edge + gap)
        # Better: right arm is a pure clean parallelogram/trapezoid rising from the slit!
        # Let gap = 4.0px horizontally from left-arm's right edge.
        dx_l = (cx + 5.2) - (vx + st_l)
        def x_left_edge(y):
            return (vx + st_l) + dx_l * ((y - top) / xh)

        # Right arm outer-right line goes from (vx + vw, top) down-left to (cx + 6.2, base)
        # Right arm inner-left line goes from (vx + vw - st_r, top) down-left parallel to outer-right
        # Intersect both with line parallel to left-arm right-edge shifted right by `gap = 4.4`:
        gap = 4.4
        def line_intersect(a1, a2, b1, b2):
            x1,y1=a1; x2,y2=a2; x3,y3=b1; x4,y4=b2
            den = (x1-x2)*(y3-y4)-(y1-y2)*(x3-x4)
            t = ((x1-x3)*(y3-y4)-(y1-y3)*(x3-x4))/den
            return (x1+t*(x2-x1), y1+t*(y2-y1))

        slit_a = (vx + st_l + gap, top)
        slit_b = (cx + 5.2 + gap, base)

        r_out_a = (vx + vw, top)
        r_out_b = (cx + 6.4, base)
        r_in_a = (vx + vw - st_r, top)
        r_in_b = (cx + 6.4 - st_r, base)

        q_out = line_intersect(r_out_a, r_out_b, slit_a, slit_b)
        q_in = line_intersect(r_in_a, r_in_b, slit_a, slit_b)

        p_right = (
            f"M {fmt(r_in_a[0])} {fmt(r_in_a[1])} "
            f"H {fmt(r_out_a[0])} "
            f"L {fmt(q_out[0])} {fmt(q_out[1])} "
            f"L {fmt(q_in[0])} {fmt(q_in[1])} Z"
        )
        return p_left, p_right

    v1x = 53.5
    vw = 48.0
    v1_l, v1_r = build_folio_v(v1x, vw)
    paths.append(v1_l)
    accent_paths.append(v1_r)  # subtle folio wing can take accent or monochrome!

    v2x = v1x + vw + 5.5  # 107.0 — crisp airy gap so `vv` NEVER merges into `w`!
    v2_l, v2_r = build_folio_v(v2x, vw)
    paths.append(v2_l)
    accent_paths.append(v2_r)

    # --- n ---
    nx = v2x + vw + 12.5  # 167.5
    nw = 53.0
    paths.append(build_geo_n(nx, nw, S, H, top, base, ov))

    # --- m ---
    mx = nx + nw + 13.0  # 233.5
    m_path, m_end = build_geo_m(mx, 23.0, S, H, top, base, ov)
    paths.append(m_path)

    # --- o ---
    ox = m_end + 11.5
    ow = 62.0
    ocx, ocy = ox + ow / 2.0, 70.0
    orx, ory = ow / 2.0, xh / 2.0 + ov
    paths.append(ellipse_path(ocx, ocy, orx, ory, False) + " " + ellipse_path(ocx, ocy, orx - S, ory - H, True))

    # --- d ---
    dx = ox + ow + 10.0
    dw = 60.0
    d_path, d_end = build_geo_d(dx, dw, S, H, top, base, asc, ov)
    paths.append(d_path)

    total_w = d_end + 2.0
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="-4 0 {fmt(total_w + 8)} 114" fill="none">
  <g fill="currentColor" fill-rule="evenodd">
    {"".join(f'<path d="{p}"/>' for p in paths)}
    {"".join(f'<path d="{p}" class="brand-accent"/>' for p in accent_paths)}
  </g>
</svg>'''

    # Matching 1:1 Favicon: Sculpted Twin Open-Folio `vv` emblem!
    # Re-scale v1 + v2 into 64x64 cleanly
    # v1x=52..100, v2x=107.5..155.5 -> span 103.5 wide, 60 tall (y=40..100)
    # Transform: scale = 0.52, tx = 32 - 103.75*0.52 = -21.95, ty = 32 - 70*0.52 = -4.4
    icon = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" fill="none">
  <g transform="translate(-22.2, -4.4) scale(0.52)" fill="currentColor" fill-rule="evenodd">
    <path d="{v1_l}"/>
    <path d="{v1_r}" class="brand-accent"/>
    <path d="{v2_l}"/>
    <path d="{v2_r}" class="brand-accent"/>
  </g>
</svg>'''

    return svg, icon


# =============================================================================
# CONCEPT 02: "芦苇切 · Calamus Reed-Pen" (V2 Sculpted Bold Refinement)
# Pure zero-ornament type-foundry mastery.
# Authentic 30° Mongolian reed-pen (`хулсан үзэг`) diagonal bevels on EVERY stem
# terminal, strong calligraphic thick-down / crisp-up `vv` with flat optical base,
# sharp architectural ink-traps on `n`/`m`/`d`, and subtle calligraphic tilted eye in `o`.
# =============================================================================
def build_concept_2():
    top = 40.0
    base = 100.0
    xh = 60.0
    asc = 10.0
    S = 13.4
    H = 11.2
    ov = 1.9
    sh = 5.4  # crisp, unmistakable 24°–26° reed-pen terminal shear!

    paths = []

    # --- z: bold taut calligraphic z with crisp reed-pen sheared terminals ---
    zx, zw = 0.0, 48.0
    paths.append(
        f"M {fmt(zx + 4.8)} {fmt(top)} "
        f"H {fmt(zx + zw)} "
        f"L {fmt(zx + zw - 2.4)} {fmt(top + H)} "
        f"L {fmt(zx + 18.2)} {fmt(base - H)} "
        f"H {fmt(zx + zw)} "
        f"L {fmt(zx + zw - 4.8)} {fmt(base)} "
        f"H {fmt(zx)} "
        f"L {fmt(zx + 2.4)} {fmt(base - H)} "
        f"L {fmt(zx + zw - 18.2)} {fmt(top + H)} "
        f"H {fmt(zx)} Z"
    )

    # --- Calligraphic v (thick down 14.2, crisp up 9.4, reed-cut tops, clean horizontal baseline!) ---
    def make_calamus_v(vx, vw=48.0):
        st_l = 14.2
        st_r = 9.4
        tip_l = 6.2
        tip_r = 5.2
        cx = vx + vw * 0.515
        slope_l = xh / ((cx - tip_l) - vx)
        slope_r = xh / ((vx + vw) - (cx + tip_r))
        x1 = vx + st_l
        x2 = vx + vw - st_r
        xi = (slope_l * x1 + slope_r * x2) / (slope_l + slope_r)
        yi = top + slope_l * (xi - x1)
        return (
            f"M {fmt(vx)} {fmt(top + 3.6)} "
            f"L {fmt(vx + st_l)} {fmt(top - 1.4)} "
            f"L {fmt(xi)} {fmt(yi)} "
            f"L {fmt(vx + vw - st_r)} {fmt(top + 2.2)} "
            f"L {fmt(vx + vw)} {fmt(top - 1.4)} "
            f"L {fmt(cx + tip_r)} {fmt(base)} "
            f"H {fmt(cx - tip_l)} Z"
        )

    v1x = 53.0
    vw = 48.0
    paths.append(make_calamus_v(v1x, vw))

    v2x = v1x + vw + 5.5  # 106.5
    paths.append(make_calamus_v(v2x, vw))

    # --- n (with crisp reed-pen top bevel & clean architectural ink-trap) ---
    nx = v2x + vw + 12.0  # 166.5
    nw = 53.0
    paths.append(build_geo_n(nx, nw, S, H, top, base, ov, shear=sh))

    # --- m ---
    mx = nx + nw + 13.0
    m_path, m_end = build_geo_m(mx, 23.0, S, H, top, base, ov, shear=sh)
    paths.append(m_path)

    # --- o (bold circle + rotated calligraphic inner counter -18°) ---
    ox = m_end + 11.5
    ow = 61.0
    ocx, ocy = ox + ow / 2.0, 70.0
    orx, ory = ow / 2.0, xh / 2.0 + ov
    o_outer = ellipse_path(ocx, ocy, orx, ory, False)
    o_inner = rotated_ellipse_path(ocx, ocy, orx - 14.2, ory - 10.6, -18.0, True)
    paths.append(o_outer + " " + o_inner)

    # --- d (tall reed-pen crown cut matching n & m exact bevel!) ---
    dx = ox + ow + 10.5
    dw = 59.5
    d_path, d_end = build_geo_d(dx, dw, S, H, top, base, asc, ov, shear=sh + 1.4)
    paths.append(d_path)

    total_w = d_end + 2.0
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="-4 0 {fmt(total_w + 8)} 114" fill="none">
  <g fill="currentColor" fill-rule="evenodd">
    {"".join(f'<path d="{p}"/>' for p in paths)}
  </g>
</svg>'''

    # Icon: Twin calligraphic reed-pen `vv` scaled cleanly
    v1_ic = make_calamus_v(53.0, 48.0)
    v2_ic = make_calamus_v(106.5, 48.0)
    # Span: 53..154.5 (width 101.5, center 103.75), y: 40..100 (center 70)
    icon = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" fill="none">
  <g transform="translate(-21.95, -4.4) scale(0.52)" fill="currentColor">
    <path d="{v1_ic}"/>
    <path d="{v2_ic}"/>
  </g>
</svg>'''

    return svg, icon


# =============================================================================
# CONCEPT 03: "竖脊柱 · Vertical Scroll Condensed"
# Tall, stately architectural condensed grotesque translating the VERTICAL COLUMN
# cadence of traditional Mongolian script into horizontal Latin lettering!
# - Tall x-height (y = 26..102 -> 76px tall!), compact widths (~38–42px)
# - Pure stadium vertical walls on `n`, `m`, `o`, `d` (straight vertical spines!)
# - Steep, taut vertical-leaning `z`, `v`, `v` echoing vertical brush strokes
# - Unmistakable gallery / Scandinavian / architectural editorial presence
# =============================================================================
def build_concept_3():
    top = 28.0
    base = 102.0
    xh = base - top  # 74.0 — tall vertical scroll proportions!
    asc = 6.0
    S = 11.4
    H = 10.0
    ov = 1.6

    paths = []

    # --- z (tall, taut condensed z) ---
    zx, zw = 0.0, 38.0
    z_diag = 14.2
    paths.append(
        f"M {fmt(zx)} {fmt(top)} H {fmt(zx + zw)} V {fmt(top + H * 0.88)} "
        f"L {fmt(zx + z_diag)} {fmt(base - H)} H {fmt(zx + zw)} V {fmt(base)} "
        f"H {fmt(zx)} V {fmt(base - H * 0.88)} "
        f"L {fmt(zx + zw - z_diag)} {fmt(top + H)} H {fmt(zx)} Z"
    )

    # --- steep condensed v helper (razor-clean vertical cadence, never `w`!) ---
    def make_tall_v(vx, vw=39.0):
        st = 11.4
        tip = 10.0
        cx = vx + vw / 2.0
        dx = (cx - tip / 2.0) - vx
        slope = xh / dx
        yi = top + slope * (cx - (vx + st))
        return (
            f"M {fmt(vx)} {fmt(top)} H {fmt(vx + st)} "
            f"L {fmt(cx)} {fmt(yi)} "
            f"L {fmt(vx + vw - st)} {fmt(top)} H {fmt(vx + vw)} "
            f"L {fmt(cx + tip / 2.0)} {fmt(base)} H {fmt(cx - tip / 2.0)} Z"
        )

    v1x = 43.0
    vw = 39.0
    paths.append(make_tall_v(v1x, vw))

    v2x = v1x + vw + 5.5  # 87.5 — crisp vertical column gap!
    paths.append(make_tall_v(v2x, vw))

    # --- n (tall stadium-arch vertical column!) ---
    nx = v2x + vw + 11.0  # 137.5
    nR = 20.5  # total width = 41.0
    n_ir = nR - S  # 9.1
    n_cy = top - ov + nR
    dy_n = math.sqrt(nR * nR - n_ir * n_ir)
    y_mn = n_cy - dy_n
    paths.append(
        f"M {fmt(nx)} {fmt(top)} H {fmt(nx + S)} V {fmt(y_mn)} "
        f"A {fmt(nR)} {fmt(nR)} 0 0 1 {fmt(nx + 2*nR)} {fmt(n_cy)} "
        f"V {fmt(base)} H {fmt(nx + 2*nR - S)} V {fmt(n_cy)} "
        f"A {fmt(n_ir)} {fmt(n_ir)} 0 0 0 {fmt(nx + S)} {fmt(n_cy)} "
        f"V {fmt(base)} H {fmt(nx)} Z"
    )

    # --- m (twin tall stadium vertical columns!) ---
    mx = nx + 2 * nR + 11.5  # 190.0
    mR = 19.2
    m_ir = mR - S  # 7.8
    m_cy = top - ov + mR
    m_c1x = mx + mR
    m_c2x = mx + 3 * mR - S
    m_s1_r = mx + S
    m_s2_l = m_c1x + m_ir
    m_s2_r = m_s2_l + S
    m_s3_l = m_c2x + m_ir
    m_s3_r = m_s3_l + S
    dy_m = math.sqrt(mR * mR - m_ir * m_ir)
    y_mm = m_cy - dy_m
    half_d = mR - S / 2.0
    dy_mid = math.sqrt(mR * mR - half_d * half_d)
    x_mid = (m_c1x + m_c2x) / 2.0
    y_mid = m_cy - dy_mid
    paths.append(
        f"M {fmt(mx)} {fmt(top)} H {fmt(m_s1_r)} V {fmt(y_mm)} "
        f"A {fmt(mR)} {fmt(mR)} 0 0 1 {fmt(x_mid)} {fmt(y_mid)} "
        f"A {fmt(mR)} {fmt(mR)} 0 0 1 {fmt(m_s3_r)} {fmt(m_cy)} "
        f"V {fmt(base)} H {fmt(m_s3_l)} V {fmt(m_cy)} "
        f"A {fmt(m_ir)} {fmt(m_ir)} 0 0 0 {fmt(m_s2_r)} {fmt(m_cy)} "
        f"V {fmt(base)} H {fmt(m_s2_l)} V {fmt(m_cy)} "
        f"A {fmt(m_ir)} {fmt(m_ir)} 0 0 0 {fmt(m_s1_r)} {fmt(m_cy)} "
        f"V {fmt(base)} H {fmt(mx)} Z"
    )

    # --- o (tall architectural stadium/pill — pure vertical walls + semicircular caps!) ---
    ox = m_s3_r + 11.5
    oR = 22.0  # width = 44.0, height = 77.2 -> stately tall stadium!
    o_ir = oR - S  # 10.6
    ocx = ox + oR
    o_top_cy = top - ov + oR
    o_bot_cy = base + ov - oR
    o_outer = (
        f"M {fmt(ox)} {fmt(o_top_cy)} "
        f"A {fmt(oR)} {fmt(oR)} 0 0 1 {fmt(ox + 2*oR)} {fmt(o_top_cy)} "
        f"V {fmt(o_bot_cy)} "
        f"A {fmt(oR)} {fmt(oR)} 0 0 1 {fmt(ox)} {fmt(o_bot_cy)} Z"
    )
    o_inner = (
        f"M {fmt(ox + S)} {fmt(o_top_cy)} "
        f"V {fmt(o_bot_cy)} "
        f"A {fmt(o_ir)} {fmt(o_ir)} 0 0 0 {fmt(ox + 2*oR - S)} {fmt(o_bot_cy)} "
        f"V {fmt(o_top_cy)} "
        f"A {fmt(o_ir)} {fmt(o_ir)} 0 0 0 {fmt(ox + S)} {fmt(o_top_cy)} Z"
    )
    paths.append(o_outer + " " + o_inner)

    # --- d (matching tall stadium bowl + soaring vertical spine with crisp 30° reed-cut top!) ---
    dx = ox + 2 * oR + 11.0
    dR = oR
    d_ir = o_ir
    d_sr = dx + 2 * dR
    d_sl = d_sr - S
    d_top_cy = o_top_cy
    d_bot_cy = o_bot_cy
    dy_d = math.sqrt(dR * dR - d_ir * d_ir)
    y_dt = d_top_cy - dy_d
    y_db = d_bot_cy + dy_d

    d_outer = (
        f"M {fmt(d_sl)} {fmt(asc + 5.0)} "
        f"L {fmt(d_sr)} {fmt(asc)} "
        f"V {fmt(base)} H {fmt(d_sl)} V {fmt(y_db)} "
        f"A {fmt(dR)} {fmt(dR)} 0 0 1 {fmt(dx)} {fmt(d_bot_cy)} "
        f"V {fmt(d_top_cy)} "
        f"A {fmt(dR)} {fmt(dR)} 0 0 1 {fmt(d_sl)} {fmt(y_dt)} Z"
    )
    d_inner = (
        f"M {fmt(dx + S)} {fmt(d_top_cy)} "
        f"V {fmt(d_bot_cy)} "
        f"A {fmt(d_ir)} {fmt(d_ir)} 0 0 0 {fmt(d_sl)} {fmt(d_bot_cy)} "
        f"V {fmt(d_top_cy)} "
        f"A {fmt(d_ir)} {fmt(d_ir)} 0 0 0 {fmt(dx + S)} {fmt(d_top_cy)} Z"
    )
    paths.append(d_outer + " " + d_inner)

    total_w = d_sr + 2.0
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="-4 0 {fmt(total_w + 8)} 112" fill="none">
  <g fill="currentColor" fill-rule="evenodd">
    {"".join(f'<path d="{p}"/>' for p in paths)}
  </g>
</svg>'''

    # Icon: Tall architectural `zm` / `zv` vertical-scroll seal! Actually `z` + vertical spine or stadium `d`!
    # Let's lift the soaring stadium `d` column — looks like a minimal Swiss architecture / museum monogram!
    icon = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" fill="none">
  <g transform="translate({fmt(32 - (dx + dR)*0.52)}, 3.5) scale(0.52)" fill="currentColor" fill-rule="evenodd">
    <path d="{d_outer} {d_inner}"/>
  </g>
</svg>'''

    return svg, icon


# =============================================================================
# CONCEPT 04: "竖墨典 · Literary Publishing Serif" (V2 Polished)
# High-contrast modern literary serif (Monocle / Kinfolk / New Yorker stature)
# with subtle Mongolian brush-crown (`titem`) wedge terminals & vertical-eye `o`.
# Improved V2: stronger hairlines (5.6px) for 16px crispness, tighter kerning,
# cleaner `v` bottom poise!
# =============================================================================
def build_concept_4():
    top = 40.0
    base = 100.0
    xh = 60.0
    asc = 10.0
    S = 12.2
    T = 5.6      # crisp durable editorial hairline (stays bright at 16px!)
    ov = 2.0

    paths = []

    # --- z ---
    zx, zw = 0.0, 44.5
    paths.append(
        f"M {fmt(zx + 2.2)} {fmt(top)} H {fmt(zx + zw)} V {fmt(top + 3.4)} "
        f"L {fmt(zx + 16.8)} {fmt(base - T)} H {fmt(zx + zw - 5.8)} "
        f"C {fmt(zx + zw - 2.2)} {fmt(base - T)}, {fmt(zx + zw - 0.6)} {fmt(base - 8.5)}, {fmt(zx + zw)} {fmt(base - 13.0)} "
        f"H {fmt(zx + zw + 2.2)} L {fmt(zx + zw + 0.6)} {fmt(base)} H {fmt(zx)} V {fmt(base - 3.4)} "
        f"L {fmt(zx + zw - 16.8)} {fmt(top + T)} H {fmt(zx + 6.4)} "
        f"C {fmt(zx + 3.4)} {fmt(top + T)}, {fmt(zx + 2.0)} {fmt(top + 8.0)}, {fmt(zx + 1.6)} {fmt(top + 12.2)} "
        f"H {fmt(zx - 0.6)} Z"
    )

    # --- High-contrast editorial v ---
    def make_serif_v(vx, vw=46.0):
        sL = 12.4
        sR = 5.8
        cx = vx + vw * 0.505
        lx_o = vx + 3.8
        lx_i = lx_o + sL
        rx_o = vx + vw - 3.8
        rx_i = rx_o - sR
        y_sh = top + 3.8
        xi = cx + 2.2
        yi = base - 15.8
        return (
            f"M {fmt(vx)} {fmt(top)} H {fmt(lx_i + 3.8)} V {fmt(y_sh)} "
            f"C {fmt(lx_i + 0.8)} {fmt(y_sh)}, {fmt(lx_i)} {fmt(y_sh + 1.2)}, {fmt(lx_i + 0.6)} {fmt(y_sh + 3.0)} "
            f"L {fmt(xi)} {fmt(yi)} "
            f"L {fmt(rx_i - 0.5)} {fmt(y_sh + 3.0)} "
            f"C {fmt(rx_i)} {fmt(y_sh + 1.0)}, {fmt(rx_i - 1.5)} {fmt(y_sh)}, {fmt(rx_i - 4.2)} {fmt(y_sh)} "
            f"V {fmt(top)} H {fmt(vx + vw)} V {fmt(y_sh)} "
            f"C {fmt(rx_o + 0.4)} {fmt(y_sh)}, {fmt(rx_o - 0.6)} {fmt(y_sh + 1.5)}, {fmt(rx_o - 1.2)} {fmt(y_sh + 3.4)} "
            f"L {fmt(cx + 1.8)} {fmt(base + 0.8)} H {fmt(cx - 2.6)} "
            f"L {fmt(lx_o + 0.6)} {fmt(y_sh + 3.4)} "
            f"C {fmt(lx_o)} {fmt(y_sh + 1.2)}, {fmt(lx_o - 1.0)} {fmt(y_sh)}, {fmt(vx)} {fmt(y_sh)} Z"
        )

    v1x = 45.5
    vw = 46.0
    paths.append(make_serif_v(v1x, vw))

    v2x = v1x + vw + 1.5  # 93.0
    paths.append(make_serif_v(v2x, vw))

    # --- n ---
    nx = v2x + vw + 7.5  # 146.5
    nw = 53.0
    s1_l = nx + 4.4
    s1_r = s1_l + S
    s2_r = nx + nw - 4.4
    s2_l = s2_r - S
    y_ov = top - ov

    paths.append(
        f"M {fmt(nx)} {fmt(top + 5.6)} L {fmt(s1_r - 1.2)} {fmt(y_ov)} H {fmt(s1_r)} V {fmt(top + 11.2)} "
        f"C {fmt(s1_r + 4.5)} {fmt(y_ov + 2.5)}, {fmt(s1_r + 12.0)} {fmt(y_ov)}, {fmt(s1_r + 19.5)} {fmt(y_ov)} "
        f"C {fmt(s2_r - 4.0)} {fmt(y_ov)}, {fmt(s2_r)} {fmt(top + 7.0)}, {fmt(s2_r)} {fmt(top + 20.5)} "
        f"V {fmt(base - 3.8)} H {fmt(nx + nw)} V {fmt(base)} H {fmt(s2_l - 4.0)} V {fmt(base - 3.8)} H {fmt(s2_l)} "
        f"V {fmt(top + 20.0)} "
        f"C {fmt(s2_l)} {fmt(y_ov + 10.0)}, {fmt(s2_l - 3.5)} {fmt(y_ov + T + 1.0)}, {fmt((s1_r + s2_l)/2.0 + 1.5)} {fmt(y_ov + T + 1.0)} "
        f"C {fmt(s1_r + 5.5)} {fmt(y_ov + T + 1.0)}, {fmt(s1_r)} {fmt(top + 12.8)}, {fmt(s1_r)} {fmt(top + 21.0)} "
        f"V {fmt(base - 3.8)} H {fmt(s1_r + 4.0)} V {fmt(base)} H {fmt(nx)} V {fmt(base - 3.8)} H {fmt(s1_l)} "
        f"V {fmt(top + 8.8)} C {fmt(s1_l)} {fmt(top + 6.5)}, {fmt(s1_l - 1.2)} {fmt(top + 6.0)}, {fmt(nx)} {fmt(top + 5.6)} Z"
    )

    # --- m ---
    mx = nx + nw + 7.5
    m1_l = mx + 4.4
    m1_r = m1_l + S
    m2_l = m1_r + 21.5
    m2_r = m2_l + S - 0.4
    m3_l = m2_r + 21.5
    m3_r = m3_l + S
    m_end = m3_r + 4.4

    paths.append(
        f"M {fmt(mx)} {fmt(top + 5.6)} L {fmt(m1_r - 1.2)} {fmt(y_ov)} H {fmt(m1_r)} V {fmt(top + 11.2)} "
        f"C {fmt(m1_r + 3.5)} {fmt(y_ov + 2.0)}, {fmt(m1_r + 9.2)} {fmt(y_ov)}, {fmt(m1_r + 16.0)} {fmt(y_ov)} "
        f"C {fmt(m2_r - 2.5)} {fmt(y_ov)}, {fmt(m2_r)} {fmt(top + 4.5)}, {fmt(m2_r)} {fmt(top + 11.2)} "
        f"C {fmt(m2_r + 3.5)} {fmt(y_ov + 2.0)}, {fmt(m2_r + 9.2)} {fmt(y_ov)}, {fmt(m2_r + 16.0)} {fmt(y_ov)} "
        f"C {fmt(m3_r - 3.8)} {fmt(y_ov)}, {fmt(m3_r)} {fmt(top + 7.0)}, {fmt(m3_r)} {fmt(top + 20.5)} "
        f"V {fmt(base - 3.8)} H {fmt(m_end)} V {fmt(base)} H {fmt(m3_l - 3.6)} V {fmt(base - 3.8)} H {fmt(m3_l)} "
        f"V {fmt(top + 20.0)} "
        f"C {fmt(m3_l)} {fmt(y_ov + 9.5)}, {fmt(m3_l - 3.0)} {fmt(y_ov + T + 1.0)}, {fmt((m2_r + m3_l)/2.0 + 1.0)} {fmt(y_ov + T + 1.0)} "
        f"C {fmt(m2_r + 4.2)} {fmt(y_ov + T + 1.0)}, {fmt(m2_r)} {fmt(top + 12.2)}, {fmt(m2_r)} {fmt(top + 20.5)} "
        f"V {fmt(base - 3.8)} H {fmt(m2_r + 3.4)} V {fmt(base)} H {fmt(m2_l - 3.4)} V {fmt(base - 3.8)} H {fmt(m2_l)} "
        f"V {fmt(top + 20.0)} "
        f"C {fmt(m2_l)} {fmt(y_ov + 9.5)}, {fmt(m2_l - 3.0)} {fmt(y_ov + T + 1.0)}, {fmt((m1_r + m2_l)/2.0 + 1.0)} {fmt(y_ov + T + 1.0)} "
        f"C {fmt(m1_r + 4.2)} {fmt(y_ov + T + 1.0)}, {fmt(m1_r)} {fmt(top + 12.2)}, {fmt(m1_r)} {fmt(top + 20.5)} "
        f"V {fmt(base - 3.8)} H {fmt(m1_r + 3.6)} V {fmt(base)} H {fmt(mx)} V {fmt(base - 3.8)} H {fmt(m1_l)} "
        f"V {fmt(top + 8.8)} C {fmt(m1_l)} {fmt(top + 6.5)}, {fmt(m1_l - 1.2)} {fmt(top + 6.0)}, {fmt(mx)} {fmt(top + 5.6)} Z"
    )

    # --- o (vertical-eye literary o) ---
    ox = m_end + 7.5
    ow = 57.5
    ocx, ocy = ox + ow / 2.0, 70.0
    orx, ory = ow / 2.0, xh / 2.0 + ov
    paths.append(ellipse_path(ocx, ocy, orx, ory, False) + " " + ellipse_path(ocx, ocy, orx - 13.0, ory - T, True))

    # --- d ---
    dx = ox + ow + 7.5
    dw = 60.0
    d_sr = dx + dw - 4.4
    d_sl = d_sr - S
    d_bcx = dx + 26.5
    d_iry = ory - T
    d_outer = (
        f"M {fmt(d_sl - 5.4)} {fmt(asc + 6.2)} L {fmt(d_sr - 1.2)} {fmt(asc)} H {fmt(d_sr)} "
        f"V {fmt(base - 3.8)} C {fmt(d_sr)} {fmt(base - 1.8)}, {fmt(d_sr + 1.2)} {fmt(base - 1.2)}, {fmt(d_sr + 4.8)} {fmt(base - 1.2)} "
        f"V {fmt(base + 0.2)} L {fmt(d_sl)} {fmt(base + 1.8)} V {fmt(base - 8.2)} "
        f"C {fmt(d_sl - 4.0)} {fmt(base + ov - 0.5)}, {fmt(d_bcx + 7.5)} {fmt(base + ov)}, {fmt(d_bcx - 2.0)} {fmt(base + ov)} "
        f"C {fmt(dx + 9.0)} {fmt(base + ov)}, {fmt(dx)} {fmt(ocy + 15.5)}, {fmt(dx)} {fmt(ocy)} "
        f"C {fmt(dx)} {fmt(ocy - 15.5)}, {fmt(dx + 9.0)} {fmt(top - ov)}, {fmt(d_bcx - 2.0)} {fmt(top - ov)} "
        f"C {fmt(d_bcx + 7.5)} {fmt(top - ov)}, {fmt(d_sl - 4.0)} {fmt(top - ov + 0.5)}, {fmt(d_sl)} {fmt(top + 8.5)} "
        f"V {fmt(asc + 9.2)} C {fmt(d_sl)} {fmt(asc + 7.0)}, {fmt(d_sl - 1.4)} {fmt(asc + 6.5)}, {fmt(d_sl - 5.4)} {fmt(asc + 6.2)} Z"
    )
    d_icx = dx + 13.0 + 14.0
    d_inner = (
        f"M {fmt(d_icx)} {fmt(ocy - d_iry)} "
        f"C {fmt(dx + 13.0 + 4.5)} {fmt(ocy - d_iry)}, {fmt(dx + 13.0)} {fmt(ocy - 13.5)}, {fmt(dx + 13.0)} {fmt(ocy)} "
        f"C {fmt(dx + 13.0)} {fmt(ocy + 13.5)}, {fmt(dx + 13.0 + 4.5)} {fmt(ocy + d_iry)}, {fmt(d_icx)} {fmt(ocy + d_iry)} "
        f"C {fmt(d_sl - 3.5)} {fmt(ocy + d_iry)}, {fmt(d_sl)} {fmt(ocy + 13.0)}, {fmt(d_sl)} {fmt(ocy)} "
        f"C {fmt(d_sl)} {fmt(ocy - 13.0)}, {fmt(d_sl - 3.5)} {fmt(ocy - d_iry)}, {fmt(d_icx)} {fmt(ocy - d_iry)} Z"
    )
    paths.append(d_outer + " " + d_inner)

    total_w = d_sr + 6.0
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="-4 0 {fmt(total_w + 8)} 114" fill="none">
  <g fill="currentColor" fill-rule="evenodd">
    {"".join(f'<path d="{p}"/>' for p in paths)}
  </g>
</svg>'''

    icon = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" fill="none">
  <g fill="currentColor">
    <path d="M 13.5 13.0 H 50.5 V 16.0 L 26.5 46.8 H 45.2 C 48.2 46.8 49.5 43.0 49.8 39.0 H 51.8 L 50.4 51.0 H 12.2 V 48.0 L 36.2 17.2 H 18.4 C 15.5 17.2 14.4 20.6 14.0 24.0 H 12.0 Z"/>
  </g>
</svg>'''

    return svg, icon


# =============================================================================
# CONCEPT 05: "东木断 · Dual-Weight Swiss (zvvn + mod)"
# Pure Swiss typographic intelligence — ZERO icons, ZERO gimmicks.
# Solves the #1 phonetic readability challenge of `zvvnmod` in 0.1 seconds:
#   `zvvn` (Refined Architectural Light-Regular, S = 7.4 — airy Eastern light)
#   `mod`  (Grounded Monumental Bold, S = 14.8 — rooted Tree trunk!)
# Both halves share the EXACT same x-height, optical baseline, and circular DNA,
# creating an unmistakable museum-grade rhythm that works in pure monochrome!
# =============================================================================
def build_concept_5():
    top = 40.0
    base = 100.0
    xh = 60.0
    asc = 10.0
    ov = 1.8

    # Light-Regular half (`zvvn`): S = 8.2, H = 7.3 (durable at 14px!)
    SL = 8.2
    HL = 7.3
    # Bold half (`mod`): S = 14.8, H = 12.8
    SB = 14.8
    HB = 12.8

    light_paths = []
    bold_paths = []

    # --- z (light geometric) ---
    zx, zw = 0.0, 42.5
    zd = 10.2
    light_paths.append(
        f"M {fmt(zx + 0.5)} {fmt(top)} H {fmt(zx + zw)} V {fmt(top + HL * 0.90)} "
        f"L {fmt(zx + zd)} {fmt(base - HL)} H {fmt(zx + zw)} V {fmt(base)} "
        f"H {fmt(zx)} V {fmt(base - HL * 0.90)} "
        f"L {fmt(zx + zw - zd)} {fmt(top + HL)} H {fmt(zx + 0.5)} Z"
    )

    # --- light v helper ---
    def make_light_v(vx, vw=43.5):
        st = 8.4
        tip = 7.6
        cx = vx + vw / 2.0
        dx = (cx - tip / 2.0) - vx
        slope = xh / dx
        yi = top + slope * (cx - (vx + st))
        return (
            f"M {fmt(vx)} {fmt(top)} H {fmt(vx + st)} "
            f"L {fmt(cx)} {fmt(yi)} "
            f"L {fmt(vx + vw - st)} {fmt(top)} H {fmt(vx + vw)} "
            f"L {fmt(cx + tip / 2.0)} {fmt(base)} H {fmt(cx - tip / 2.0)} Z"
        )

    v1x = 46.5
    vw = 43.0
    light_paths.append(make_light_v(v1x, vw))

    v2x = v1x + vw + 5.0  # 94.5
    light_paths.append(make_light_v(v2x, vw))

    # --- n (light geometric) ---
    nx = v2x + vw + 11.0  # 148.5
    nw = 47.0
    light_paths.append(build_geo_n(nx, nw, SL, HL, top, base, ov))

    # --- m (MONUMENTAL BOLD — the semantic syllable shift `mod` = Tree!) ---
    mx = nx + nw + 13.5  # cohesive single word with crisp syllable shift!
    m_path, m_end = build_geo_m(mx, 22.0, SB, HB, top, base, ov)
    bold_paths.append(m_path)

    # --- o (MONUMENTAL BOLD circle!) ---
    ox = m_end + 10.5
    ow = 62.5
    ocx, ocy = ox + ow / 2.0, 70.0
    orx, ory = ow / 2.0, xh / 2.0 + ov
    bold_paths.append(ellipse_path(ocx, ocy, orx, ory, False) + " " + ellipse_path(ocx, ocy, orx - SB, ory - HB, True))

    # --- d (MONUMENTAL BOLD trunk rising cleanly!) ---
    dx = ox + ow + 9.5
    dw = 60.5
    d_path, d_end = build_geo_d(dx, dw, SB, HB, top, base, asc, ov)
    bold_paths.append(d_path)

    total_w = d_end + 2.0
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="-4 0 {fmt(total_w + 8)} 114" fill="none">
  <g fill="currentColor" fill-rule="evenodd">
    {"".join(f'<path d="{p}"/>' for p in light_paths)}
    {"".join(f'<path d="{p}" class="brand-accent"/>' for p in bold_paths)}
  </g>
</svg>'''

    # Icon: Dual-weight `z` (light) + `m` (bold) or `v` (light) + `d` (bold)?
    # Even cleaner: `z` (light) nested with `d` (bold)? No — `zm` dual-weight monogram!
    # Build crisp centered `z` (light) + `m` (bold) 64x64 monogram? Actually `z` (light) + `o` (bold) or `z` + `d`?
    # Better: `zv`? No, **`z` (thin) + `m` (bold)** = ZvvnMod initials! Let's scale z (42w) + small gap + bold m (84w) -> too wide for square.
    # How about stacked or overlapping? No — **Dual-weight `z` + bold dot (`z·`)** OR bold geometric **`m`** with light diagonal slash?
    # Actually the cleanest 1:1 Swiss icon for Concept 05 is a **split-weight `z` (light top/diag) + bold solid circle `o`**, OR simply **bold `m` (mod)**!
    # Wait: even more iconic for `zvvnmod`: **Light `v` + Bold `v`** (echoing the exact dual-weight contrast inside the signature `vv` bigram)!
    # Let's craft Light `v` + Bold `v` for Concept 05's 1:1 Favicon!
    iv_l = make_light_v(0.0, 42.0)
    # Bold right v:
    def make_bold_v(vx, vw=44.0):
        st = 14.2
        tip = 12.0
        cx = vx + vw / 2.0
        dx_v = (cx - tip / 2.0) - vx
        slope = xh / dx_v
        yi = top + slope * (cx - (vx + st))
        return (
            f"M {fmt(vx)} {fmt(top)} H {fmt(vx + st)} "
            f"L {fmt(cx)} {fmt(yi)} "
            f"L {fmt(vx + vw - st)} {fmt(top)} H {fmt(vx + vw)} "
            f"L {fmt(cx + tip / 2.0)} {fmt(base)} H {fmt(cx - tip / 2.0)} Z"
        )
    iv_b = make_bold_v(47.0, 44.0)
    # Total span: 0..91 (center 45.5), y: 40..100 (center 70)
    icon = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" fill="none">
  <g transform="translate(6.5, -7.2) scale(0.56)" fill="currentColor">
    <path d="{iv_l}"/>
    <path d="{iv_b}" class="brand-accent"/>
  </g>
</svg>'''

    return svg, icon


# Generate all 5 concepts
concepts = [
    (
        "01-open-folio",
        "01 / 翻页双峰 · Open Folio",
        "核心创意：聚焦 zvvnmod 最具辨识度的双 v，雕琢成对称翻开的立体书页折痕（零 w 歧义，自带 App Icon 基因）",
        *build_concept_1(),
    ),
    (
        "02-calamus-reed",
        "02 / 芦苇切 · Calamus Reed-Pen",
        "核心创意：零多余符号的纯字体大师路线——全词贯彻传统蒙古文芦苇笔 26° 斜切收尾、粗细笔锋 vv、字怀墨阱与斜轴 o",
        *build_concept_2(),
    ),
    (
        "03-vertical-scroll",
        "03 / 竖脊柱 · Vertical Scroll",
        "核心创意：把传统蒙古文「自上而下竖排书脊」的气韵转译为修长建筑感窄体无衬线，n/m/o/d 共享笔直竖壁与半圆穹顶",
        *build_concept_3(),
    ),
    (
        "04-literary-serif",
        "04 / 竖墨典 · Literary Publishing",
        "核心创意：国际一线文学/知识出版物（Monocle / Kinfolk）高对比现代衬线，融入蒙古文书法额冠（titem）楔形起笔与竖眼 o",
        *build_concept_4(),
    ),
    (
        "05-swiss-dual-weight",
        "05 / 东木断 · Dual-Weight Swiss",
        "核心创意：纯瑞士平面构成智慧——轻盈的 zvvn（东方之光）与厚重扎根的 mod（大树之干）形成字重对比，0.1 秒自然断词，纯黑白即成立",
        *build_concept_5(),
    ),
]

# Clean old v1 concept files so directory stays spotless
for fn in os.listdir(OUT_DIR):
    if fn.startswith("concept-") and fn.endswith(".svg"):
        os.remove(os.path.join(OUT_DIR, fn))

for slug, title, subtitle, wordmark_svg, icon_svg in concepts:
    with open(os.path.join(OUT_DIR, f"{slug}.svg"), "w", encoding="utf-8") as f:
        f.write(wordmark_svg)
    with open(os.path.join(OUT_DIR, f"{slug}-icon.svg"), "w", encoding="utf-8") as f:
        f.write(icon_svg)

# Build Interactive Brand Showcase HTML (for opening directly in browser / IDE preview!)
cards_html = []
for slug, title, subtitle, wordmark_svg, icon_svg in concepts:
    cards_html.append(f'''
    <section class="concept-card" id="{slug}">
      <div class="concept-header">
        <div>
          <div class="concept-title">{title}</div>
          <div class="concept-sub">{subtitle}</div>
        </div>
        <div class="concept-badges">
          <div class="icon-chip light" title="Light App Icon">{icon_svg}</div>
          <div class="icon-chip dark" title="Dark App Icon">{icon_svg}</div>
          <div class="icon-chip brand" title="Brand Blue App Icon">{icon_svg}</div>
        </div>
      </div>

      <div class="stage-grid">
        <div class="stage light-stage">
          <span class="stage-label">PURE MONOCHROME</span>
          <div class="logo-hero mono">{wordmark_svg}</div>
        </div>
        <div class="stage dark-stage">
          <span class="stage-label">DARK MODE (#121315)</span>
          <div class="logo-hero">{wordmark_svg}</div>
        </div>
        <div class="stage brand-stage">
          <span class="stage-label">BRAND BLUE (#0084FF)</span>
          <div class="logo-hero">{wordmark_svg}</div>
        </div>
        <div class="stage paper-stage">
          <span class="stage-label">READING PAPER (#FAF6EE)</span>
          <div class="logo-hero">{wordmark_svg}</div>
        </div>
      </div>

      <div class="ui-strip">
        <div class="mock-nav light-nav">
          <div class="nav-left">
            <div class="nav-logo">{wordmark_svg}</div>
            <div class="nav-search"></div>
          </div>
          <div class="nav-dots"><span></span><span></span><span></span></div>
        </div>
        <div class="mock-nav dark-nav">
          <div class="nav-left">
            <div class="nav-logo">{wordmark_svg}</div>
            <div class="nav-search"></div>
          </div>
          <div class="nav-dots"><span></span><span></span><span></span></div>
        </div>
        <div class="mock-nav kids-nav">
          <div class="nav-left">
            <div class="nav-logo">{wordmark_svg}</div>
            <span class="kids-pill">Kids</span>
          </div>
          <div class="nav-dots"><span></span><span></span></div>
        </div>
        <div class="size-test">
          <span class="size-label">OPTICAL SCALE (26px / 19px / 14px)</span>
          <div class="size-row">
            <div class="sz-32">{wordmark_svg}</div>
            <div class="sz-22">{wordmark_svg}</div>
            <div class="sz-16">{wordmark_svg}</div>
          </div>
        </div>
      </div>
    </section>
    ''')

showcase_html = f'''<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>zvvnmod — Brand Wordmark Identity Proposals</title>
<style>
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  body {{
    font-family: -apple-system, BlinkMacSystemFont, "SF Pro Display", "Inter", "PingFang SC", sans-serif;
    background: #f3f3f0;
    color: #16171a;
    padding: 36px 32px 56px;
    -webkit-font-smoothing: antialiased;
  }}
  .board-header {{
    max-width: 1340px;
    margin: 0 auto 28px;
    display: flex;
    justify-content: space-between;
    align-items: flex-end;
    border-bottom: 1px solid #dcdcd5;
    padding-bottom: 18px;
  }}
  .board-header h1 {{
    font-size: 25px;
    font-weight: 650;
    letter-spacing: -0.025em;
  }}
  .board-header p {{
    font-size: 13px;
    color: #656870;
    margin-top: 5px;
  }}
  .board-meta {{
    font-size: 11px;
    color: #7c8089;
    text-align: right;
    letter-spacing: 0.08em;
    text-transform: uppercase;
  }}
  .grid {{
    max-width: 1340px;
    margin: 0 auto;
    display: flex;
    flex-direction: column;
    gap: 24px;
  }}
  .concept-card {{
    background: #ffffff;
    border: 1px solid #e4e4de;
    border-radius: 16px;
    padding: 22px 24px 24px;
    box-shadow: 0 1px 3px rgba(0,0,0,0.025);
  }}
  .concept-header {{
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 16px;
    gap: 16px;
  }}
  .concept-title {{
    font-size: 16px;
    font-weight: 650;
    letter-spacing: -0.01em;
    color: #141518;
  }}
  .concept-sub {{
    font-size: 12.5px;
    color: #676b74;
    margin-top: 3px;
    line-height: 1.45;
  }}
  .concept-badges {{
    display: flex;
    gap: 8px;
    flex-shrink: 0;
  }}
  .icon-chip {{
    width: 42px;
    height: 42px;
    border-radius: 10px;
    display: flex;
    align-items: center;
    justify-content: center;
    padding: 6px;
  }}
  .icon-chip svg {{ width: 100%; height: 100%; }}
  .icon-chip.light {{ background: #f6f6f4; border: 1px solid #e4e4de; color: #16171a; }}
  .icon-chip.dark {{ background: #16171a; color: #f5f6f8; }}
  .icon-chip.brand {{ background: #0084ff; color: #ffffff; }}
  .icon-chip.light .brand-accent {{ fill: #0084ff; }}
  .icon-chip.dark .brand-accent {{ fill: #4a9eff; }}
  .icon-chip.brand .brand-accent {{ fill: #ffffff; }}

  .stage-grid {{
    display: grid;
    grid-template-columns: 1.35fr 1.35fr 1fr 1fr;
    gap: 12px;
    margin-bottom: 12px;
  }}
  .stage {{
    border-radius: 12px;
    padding: 34px 24px 28px;
    position: relative;
    display: flex;
    align-items: center;
    justify-content: center;
    min-height: 132px;
  }}
  .stage-label {{
    position: absolute;
    top: 9px;
    left: 12px;
    font-size: 9.5px;
    font-weight: 600;
    letter-spacing: 0.08em;
    opacity: 0.48;
  }}
  .logo-hero {{
    width: 100%;
    display: flex;
    justify-content: center;
  }}
  .logo-hero svg {{
    height: 56px;
    width: auto;
    max-width: 100%;
  }}
  .light-stage {{ background: #ffffff; border: 1px solid #eaeae4; color: #141518; }}
  /* Pure monochrome stage keeps brand-accent identical to ink so we prove it works in 1 color! */
  .light-stage .mono .brand-accent {{ fill: currentColor; }}
  .dark-stage {{ background: #121315; color: #eef0f4; }}
  .dark-stage .brand-accent {{ fill: #4a9eff; }}
  .brand-stage {{ background: #0084ff; color: #ffffff; }}
  .brand-stage .brand-accent {{ fill: #ffffff; }}
  .paper-stage {{ background: #faf6ee; border: 1px solid #eae2d1; color: #26221c; }}
  .paper-stage .brand-accent {{ fill: #c96f1b; }}

  .ui-strip {{
    display: grid;
    grid-template-columns: 1fr 1fr 0.85fr 1.25fr;
    gap: 12px;
  }}
  .mock-nav {{
    border-radius: 10px;
    padding: 0 14px;
    height: 46px;
    display: flex;
    align-items: center;
    justify-content: space-between;
  }}
  .light-nav {{ background: #ffffff; border: 1px solid #eaeae4; color: #141518; }}
  .light-nav .brand-accent {{ fill: #0084ff; }}
  .dark-nav {{ background: #1c1d20; border: 1px solid #2b2d33; color: #eef0f4; }}
  .dark-nav .brand-accent {{ fill: #4a9eff; }}
  .kids-nav {{ background: #faf6ee; border: 1px solid #eae2d1; color: #1b6f5b; }}
  .kids-nav .brand-accent {{ fill: #e68a2e; }}
  .nav-left {{ display: flex; align-items: center; gap: 10px; }}
  .nav-logo {{ display: flex; align-items: center; }}
  .nav-logo svg {{ height: 22px; width: auto; }}
  .nav-search {{ width: 22px; height: 22px; border-radius: 99px; background: currentColor; opacity: 0.08; }}
  .nav-dots {{ display: flex; gap: 6px; }}
  .nav-dots span {{ width: 13px; height: 13px; border-radius: 99px; background: currentColor; opacity: 0.13; }}
  .kids-pill {{
    font-size: 11px;
    font-weight: 700;
    padding: 2px 7px;
    border-radius: 99px;
    background: #ff9f43;
    color: #fff;
  }}
  .size-test {{
    background: #f8f8f6;
    border: 1px solid #ecece6;
    border-radius: 10px;
    padding: 6px 14px;
    display: flex;
    flex-direction: column;
    justify-content: center;
    gap: 4px;
  }}
  .size-label {{
    font-size: 9px;
    font-weight: 600;
    letter-spacing: 0.07em;
    color: #888b94;
  }}
  .size-row {{
    display: flex;
    align-items: baseline;
    gap: 15px;
    color: #16171a;
  }}
  .size-row .brand-accent {{ fill: #0084ff; }}
  .sz-32 svg {{ height: 25px; width: auto; }}
  .sz-22 svg {{ height: 18px; width: auto; }}
  .sz-16 svg {{ height: 13.5px; width: auto; }}
</style>
</head>
<body>
  <header class="board-header">
    <div>
      <h1>zvvnmod — Brand Wordmark Identity Proposals (V2)</h1>
      <p>5 套完全不同基因的原创纯矢量字标 · 手工 Bézier 路径构建 · 适配纯黑白 / 夜间模式 / 主站导航栏 / 儿童站 / App Icon</p>
    </div>
    <div class="board-meta">5 DIRECTIONS · PURE SVG</div>
  </header>
  <main class="grid">
    {"".join(cards_html)}
  </main>
</body>
</html>'''

with open(os.path.join(OUT_DIR, "showcase.html"), "w", encoding="utf-8") as f:
    f.write(showcase_html)

closeup_html = f'''<!DOCTYPE html>
<html>
<head><meta charset="UTF-8"/>
<style>
  body {{ margin: 0; background: #fff; padding: 24px 36px; font-family: -apple-system, sans-serif; }}
  .row {{ margin-bottom: 24px; border-bottom: 1px solid #ececec; padding-bottom: 18px; }}
  .lbl {{ font-size: 13px; font-weight: 700; color: #444; margin-bottom: 10px; }}
  .wrap {{ display: flex; align-items: center; gap: 36px; }}
  .wm svg {{ height: 96px; width: auto; color: #111; }}
  .wm.duo .brand-accent {{ fill: #0084ff; }}
  .wm.mono .brand-accent {{ fill: #111; }}
  .ic svg {{ height: 76px; width: 76px; color: #111; border: 1px solid #e4e4e4; border-radius: 16px; padding: 8px; }}
  .ic .brand-accent {{ fill: #0084ff; }}
</style></head>
<body>
  {"".join(f'<div class="row"><div class="lbl">{title}</div><div class="wrap"><div class="wm mono">{w}</div><div class="wm duo">{w}</div><div class="ic">{ic}</div></div></div>' for _, title, _, w, ic in concepts)}
</body></html>'''

with open(os.path.join(OUT_DIR, "closeup.html"), "w", encoding="utf-8") as f:
    f.write(closeup_html)

print("Generated V2 (5 concepts) in:", OUT_DIR)
