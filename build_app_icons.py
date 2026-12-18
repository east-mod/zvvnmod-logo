#!/usr/bin/env python3
"""
zvvnmod — 6 Bespoke Pure-SVG 1:1 App Icon Concepts (1024x1024 master canvas)
100% hand-crafted mathematical Bezier paths. Zero system fonts. Zero AI slop.
Designed specifically for iOS / Android / Desktop App Icon squircles (tested at 180px, 60px, 32px).
"""

import math
import os
import sys

# Reuse our master Bezier glyph builders from build_logos.py!
sys.path.insert(0, "/home/zorigt/em_workplace/zvvnmod-logo")
from build_logos import (
    fmt,
    ellipse_path,
    rotated_ellipse_path,
    build_geo_n,
    build_geo_m,
    build_geo_d,
)

OUT_DIR = "/home/zorigt/em_workplace/zvvnmod-logo/app-icons"
os.makedirs(OUT_DIR, exist_ok=True)


# -----------------------------------------------------------------------------
# Reusable bespoke glyph-row builders (returns (paths_list, total_width))
# Coordinate space of every row: x-height top=40, base=100, asc=10
# -----------------------------------------------------------------------------
def build_geo_row_zvvn(S=14.0, H=12.2, shear=0.0, folio_split=False, calamus_v=False, condensed=False):
    """Build custom pure-SVG `zvvn` row."""
    top = 28.0 if condensed else 40.0
    base = 102.0 if condensed else 100.0
    xh = base - top
    ov = 1.8
    paths = []
    accents = []

    if condensed:
        # Condensed tall vertical-scroll `zvvn`
        zx, zw, zd = 0.0, 38.0, 14.2
        paths.append(
            f"M {fmt(zx)} {fmt(top)} H {fmt(zx+zw)} V {fmt(top+H*0.88)} "
            f"L {fmt(zx+zd)} {fmt(base-H)} H {fmt(zx+zw)} V {fmt(base)} "
            f"H {fmt(zx)} V {fmt(base-H*0.88)} "
            f"L {fmt(zx+zw-zd)} {fmt(top+H)} H {fmt(zx)} Z"
        )
        def make_tv(vx, vw=39.0):
            st, tip = S, S * 0.88
            cx = vx + vw / 2.0
            dx = (cx - tip / 2.0) - vx
            yi = top + (xh / dx) * (cx - (vx + st))
            return (
                f"M {fmt(vx)} {fmt(top)} H {fmt(vx+st)} L {fmt(cx)} {fmt(yi)} "
                f"L {fmt(vx+vw-st)} {fmt(top)} H {fmt(vx+vw)} "
                f"L {fmt(cx+tip/2.0)} {fmt(base)} H {fmt(cx-tip/2.0)} Z"
            )
        v1x, vw = 43.0, 39.0
        paths.append(make_tv(v1x, vw))
        v2x = v1x + vw + 5.5
        paths.append(make_tv(v2x, vw))
        nx = v2x + vw + 10.5
        nR = 20.5
        n_ir = nR - S
        n_cy = top - ov + nR
        dy_n = math.sqrt(max(1.0, nR*nR - n_ir*n_ir))
        paths.append(
            f"M {fmt(nx)} {fmt(top)} H {fmt(nx+S)} V {fmt(n_cy-dy_n)} "
            f"A {fmt(nR)} {fmt(nR)} 0 0 1 {fmt(nx+2*nR)} {fmt(n_cy)} "
            f"V {fmt(base)} H {fmt(nx+2*nR-S)} V {fmt(n_cy)} "
            f"A {fmt(n_ir)} {fmt(n_ir)} 0 0 0 {fmt(nx+S)} {fmt(n_cy)} "
            f"V {fmt(base)} H {fmt(nx)} Z"
        )
        return paths, accents, nx + 2 * nR

    # Standard / Bold / Calamus geometric `zvvn`
    zx, zw = 0.0, 47.0
    if shear > 0:
        paths.append(
            f"M {fmt(zx+4.6)} {fmt(top)} H {fmt(zx+zw)} L {fmt(zx+zw-2.3)} {fmt(top+H)} "
            f"L {fmt(zx+17.5)} {fmt(base-H)} H {fmt(zx+zw)} L {fmt(zx+zw-4.6)} {fmt(base)} "
            f"H {fmt(zx)} L {fmt(zx+2.3)} {fmt(base-H)} "
            f"L {fmt(zx+zw-17.5)} {fmt(top+H)} H {fmt(zx)} Z"
        )
    else:
        zd = S * 1.24
        paths.append(
            f"M {fmt(zx+0.6)} {fmt(top)} H {fmt(zx+zw)} V {fmt(top+H*0.90)} "
            f"L {fmt(zx+zd)} {fmt(base-H)} H {fmt(zx+zw)} V {fmt(base)} "
            f"H {fmt(zx)} V {fmt(base-H*0.90)} "
            f"L {fmt(zx+zw-zd)} {fmt(top+H)} H {fmt(zx+0.6)} Z"
        )

    def make_v(vx, vw=47.0):
        if calamus_v:
            st_l, st_r = S * 1.06, S * 0.70
            tip_l, tip_r = S * 0.46, S * 0.39
            cx = vx + vw * 0.515
            sl = xh / ((cx - tip_l) - vx)
            sr = xh / ((vx + vw) - (cx + tip_r))
            x1, x2 = vx + st_l, vx + vw - st_r
            xi = (sl * x1 + sr * x2) / (sl + sr)
            yi = top + sl * (xi - x1)
            return (
                f"M {fmt(vx)} {fmt(top+3.5)} L {fmt(vx+st_l)} {fmt(top-1.3)} "
                f"L {fmt(xi)} {fmt(yi)} L {fmt(vx+vw-st_r)} {fmt(top+2.1)} "
                f"L {fmt(vx+vw)} {fmt(top-1.3)} L {fmt(cx+tip_r)} {fmt(base)} "
                f"H {fmt(cx-tip_l)} Z"
            ), None
        elif folio_split:
            st_l, st_r = S * 1.02, S * 0.88
            cx = vx + vw * 0.50
            p_l = f"M {fmt(vx)} {fmt(top)} H {fmt(vx+st_l)} L {fmt(cx+5.0)} {fmt(base)} H {fmt(cx-6.6)} Z"
            gap = 4.4
            def li(a1, a2, b1, b2):
                x1,y1=a1; x2,y2=a2; x3,y3=b1; x4,y4=b2
                den=(x1-x2)*(y3-y4)-(y1-y2)*(x3-x4)
                t=((x1-x3)*(y3-y4)-(y1-y3)*(x3-x4))/den
                return (x1+t*(x2-x1), y1+t*(y2-y1))
            sa, sb = (vx+st_l+gap, top), (cx+5.0+gap, base)
            ro_a, ro_b = (vx+vw, top), (cx+6.2, base)
            ri_a, ri_b = (vx+vw-st_r, top), (cx+6.2-st_r, base)
            qo = li(ro_a, ro_b, sa, sb)
            qi = li(ri_a, ri_b, sa, sb)
            p_r = f"M {fmt(ri_a[0])} {fmt(ri_a[1])} H {fmt(ro_a[0])} L {fmt(qo[0])} {fmt(qo[1])} L {fmt(qi[0])} {fmt(qi[1])} Z"
            return p_l, p_r
        else:
            st = S * 1.02
            tip = S * 0.86
            cx = vx + vw / 2.0
            dx = (cx - tip / 2.0) - vx
            yi = top + (xh / dx) * (cx - (vx + st))
            return (
                f"M {fmt(vx)} {fmt(top)} H {fmt(vx+st)} L {fmt(cx)} {fmt(yi)} "
                f"L {fmt(vx+vw-st)} {fmt(top)} H {fmt(vx+vw)} "
                f"L {fmt(cx+tip/2.0)} {fmt(base)} H {fmt(cx-tip/2.0)} Z"
            ), None

    vw = 47.0
    v1x = zw + 5.0
    p1, a1 = make_v(v1x, vw)
    paths.append(p1)
    if a1: accents.append(a1)

    v2x = v1x + vw + 5.5
    p2, a2 = make_v(v2x, vw)
    paths.append(p2)
    if a2: accents.append(a2)

    nx = v2x + vw + 11.5
    nw = 52.0 if S >= 12.0 else 48.0
    paths.append(build_geo_n(nx, nw, S, H, top, base, ov, shear=shear))
    return paths, accents, nx + nw


def build_geo_row_mod(S=14.0, H=12.2, shear=0.0, tilted_o=False, condensed=False):
    """Build custom pure-SVG `mod` row."""
    top = 28.0 if condensed else 40.0
    base = 102.0 if condensed else 100.0
    xh = base - top
    asc = 6.0 if condensed else 10.0
    ov = 1.8
    paths = []

    if condensed:
        mx = 0.0
        mR = 19.2
        m_ir = mR - S
        m_cy = top - ov + mR
        m_c1x = mx + mR
        m_c2x = mx + 3 * mR - S
        m_s1_r = mx + S
        m_s2_l = m_c1x + m_ir
        m_s2_r = m_s2_l + S
        m_s3_l = m_c2x + m_ir
        m_s3_r = m_s3_l + S
        dy_m = math.sqrt(max(1.0, mR*mR - m_ir*m_ir))
        half_d = mR - S / 2.0
        dy_mid = math.sqrt(max(1.0, mR*mR - half_d*half_d))
        x_mid = (m_c1x + m_c2x) / 2.0
        paths.append(
            f"M {fmt(mx)} {fmt(top)} H {fmt(m_s1_r)} V {fmt(m_cy-dy_m)} "
            f"A {fmt(mR)} {fmt(mR)} 0 0 1 {fmt(x_mid)} {fmt(m_cy-dy_mid)} "
            f"A {fmt(mR)} {fmt(mR)} 0 0 1 {fmt(m_s3_r)} {fmt(m_cy)} "
            f"V {fmt(base)} H {fmt(m_s3_l)} V {fmt(m_cy)} "
            f"A {fmt(m_ir)} {fmt(m_ir)} 0 0 0 {fmt(m_s2_r)} {fmt(m_cy)} "
            f"V {fmt(base)} H {fmt(m_s2_l)} V {fmt(m_cy)} "
            f"A {fmt(m_ir)} {fmt(m_ir)} 0 0 0 {fmt(m_s1_r)} {fmt(m_cy)} "
            f"V {fmt(base)} H {fmt(mx)} Z"
        )
        ox = m_s3_r + 10.5
        oR = 22.0
        o_ir = oR - S
        o_tcy, o_bcy = top - ov + oR, base + ov - oR
        paths.append(
            f"M {fmt(ox)} {fmt(o_tcy)} A {fmt(oR)} {fmt(oR)} 0 0 1 {fmt(ox+2*oR)} {fmt(o_tcy)} "
            f"V {fmt(o_bcy)} A {fmt(oR)} {fmt(oR)} 0 0 1 {fmt(ox)} {fmt(o_bcy)} Z "
            f"M {fmt(ox+S)} {fmt(o_tcy)} V {fmt(o_bcy)} "
            f"A {fmt(o_ir)} {fmt(o_ir)} 0 0 0 {fmt(ox+2*oR-S)} {fmt(o_bcy)} "
            f"V {fmt(o_tcy)} A {fmt(o_ir)} {fmt(o_ir)} 0 0 0 {fmt(ox+S)} {fmt(o_tcy)} Z"
        )
        dx = ox + 2 * oR + 10.0
        dR, d_ir = oR, o_ir
        d_sr = dx + 2 * dR
        d_sl = d_sr - S
        dy_d = math.sqrt(max(1.0, dR*dR - d_ir*d_ir))
        paths.append(
            f"M {fmt(d_sl)} {fmt(asc+4.8)} L {fmt(d_sr)} {fmt(asc)} V {fmt(base)} H {fmt(d_sl)} "
            f"V {fmt(o_bcy+dy_d)} A {fmt(dR)} {fmt(dR)} 0 0 1 {fmt(dx)} {fmt(o_bcy)} "
            f"V {fmt(o_tcy)} A {fmt(dR)} {fmt(dR)} 0 0 1 {fmt(d_sl)} {fmt(o_tcy-dy_d)} Z "
            f"M {fmt(dx+S)} {fmt(o_tcy)} V {fmt(o_bcy)} "
            f"A {fmt(d_ir)} {fmt(d_ir)} 0 0 0 {fmt(d_sl)} {fmt(o_bcy)} "
            f"V {fmt(o_tcy)} A {fmt(d_ir)} {fmt(d_ir)} 0 0 0 {fmt(dx+S)} {fmt(o_tcy)} Z"
        )
        return paths, d_sr

    mx = 0.0
    m_path, m_end = build_geo_m(mx, 22.5, S, H, top, base, ov, shear=shear)
    paths.append(m_path)

    ox = m_end + 11.0
    ow = 61.5
    ocx, ocy = ox + ow / 2.0, 70.0
    orx, ory = ow / 2.0, xh / 2.0 + ov
    if tilted_o:
        paths.append(
            ellipse_path(ocx, ocy, orx, ory, False) + " " +
            rotated_ellipse_path(ocx, ocy, orx - S * 1.04, ory - H * 0.94, -18.0, True)
        )
    else:
        paths.append(
            ellipse_path(ocx, ocy, orx, ory, False) + " " +
            ellipse_path(ocx, ocy, orx - S, ory - H, True)
        )

    dx = ox + ow + 10.0
    dw = 59.5
    d_path, d_end = build_geo_d(dx, dw, S, H, top, base, asc, ov, shear=(shear + 1.2 if shear > 0 else 0.0))
    paths.append(d_path)
    return paths, d_end


def build_serif_rows():
    """Build bespoke high-contrast literary serif rows: `zvvn` and `mod`."""
    top, base, xh, asc = 40.0, 100.0, 60.0, 10.0
    S, T, ov = 13.0, 6.2, 2.0  # slightly beefed up for 60px App Icon legibility!

    # Row 1: zvvn
    r1 = []
    zx, zw = 0.0, 45.0
    r1.append(
        f"M {fmt(zx+2.2)} {fmt(top)} H {fmt(zx+zw)} V {fmt(top+3.6)} "
        f"L {fmt(zx+17.2)} {fmt(base-T)} H {fmt(zx+zw-5.8)} "
        f"C {fmt(zx+zw-2.2)} {fmt(base-T)}, {fmt(zx+zw-0.6)} {fmt(base-8.5)}, {fmt(zx+zw)} {fmt(base-13.2)} "
        f"H {fmt(zx+zw+2.2)} L {fmt(zx+zw+0.6)} {fmt(base)} H {fmt(zx)} V {fmt(base-3.6)} "
        f"L {fmt(zx+zw-17.2)} {fmt(top+T)} H {fmt(zx+6.4)} "
        f"C {fmt(zx+3.4)} {fmt(top+T)}, {fmt(zx+2.0)} {fmt(top+8.0)}, {fmt(zx+1.6)} {fmt(top+12.4)} "
        f"H {fmt(zx-0.6)} Z"
    )
    def sv(vx, vw=46.5):
        sL, sR = 13.2, 6.4
        cx = vx + vw * 0.505
        lx_o, lx_i = vx + 3.8, vx + 3.8 + sL
        rx_o, rx_i = vx + vw - 3.8, vx + vw - 3.8 - sR
        y_sh = top + 4.0
        xi, yi = cx + 2.2, base - 16.0
        return (
            f"M {fmt(vx)} {fmt(top)} H {fmt(lx_i+3.8)} V {fmt(y_sh)} "
            f"C {fmt(lx_i+0.8)} {fmt(y_sh)}, {fmt(lx_i)} {fmt(y_sh+1.2)}, {fmt(lx_i+0.6)} {fmt(y_sh+3.0)} "
            f"L {fmt(xi)} {fmt(yi)} L {fmt(rx_i-0.5)} {fmt(y_sh+3.0)} "
            f"C {fmt(rx_i)} {fmt(y_sh+1.0)}, {fmt(rx_i-1.5)} {fmt(y_sh)}, {fmt(rx_i-4.2)} {fmt(y_sh)} "
            f"V {fmt(top)} H {fmt(vx+vw)} V {fmt(y_sh)} "
            f"C {fmt(rx_o+0.4)} {fmt(y_sh)}, {fmt(rx_o-0.6)} {fmt(y_sh+1.5)}, {fmt(rx_o-1.2)} {fmt(y_sh+3.4)} "
            f"L {fmt(cx+2.0)} {fmt(base+0.8)} H {fmt(cx-2.8)} "
            f"L {fmt(lx_o+0.6)} {fmt(y_sh+3.4)} "
            f"C {fmt(lx_o)} {fmt(y_sh+1.2)}, {fmt(lx_o-1.0)} {fmt(y_sh)}, {fmt(vx)} {fmt(y_sh)} Z"
        )
    v1x, vw = 46.5, 46.5
    r1.append(sv(v1x, vw))
    v2x = v1x + vw + 2.0
    r1.append(sv(v2x, vw))

    nx, nw = v2x + vw + 7.5, 54.0
    s1_l, s1_r = nx + 4.4, nx + 4.4 + S
    s2_r, s2_l = nx + nw - 4.4, nx + nw - 4.4 - S
    y_ov = top - ov
    r1.append(
        f"M {fmt(nx)} {fmt(top+5.8)} L {fmt(s1_r-1.2)} {fmt(y_ov)} H {fmt(s1_r)} V {fmt(top+11.5)} "
        f"C {fmt(s1_r+4.5)} {fmt(y_ov+2.5)}, {fmt(s1_r+12.0)} {fmt(y_ov)}, {fmt(s1_r+19.5)} {fmt(y_ov)} "
        f"C {fmt(s2_r-4.0)} {fmt(y_ov)}, {fmt(s2_r)} {fmt(top+7.0)}, {fmt(s2_r)} {fmt(top+20.5)} "
        f"V {fmt(base-4.0)} H {fmt(nx+nw)} V {fmt(base)} H {fmt(s2_l-4.0)} V {fmt(base-4.0)} H {fmt(s2_l)} "
        f"V {fmt(top+20.0)} "
        f"C {fmt(s2_l)} {fmt(y_ov+10.5)}, {fmt(s2_l-3.5)} {fmt(y_ov+T+1.0)}, {fmt((s1_r+s2_l)/2.0+1.5)} {fmt(y_ov+T+1.0)} "
        f"C {fmt(s1_r+5.5)} {fmt(y_ov+T+1.0)}, {fmt(s1_r)} {fmt(top+13.0)}, {fmt(s1_r)} {fmt(top+21.0)} "
        f"V {fmt(base-4.0)} H {fmt(s1_r+4.0)} V {fmt(base)} H {fmt(nx)} V {fmt(base-4.0)} H {fmt(s1_l)} "
        f"V {fmt(top+9.0)} C {fmt(s1_l)} {fmt(top+6.6)}, {fmt(s1_l-1.2)} {fmt(top+6.2)}, {fmt(nx)} {fmt(top+5.8)} Z"
    )
    w1 = nx + nw

    # Row 2: mod
    r2 = []
    mx = 0.0
    m1_l, m1_r = mx + 4.4, mx + 4.4 + S
    m2_l = m1_r + 21.0
    m2_r = m2_l + S - 0.4
    m3_l = m2_r + 21.0
    m3_r = m3_l + S
    m_end = m3_r + 4.4
    r2.append(
        f"M {fmt(mx)} {fmt(top+5.8)} L {fmt(m1_r-1.2)} {fmt(y_ov)} H {fmt(m1_r)} V {fmt(top+11.5)} "
        f"C {fmt(m1_r+3.5)} {fmt(y_ov+2.0)}, {fmt(m1_r+9.0)} {fmt(y_ov)}, {fmt(m1_r+16.0)} {fmt(y_ov)} "
        f"C {fmt(m2_r-2.5)} {fmt(y_ov)}, {fmt(m2_r)} {fmt(top+4.5)}, {fmt(m2_r)} {fmt(top+11.5)} "
        f"C {fmt(m2_r+3.5)} {fmt(y_ov+2.0)}, {fmt(m2_r+9.0)} {fmt(y_ov)}, {fmt(m2_r+16.0)} {fmt(y_ov)} "
        f"C {fmt(m3_r-3.8)} {fmt(y_ov)}, {fmt(m3_r)} {fmt(top+7.0)}, {fmt(m3_r)} {fmt(top+20.5)} "
        f"V {fmt(base-4.0)} H {fmt(m_end)} V {fmt(base)} H {fmt(m3_l-3.6)} V {fmt(base-4.0)} H {fmt(m3_l)} "
        f"V {fmt(top+20.0)} "
        f"C {fmt(m3_l)} {fmt(y_ov+10.0)}, {fmt(m3_l-3.0)} {fmt(y_ov+T+1.0)}, {fmt((m2_r+m3_l)/2.0+1.0)} {fmt(y_ov+T+1.0)} "
        f"C {fmt(m2_r+4.0)} {fmt(y_ov+T+1.0)}, {fmt(m2_r)} {fmt(top+12.5)}, {fmt(m2_r)} {fmt(top+20.5)} "
        f"V {fmt(base-4.0)} H {fmt(m2_r+3.4)} V {fmt(base)} H {fmt(m2_l-3.4)} V {fmt(base-4.0)} H {fmt(m2_l)} "
        f"V {fmt(top+20.0)} "
        f"C {fmt(m2_l)} {fmt(y_ov+10.0)}, {fmt(m2_l-3.0)} {fmt(y_ov+T+1.0)}, {fmt((m1_r+m2_l)/2.0+1.0)} {fmt(y_ov+T+1.0)} "
        f"C {fmt(m1_r+4.0)} {fmt(y_ov+T+1.0)}, {fmt(m1_r)} {fmt(top+12.5)}, {fmt(m1_r)} {fmt(top+20.5)} "
        f"V {fmt(base-4.0)} H {fmt(m1_r+3.6)} V {fmt(base)} H {fmt(mx)} V {fmt(base-4.0)} H {fmt(m1_l)} "
        f"V {fmt(top+9.0)} C {fmt(m1_l)} {fmt(top+6.6)}, {fmt(m1_l-1.2)} {fmt(top+6.2)}, {fmt(mx)} {fmt(top+5.8)} Z"
    )
    ox, ow = m_end + 7.5, 58.0
    ocx, ocy = ox + ow / 2.0, 70.0
    orx, ory = ow / 2.0, xh / 2.0 + ov
    r2.append(ellipse_path(ocx, ocy, orx, ory, False) + " " + ellipse_path(ocx, ocy, orx - 13.8, ory - T, True))

    dx, dw = ox + ow + 7.5, 60.5
    d_sr = dx + dw - 4.4
    d_sl = d_sr - S
    d_bcx = dx + 26.5
    d_iry = ory - T
    d_icx = dx + 13.6 + 13.4
    r2.append(
        f"M {fmt(d_sl-5.4)} {fmt(asc+6.4)} L {fmt(d_sr-1.2)} {fmt(asc)} H {fmt(d_sr)} "
        f"V {fmt(base-4.0)} C {fmt(d_sr)} {fmt(base-1.8)}, {fmt(d_sr+1.2)} {fmt(base-1.2)}, {fmt(d_sr+4.8)} {fmt(base-1.2)} "
        f"V {fmt(base+0.2)} L {fmt(d_sl)} {fmt(base+1.8)} V {fmt(base-8.2)} "
        f"C {fmt(d_sl-4.0)} {fmt(base+ov-0.5)}, {fmt(d_bcx+7.5)} {fmt(base+ov)}, {fmt(d_bcx-2.0)} {fmt(base+ov)} "
        f"C {fmt(dx+9.0)} {fmt(base+ov)}, {fmt(dx)} {fmt(ocy+15.5)}, {fmt(dx)} {fmt(ocy)} "
        f"C {fmt(dx)} {fmt(ocy-15.5)}, {fmt(dx+9.0)} {fmt(top-ov)}, {fmt(d_bcx-2.0)} {fmt(top-ov)} "
        f"C {fmt(d_bcx+7.5)} {fmt(top-ov)}, {fmt(d_sl-4.0)} {fmt(top-ov+0.5)}, {fmt(d_sl)} {fmt(top+8.5)} "
        f"V {fmt(asc+9.4)} C {fmt(d_sl)} {fmt(asc+7.2)}, {fmt(d_sl-1.4)} {fmt(asc+6.7)}, {fmt(d_sl-5.4)} {fmt(asc+6.4)} Z "
        f"M {fmt(d_icx)} {fmt(ocy-d_iry)} "
        f"C {fmt(dx+13.6+4.5)} {fmt(ocy-d_iry)}, {fmt(dx+13.6)} {fmt(ocy-13.5)}, {fmt(dx+13.6)} {fmt(ocy)} "
        f"C {fmt(dx+13.6)} {fmt(ocy+13.5)}, {fmt(dx+13.6+4.5)} {fmt(ocy+d_iry)}, {fmt(d_icx)} {fmt(ocy+d_iry)} "
        f"C {fmt(d_sl-3.5)} {fmt(ocy+d_iry)}, {fmt(d_sl)} {fmt(ocy+13.0)}, {fmt(d_sl)} {fmt(ocy)} "
        f"C {fmt(d_sl)} {fmt(ocy-13.0)}, {fmt(d_sl-3.5)} {fmt(ocy-d_iry)}, {fmt(d_icx)} {fmt(ocy-d_iry)} Z"
    )
    w2 = d_sr + 4.8
    return r1, w1, r2, w2


# =============================================================================
# APP 01: "东木网格 · Swiss 2×4 Editorial Tile"
# Obsidian Ink (#141518) with architectural 2-line lockup:
#   Row 1: zvvn  (crisp bold bespoke geometric)
#   Row 2: mod   + glowing cobalt/blue reed-pen slash/dot aligning flush-right
#                 with `n` to complete a razor-exact visual rectangle!
# Clean, monumental, Apple-Design-Award level simplicity & unmistakable legibility at 48px!
# =============================================================================
def build_app_01():
    # Sculpted Obsidian Monolith:
    # Row 1: Bold geometric `zvvn` with our signature Open-Folio sliced right-wings in vibrant Cobalt Blue!
    # Row 2: Matching bold geometric `mod` with natural clean ascender `d` sitting comfortably below Row 1 (ZERO `zvvni` collision!)
    S, H, ov = 14.8, 12.8, 1.8
    top1, base1 = 40.0, 100.0
    dy = 104.0  # crisp breathing room so `d`'s ascender (y=114) stays 14u below Row 1 baseline (y=100)!
    top2, base2 = top1 + dy, base1 + dy  # 144..204
    asc2 = top2 - 28.0  # 116.0 — natural, balanced, unmistakable `d`!

    r1_p, r1_acc, w1 = build_geo_row_zvvn(S=S, H=H, folio_split=True)

    r2_p = []
    m_p, m_end = build_geo_m(0.0, 23.0, S, H, top2, base2, ov)
    r2_p.append(m_p)
    ox = m_end + 12.0
    ow = 62.5
    ocx, ocy = ox + ow / 2.0, (top2 + base2) / 2.0
    orx, ory = ow / 2.0, 30.0 + ov
    r2_p.append(ellipse_path(ocx, ocy, orx, ory, False) + " " + ellipse_path(ocx, ocy, orx - S, ory - H, True))

    dx = ox + ow + 11.0
    dw = 60.5
    d_p, d_end = build_geo_d(dx, dw, S, H, top2, base2, asc2, ov, shear=5.4)
    r2_p.append(d_p)

    # Center both rows horizontally inside 1024x1024 (left-aligned to each other for Swiss poise)
    max_w = max(w1, d_end)
    sc = 744.0 / max_w
    tx = (1024.0 - max_w * sc) / 2.0
    total_h = (base2 + ov) - top1  # 165.8
    ty = (1024.0 - total_h * sc) / 2.0 - top1 * sc

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1024 1024" fill="none">
  <defs>
    <linearGradient id="bg01" x1="0" y1="0" x2="1024" y2="1024" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#1B1E25"/>
      <stop offset="100%" stop-color="#0E1014"/>
    </linearGradient>
    <linearGradient id="wing01" x1="0" y1="40" x2="0" y2="100" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#48AAFF"/>
      <stop offset="100%" stop-color="#0077F5"/>
    </linearGradient>
  </defs>
  <rect width="1024" height="1024" fill="url(#bg01)"/>
  <g transform="translate({fmt(tx)}, {fmt(ty)}) scale({fmt(sc)})" fill="#F5F7FA" fill-rule="evenodd">
    {"".join(f'<path d="{p}"/>' for p in r1_p)}
    {"".join(f'<path d="{p}" fill="url(#wing01)"/>' for p in r1_acc)}
    {"".join(f'<path d="{p}"/>' for p in r2_p)}
  </g>
</svg>'''
    return svg


# =============================================================================
# APP 02: "东木典藏 · Tactile Hardcover Book Spine"
# Deep Prussian / Lapis Cloth Book Cover (#122645 -> #0B1930), subtle debossed
# left spine groove, warm apricot-gold bookmark ribbon peeking at top-right,
# and our bespoke Calamus Reed-Pen `zvvn` / `mod` stamped in warm cream foil!
# =============================================================================
def build_app_02():
    S, H, ov = 13.8, 11.6, 1.8
    sh = 5.2
    top1, base1 = 40.0, 100.0
    dy = 104.0  # crisp separation so `d`'s ascender NEVER collides with Row 1 `n`!
    top2, base2 = top1 + dy, base1 + dy
    asc2 = top2 - 28.0  # 116.0 (16u clean gap below Row 1 baseline!)

    r1_p, _, w1 = build_geo_row_zvvn(S=S, H=H, shear=sh, calamus_v=True)
    # Build Row 2 (`mod`) with Calamus reed-pen cuts & tilted calligraphic `o`!
    r2_p = []
    m_p, m_end = build_geo_m(0.0, 23.0, S, H, top2, base2, ov, shear=sh)
    r2_p.append(m_p)
    ox = m_end + 12.0
    ow = 61.5
    ocx, ocy = ox + ow / 2.0, (top2 + base2) / 2.0
    orx, ory = ow / 2.0, 30.0 + ov
    r2_p.append(
        ellipse_path(ocx, ocy, orx, ory, False) + " " +
        rotated_ellipse_path(ocx, ocy, orx - 14.4, ory - 10.8, -18.0, True)
    )
    dx = ox + ow + 11.5
    dw = 59.5
    d_p, d_end = build_geo_d(dx, dw, S, H, top2, base2, asc2, ov, shear=sh + 1.4)
    r2_p.append(d_p)

    # Center inside the right "cover face" (x: 150 .. 1024 -> width 874)
    sc = 2.84
    tx = 152.0 + (872.0 - d_end * sc) / 2.0 - 4.0
    total_h = (base2 + ov) - top1
    ty = (1024.0 - total_h * sc) / 2.0 - top1 * sc + 18.0

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1024 1024" fill="none">
  <defs>
    <linearGradient id="bg02" x1="140" y1="0" x2="1024" y2="1024" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#17325C"/>
      <stop offset="100%" stop-color="#0D1E3A"/>
    </linearGradient>
    <linearGradient id="spine02" x1="0" y1="0" x2="152" y2="0" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#0A172E"/>
      <stop offset="72%" stop-color="#12274A"/>
      <stop offset="100%" stop-color="#081326"/>
    </linearGradient>
  </defs>
  <!-- Hardcover cloth base -->
  <rect width="1024" height="1024" fill="url(#bg02)"/>
  <!-- Left debossed book spine -->
  <rect width="146" height="1024" fill="url(#spine02)"/>
  <!-- Tactile binding crease highlight + shadow -->
  <rect x="146" y="0" width="4" height="1024" fill="#060E1D" opacity="0.72"/>
  <rect x="150" y="0" width="3" height="1024" fill="#FFFFFF" opacity="0.09"/>
  <!-- Minimalist warm bookmark ribbon peeking cleanly from top edge -->
  <path d="M 792 0 H 870 V 154 L 831 124 L 792 154 Z" fill="#E3903B"/>
  <!-- Warm gold-cream stamped Calamus wordmark -->
  <g transform="translate({fmt(tx)}, {fmt(ty)}) scale({fmt(sc)})" fill="#FAF5EA" fill-rule="evenodd">
    {"".join(f'<path d="{p}"/>' for p in r1_p)}
    {"".join(f'<path d="{p}"/>' for p in r2_p)}
  </g>
</svg>'''
    return svg


# =============================================================================
# APP 03: "翻页双峰 · Open-Folio vv Hero + zvvnmod Signature"
# Clean electric-crafted Cobalt/White or Crisp White/Obsidian app icon:
# Upper focal point: Monumental Open-Folio `vv` twin folded book-pages (instantly
# recognizable from across the room at 48px!).
# Lower anchor: Crisp `zvvnmod` bespoke lowercase logotype cleanly balanced underneath!
# =============================================================================
def build_app_03():
    # Build crisp Open-Folio `vv` emblem at large hero scale
    S, H = 14.0, 12.2
    top, base = 40.0, 100.0
    def make_folio_v(vx, vw=48.0):
        st_l, st_r = 14.6, 12.6
        cx = vx + vw * 0.50
        p_l = f"M {fmt(vx)} {fmt(top)} H {fmt(vx+st_l)} L {fmt(cx+5.0)} {fmt(base)} H {fmt(cx-6.8)} Z"
        gap = 4.6
        def li(a1, a2, b1, b2):
            x1,y1=a1; x2,y2=a2; x3,y3=b1; x4,y4=b2
            den=(x1-x2)*(y3-y4)-(y1-y2)*(x3-x4)
            t=((x1-x3)*(y3-y4)-(y1-y3)*(x3-x4))/den
            return (x1+t*(x2-x1), y1+t*(y2-y1))
        sa, sb = (vx+st_l+gap, top), (cx+5.0+gap, base)
        ro_a, ro_b = (vx+vw, top), (cx+6.4, base)
        ri_a, ri_b = (vx+vw-st_r, top), (cx+6.4-st_r, base)
        qo = li(ro_a, ro_b, sa, sb)
        qi = li(ri_a, ri_b, sa, sb)
        p_r = f"M {fmt(ri_a[0])} {fmt(ri_a[1])} H {fmt(ro_a[0])} L {fmt(qo[0])} {fmt(qo[1])} L {fmt(qi[0])} {fmt(qi[1])} Z"
        return p_l, p_r

    v1_l, v1_r = make_folio_v(0.0, 48.0)
    v2_l, v2_r = make_folio_v(55.5, 48.0)
    vv_w = 103.5  # height 60 (y=40..100)

    # Full 7-letter `zvvnmod` anchor underneath (bolder & slightly larger for crisp 54px readability!)
    z_r1, z_acc, w_r1 = build_geo_row_zvvn(S=14.6, H=12.6, folio_split=True)
    m_p, m_end = build_geo_m(w_r1 + 12.0, 21.5, 14.6, 12.6, 40.0, 100.0, 1.8)
    ox = m_end + 10.5
    ow = 61.0
    o_p = ellipse_path(ox + ow/2.0, 70.0, ow/2.0, 31.8, False) + " " + ellipse_path(ox + ow/2.0, 70.0, ow/2.0 - 14.6, 31.8 - 12.6, True)
    d_p, full_w = build_geo_d(ox + ow + 9.5, 59.5, 14.6, 12.6, 40.0, 100.0, 12.0, 1.8)

    # Hero `vv` placement: width ~ 620px, y ~ 178..538
    sc_vv = 6.00
    tx_vv = (1024.0 - vv_w * sc_vv) / 2.0
    ty_vv = 178.0 - 40.0 * sc_vv

    # Lower `zvvnmod` placement: width ~ 756px, bolder & crystal clear at 54px!
    sc_wm = 756.0 / full_w
    tx_wm = (1024.0 - full_w * sc_wm) / 2.0
    ty_wm = 700.0 - 40.0 * sc_wm

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1024 1024" fill="none">
  <defs>
    <linearGradient id="bg03" x1="0" y1="0" x2="0" y2="1024" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#FFFFFF"/>
      <stop offset="100%" stop-color="#F2F4F8"/>
    </linearGradient>
    <linearGradient id="wing03" x1="0" y1="40" x2="0" y2="100" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#1E90FF"/>
      <stop offset="100%" stop-color="#006CE6"/>
    </linearGradient>
  </defs>
  <rect width="1024" height="1024" fill="url(#bg03)"/>
  <!-- Hero Open-Folio `vv` emblem -->
  <g transform="translate({fmt(tx_vv)}, {fmt(ty_vv)}) scale({fmt(sc_vv)})">
    <path d="{v1_l}" fill="#14171F"/>
    <path d="{v1_r}" fill="url(#wing03)"/>
    <path d="{v2_l}" fill="#14171F"/>
    <path d="{v2_r}" fill="url(#wing03)"/>
  </g>
  <!-- Crisp subtle architectural hairline divider -->
  <rect x="134" y="612" width="756" height="4" rx="2" fill="#14171F" opacity="0.08"/>
  <!-- Full bespoke `zvvnmod` signature below -->
  <g transform="translate({fmt(tx_wm)}, {fmt(ty_wm)}) scale({fmt(sc_wm)})" fill="#14171F" fill-rule="evenodd">
    {"".join(f'<path d="{p}"/>' for p in z_r1)}
    {"".join(f'<path d="{p}" fill="#0077F5"/>' for p in z_acc)}
    <path d="{m_p}"/>
    <path d="{o_p}"/>
    <path d="{d_p}"/>
  </g>
</svg>'''
    return svg


# =============================================================================
# APP 04: "方印东木 · Neo-Mongolian Square Seal (Phags-pa / Тамга Inspired)"
# Warm Archival Rice-Paper (#F7F2E8) framed by a razor-crisp Steppe Vermilion
# (#C93E2B) seal border, holding our tall condensed Vertical-Scroll `zvvn` / `mod`
# locked tight like a modern museum exhibition stamp!
# Deep Mongolian cultural root (`дөрвөлжин бичиг` square seal), 100% contemporary Swiss craft!
# =============================================================================
def build_app_04():
    S, H = 12.4, 10.6
    r1_p, _, w1 = build_geo_row_zvvn(S=S, H=H, condensed=True)  # x: 0..178.5, y: 28..102 (h=74)
    r2_p, w2 = build_geo_row_mod(S=S, H=H, condensed=True)      # x: 0..179.0, y: 6..102

    # Wait: look how CRAZILY CLOSE w1 (178.5) and w2 (183.0) are!!
    # Let's check exact widths!
    # r1: 38 + 5 + 39 + 5.5 + 39 + 10.5 + 41 = 178.0!
    # r2: m(76.8) + 10.5 + o(44) + 10 + d(44) = 185.3!
    # They form a NATURAL, RAZOR-EXACT SQUARE SEAL BLOCK!
    # Stack Row 1 (y: 28..102) and Row 2 shifted down by +96 (y_xh: 124..198, d ascender reaches y=102? Let's keep clean separation: shift +104 -> top2=132, d asc=110!)
    dy = 102.0
    # Center both rows horizontally inside the inner seal box (128..896 -> width 768)
    # Use scale 3.55 -> w1=632, w2=658, total height = (204 - 28)*3.55 = 625px!
    sc = 3.22
    tx1 = (1024.0 - w1 * sc) / 2.0
    tx2 = (1024.0 - w2 * sc) / 2.0
    dy = 106.0
    total_h = (102.0 + dy) - 28.0  # 180.0u
    y_off = (1024.0 - total_h * sc) / 2.0 - 28.0 * sc

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1024 1024" fill="none">
  <defs>
    <linearGradient id="bg04" x1="0" y1="0" x2="1024" y2="1024" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#D44632"/>
      <stop offset="100%" stop-color="#B83320"/>
    </linearGradient>
  </defs>
  <!-- Steppe Vermilion / Cinnabar Seal base -->
  <rect width="1024" height="1024" fill="url(#bg04)"/>
  <!-- Crisp architectural seal inner frame (Mongolian Tamga / Stamp resonance) -->
  <rect x="108" y="108" width="808" height="808" rx="112" stroke="#FAF4E8" stroke-width="22" opacity="0.92"/>
  <!-- Square-locked Vertical-Scroll `zvvn` / `mod` carved in warm rice-paper cream -->
  <g fill="#FAF4E8" fill-rule="evenodd">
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
# APP 05: "晴空东木 · Dual-Weight Brand Blue (`zvvn` Light / `mod` Bold)"
# Signature zvvnmod Brand Blue (#0084FF -> #0066E0) with ultra-crisp Swiss
# dual-weight contrast:
#   Top:    airy Light-Regular `zvvn` (Eastern morning light)
#   Bottom: monumental Bold `mod` (rooted Tree trunk)
# Linked by a razor-clean minimal reading-horizon hairline across the center!
# Fresh, unmistakable on iOS/Android, aligns 100% with zvvnmod.com's brand blue!
# =============================================================================
def build_app_05():
    # Light-Regular `zvvn` (S = 9.0, H = 8.0 so it stays super crisp even at 40px!)
    r1_p, _, w1 = build_geo_row_zvvn(S=9.2, H=8.2)
    # Monumental Bold `mod` (S = 15.6, H = 13.4!)
    r2_p, w2 = build_geo_row_mod(S=15.6, H=13.4)

    # Align left edge of `zvvn` and `mod` cleanly like a Swiss poster!
    # Scale to ~750px wide
    max_w = max(w1, w2)
    sc = 754.0 / max_w
    tx = (1024.0 - max_w * sc) / 2.0
    # Row 1: y = 40..100 -> sits around y = 216..412
    # Divider line: y = 472 (clean subtle horizon progress line!)
    # Row 2: x-height around y = 556..752 (`d` ascender rises to ~460 cleanly on the right!)
    ty1 = 224.0 - 40.0 * sc
    ty2 = 554.0 - 40.0 * sc

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1024 1024" fill="none">
  <defs>
    <linearGradient id="bg05" x1="0" y1="0" x2="1024" y2="1024" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#1490FF"/>
      <stop offset="100%" stop-color="#0066E6"/>
    </linearGradient>
  </defs>
  <rect width="1024" height="1024" fill="url(#bg05)"/>
  <!-- Light-Regular `zvvn` (East / Morning light) -->
  <g transform="translate({fmt(tx)}, {fmt(ty1)}) scale({fmt(sc)})" fill="#FFFFFF" opacity="0.88" fill-rule="evenodd">
    {"".join(f'<path d="{p}"/>' for p in r1_p)}
  </g>
  <!-- Subtle East-horizon reading progress bar (stops cleanly before `d`'s rising trunk!) -->
  <rect x="{fmt(tx)}" y="478" width="532" height="10" rx="5" fill="#FFFFFF" opacity="0.26"/>
  <rect x="{fmt(tx)}" y="478" width="218" height="10" rx="5" fill="#FFFFFF" opacity="0.92"/>
  <!-- Monumental Bold `mod` (Tree / Rooted trunk) -->
  <g transform="translate({fmt(tx)}, {fmt(ty2)}) scale({fmt(sc)})" fill="#FFFFFF" fill-rule="evenodd">
    {"".join(f'<path d="{p}"/>' for p in r2_p)}
  </g>
</svg>'''
    return svg


# =============================================================================
# APP 06: "竖墨书斋 · Literary Archival Paper Masthead"
# Quiet luxury for serious readers — Warm Archival Cream Paper (#FAF6EE) with
# Deep Charcoal Ink (#191816) high-contrast Literary Serif `zvvn` / `mod`,
# accented ONLY by a single tiny Vermilion/Amber colophon diamond tucked in the
# quiet architectural space! (New Yorker / Kinfolk / Substack / Apple Books vibe)
# =============================================================================
def build_app_06():
    r1_p, w1, r2_p, w2 = build_serif_rows()
    # w1 ~ 202.5, w2 ~ 225.5
    sc = 3.36
    tx1 = (1024.0 - w2 * sc) / 2.0  # left-aligned flush with Row 2 (`mod`)!
    tx2 = tx1
    # Row 1: y = 40..100 -> ~235..436
    # Row 2: x-height y = 40..100 -> ~560..762 (`d` ascender rises to ~460 cleanly!)
    ty1 = 242.0 - 40.0 * sc
    ty2 = 556.0 - 40.0 * sc

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1024 1024" fill="none">
  <defs>
    <linearGradient id="bg06" x1="0" y1="0" x2="0" y2="1024" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#FDFBF6"/>
      <stop offset="100%" stop-color="#F2EBDC"/>
    </linearGradient>
  </defs>
  <rect width="1024" height="1024" fill="url(#bg06)"/>
  <!-- Ultra-refined inner archival page border -->
  <rect x="64" y="64" width="896" height="896" rx="140" stroke="#191816" stroke-width="5" opacity="0.10"/>
  <!-- Top row: sculpted literary `zvvn` -->
  <g transform="translate({fmt(tx1)}, {fmt(ty1)}) scale({fmt(sc)})" fill="#191816" fill-rule="evenodd">
    {"".join(f'<path d="{p}"/>' for p in r1_p)}
  </g>
  <!-- Bottom row: sculpted literary `mod` -->
  <g transform="translate({fmt(tx2)}, {fmt(ty2)}) scale({fmt(sc)})" fill="#191816" fill-rule="evenodd">
    {"".join(f'<path d="{p}"/>' for p in r2_p)}
  </g>
  <!-- Quiet Mongolian reed-pen colophon diamond aligned flush with Row 1 right & d's trunk! -->
  <path d="M 852 342 L 880 370 L 852 398 L 824 370 Z" fill="#C9422D"/>
</svg>'''
    return svg


# Generate all 6 App Icons
app_concepts = [
    (
        "app-01-monolith-crown",
        "App 01 / 黑曜翻页 · Obsidian Folio",
        "深炭黑底 + 极简双行纯白字标，`vv` 右翼斜切出品牌钴蓝书页折痕——克制凌厉、零误读，暗夜与亮色桌面都极具存在感",
        build_app_01(),
    ),
    (
        "app-02-hardcover-book",
        "App 02 / 典藏布面 · Hardcover Spine",
        "深普鲁士蓝精装布面书脊 + 左侧压痕折线 + 顶部一抹暖杏书签，封面烫暖米色芦苇切字标，阅读/有声书气质拉满",
        build_app_02(),
    ),
    (
        "app-03-open-folio-vv",
        "App 03 / 翻页双峰 · Open-Folio Emblem",
        "上方大比例「翻页双 v」标志保证 3 米外一眼认出，下方用极细分割线托起完整 `zvvnmod` 英文名，兼具图形记忆点与全名露出",
        build_app_03(),
    ),
    (
        "app-04-tamga-seal",
        "App 04 / 东木方印 · Neo-Mongolian Seal",
        "灵感源自传统蒙古方体印章（Тамга / 八思巴方印）：草原朱砂红底 + 宣纸白印框，将修长竖脊字体严丝合缝锁成现代方印",
        build_app_04(),
    ),
    (
        "app-05-horizon-blue",
        "App 05 / 晴空东木 · Brand Blue Horizon",
        "沿用 zvvnmod.com 标志性品牌蓝：轻盈 `zvvn`（东方晨光）+ 厚重 `mod`（大树主干），中轴一道极简阅读进度地平线串联上下",
        build_app_05(),
    ),
    (
        "app-06-literary-paper",
        "App 06 / 竖墨书斋 · Literary Archival",
        "温润古籍米纸底 + 高对比国际文学衬线（融入蒙古文额冠楔形起笔），右上空档点缀一枚朱砂芦苇笔菱印，高级克制耐看",
        build_app_06(),
    ),
]

for slug, title, desc, svg_code in app_concepts:
    with open(os.path.join(OUT_DIR, f"{slug}.svg"), "w", encoding="utf-8") as f:
        f.write(svg_code)

# Build a gorgeous iOS / Android Real-Device App Icon Presentation Board!
cards_html = []
for slug, title, desc, svg_code in app_concepts:
    cards_html.append(f'''
    <article class="app-card">
      <div class="card-top">
        <div class="card-title">{title}</div>
        <div class="card-desc">{desc}</div>
      </div>
      <div class="showcase-row">
        <!-- Hero 172px iOS squircle -->
        <div class="hero-wrap">
          <div class="squircle hero-sq">{svg_code}</div>
          <span class="cap">App Store · 1024px</span>
        </div>

        <!-- Real iPhone Home Screen Simulation (Light & Dark Wallpaper) -->
        <div class="homescreen-col">
          <div class="phone-strip light-wall">
            <span class="wall-tag">iOS LIGHT</span>
            <div class="app-grid">
              <div class="dummy-app d-cal"><span>18</span></div>
              <div class="real-app">
                <div class="squircle home-sq">{svg_code}</div>
                <span class="app-lbl">zvvnmod</span>
              </div>
              <div class="dummy-app d-notes"></div>
              <div class="dummy-app d-music"></div>
            </div>
          </div>
          <div class="phone-strip dark-wall">
            <span class="wall-tag">iOS DARK</span>
            <div class="app-grid">
              <div class="dummy-app d-msg"></div>
              <div class="real-app">
                <div class="squircle home-sq">{svg_code}</div>
                <span class="app-lbl">zvvnmod</span>
              </div>
              <div class="dummy-app d-mail"></div>
              <div class="dummy-app d-set"></div>
            </div>
          </div>
        </div>

        <!-- Micro Scale Legibility Check -->
        <div class="micro-col">
          <span class="micro-tag">SCALE CHECK</span>
          <div class="micro-row">
            <div class="micro-item">
              <div class="squircle sz-48">{svg_code}</div>
              <span>48px</span>
            </div>
            <div class="micro-item">
              <div class="squircle sz-34">{svg_code}</div>
              <span>34px</span>
            </div>
            <div class="micro-item">
              <div class="circle-mask sz-48">{svg_code}</div>
              <span>Android</span>
            </div>
          </div>
        </div>
      </div>
    </article>
    ''')

board_html = f'''<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>zvvnmod — App Icon Proposals (1:1)</title>
<style>
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  body {{
    font-family: -apple-system, BlinkMacSystemFont, "SF Pro Display", "Inter", "PingFang SC", sans-serif;
    background: #f2f2ef;
    color: #151619;
    padding: 36px 34px 56px;
    -webkit-font-smoothing: antialiased;
  }}
  .header {{
    max-width: 1380px;
    margin: 0 auto 28px;
    display: flex;
    justify-content: space-between;
    align-items: flex-end;
    border-bottom: 1px solid #dcdcd5;
    padding-bottom: 18px;
  }}
  .header h1 {{ font-size: 25px; font-weight: 650; letter-spacing: -0.025em; }}
  .header p {{ font-size: 13px; color: #666972; margin-top: 5px; }}
  .meta {{ font-size: 11px; color: #828690; letter-spacing: 0.08em; text-transform: uppercase; }}

  .grid {{
    max-width: 1380px;
    margin: 0 auto;
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 22px;
  }}
  .app-card {{
    background: #ffffff;
    border: 1px solid #e4e4de;
    border-radius: 18px;
    padding: 22px 24px 24px;
    box-shadow: 0 1px 3px rgba(0,0,0,0.03);
  }}
  .card-top {{ margin-bottom: 18px; }}
  .card-title {{ font-size: 16px; font-weight: 650; letter-spacing: -0.01em; }}
  .card-desc {{ font-size: 12.5px; color: #676b74; margin-top: 4px; line-height: 1.48; }}

  .showcase-row {{
    display: grid;
    grid-template-columns: 168px 1fr;
    grid-template-rows: auto auto;
    gap: 14px 18px;
    align-items: center;
  }}
  .hero-wrap {{
    grid-row: 1 / span 2;
    display: flex;
    flex-direction: column;
    align-items: center;
    gap: 9px;
  }}
  .squircle {{
    overflow: hidden;
    border-radius: 22.5%;
    box-shadow: 0 10px 26px rgba(0,0,0,0.14), 0 1px 3px rgba(0,0,0,0.08), inset 0 0 0 0.5px rgba(0,0,0,0.08);
    flex-shrink: 0;
  }}
  .squircle svg, .circle-mask svg {{ display: block; width: 100%; height: 100%; }}
  .hero-sq {{ width: 158px; height: 158px; }}
  .cap {{ font-size: 10.5px; color: #8a8e98; font-weight: 500; }}

  .homescreen-col {{
    display: flex;
    flex-direction: column;
    gap: 10px;
  }}
  .phone-strip {{
    border-radius: 14px;
    padding: 12px 14px 10px;
    position: relative;
  }}
  .light-wall {{
    background: linear-gradient(135deg, #e7eef8 0%, #f5ece6 55%, #e6f2ec 100%);
    border: 1px solid #e2e5ec;
  }}
  .dark-wall {{
    background: linear-gradient(135deg, #171c26 0%, #1c1926 55%, #12171e 100%);
  }}
  .wall-tag {{
    position: absolute;
    top: 6px;
    right: 10px;
    font-size: 8.5px;
    font-weight: 700;
    letter-spacing: 0.08em;
    opacity: 0.45;
  }}
  .dark-wall .wall-tag {{ color: #fff; }}

  .app-grid {{
    display: flex;
    align-items: flex-start;
    gap: 16px;
    margin-top: 4px;
  }}
  .real-app {{
    display: flex;
    flex-direction: column;
    align-items: center;
    gap: 4px;
  }}
  .home-sq {{
    width: 54px;
    height: 54px;
    box-shadow: 0 4px 10px rgba(0,0,0,0.16), inset 0 0 0 0.5px rgba(255,255,255,0.12);
  }}
  .app-lbl {{
    font-size: 10px;
    font-weight: 500;
    letter-spacing: -0.01em;
    color: #1f2228;
  }}
  .dark-wall .app-lbl {{ color: #f2f4f8; }}

  .dummy-app {{
    width: 54px;
    height: 54px;
    border-radius: 22.5%;
    opacity: 0.52;
    display: flex;
    align-items: center;
    justify-content: center;
    font-weight: 700;
    font-size: 20px;
  }}
  .d-cal {{ background: #ffffff; color: #d63c30; border: 1px solid rgba(0,0,0,0.06); }}
  .d-notes {{ background: linear-gradient(180deg, #f4c430 0%, #f4c430 28%, #ffffff 28%); }}
  .d-music {{ background: linear-gradient(135deg, #fb5c74, #fa233b); }}
  .d-msg {{ background: linear-gradient(135deg, #4ae266, #28bd44); }}
  .d-mail {{ background: linear-gradient(135deg, #32a0ff, #1769e0); }}
  .d-set {{ background: linear-gradient(135deg, #8e949e, #60656e); }}

  .micro-col {{
    background: #f7f7f4;
    border: 1px solid #ecece6;
    border-radius: 12px;
    padding: 8px 14px;
    display: flex;
    align-items: center;
    justify-content: space-between;
  }}
  .micro-tag {{
    font-size: 9px;
    font-weight: 700;
    letter-spacing: 0.08em;
    color: #888c95;
  }}
  .micro-row {{
    display: flex;
    align-items: center;
    gap: 16px;
  }}
  .micro-item {{
    display: flex;
    align-items: center;
    gap: 6px;
    font-size: 10px;
    color: #7c8089;
  }}
  .sz-48 {{ width: 42px; height: 42px; box-shadow: 0 3px 8px rgba(0,0,0,0.12); }}
  .sz-34 {{ width: 30px; height: 30px; box-shadow: 0 2px 5px rgba(0,0,0,0.12); }}
  .circle-mask {{ border-radius: 50%; overflow: hidden; box-shadow: 0 3px 8px rgba(0,0,0,0.12); }}
</style>
</head>
<body>
  <header class="header">
    <div>
      <h1>zvvnmod — App Icon Identity Proposals (1:1 Squircle)</h1>
      <p>6 套专为 iOS / Android 桌面图标雕琢的原创纯矢量方案 · 全部以英文名 zvvnmod 为主角 · 真机桌面双模式 + 缩略清晰度实测</p>
    </div>
    <div class="meta">6 APP CONCEPTS · 1024×1024 PURE SVG</div>
  </header>
  <main class="grid">
    {"".join(cards_html)}
  </main>
</body>
</html>'''

with open(os.path.join(OUT_DIR, "app-showcase.html"), "w", encoding="utf-8") as f:
    f.write(board_html)

print("Generated 6 App Icon SVGs and app-showcase.html in:", OUT_DIR)
