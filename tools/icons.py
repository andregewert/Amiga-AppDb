#!/usr/bin/env python3
# icons.py - Workbench icons of the AppDb distribution
#
# Copyright (c) 2026 André Gewert <agewert@ubergeek.de>, MIT License
#
# The icon writer and the motifs drawer, readme, license, install and tiles
# come from amiga-devkit/tools/amigaicons.py (git submodule). This file adds
# the motifs of the programs:
#   appdb     a database (cylinder) with coloured programs on it
#   editor    the database with a pencil in front of it
# The NewIcons have motifs of their own: blue layers with a program on each.
# BenchBar has the same motifs in its tools/icons.py.
#
# Run directly (or "make icons") to write sample icons of all styles to
# icons/<Style>/ and a preview picture icons/preview.png.

import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'amiga-devkit', 'tools'))
import amigaicons as gi  # noqa: E402

from amigaicons import WBDRAWER, WBTOOL, WBPROJECT  # noqa: E402,F401

BLACK, WHITE = gi.BLACK, gi.WHITE
N_SKY = (170, 204, 238)                         # light blue, not in the palette of NewIcons


def pic_appdb():
    c = gi.Canvas(40, 24)
    for x in range(7, 33):
        a = int(round(3 * max(0.0, 1 - ((x - 19.5) / 13.0) ** 2) ** 0.5))
        for y in range(3 - a, 20 + a + 1):
            line = x in (7, 32) or y in (3 - a, 3 + a, 9 + a, 14 + a, 20 + a)
            c.p[y][x] = 1 if line else 3 if x > 26 and y > 3 + a else 2
    return c


def pencil(put, x, y, body, edge, wood, n, half=2):
    """ a pencil with its tip at x, y, leaning to the upper right; n: its
        length, half: half its width in pixels """
    for py in range(y - n - half, y + 1):
        for px in range(x, x + n + half + 1):
            along, across = (px - x) + (y - py), (px - x) - (y - py)
            width = min(2 * half, along)        # pointed at the tip
            if along > 2 * n or abs(across) > width:
                continue
            put(px, py, edge if abs(across) >= width - 1 or along >= 2 * n - 1 or along < 3
                else wood if along < 4 * half else body)


def pic_editor():
    c = pic_appdb()

    def put(x, y, col):
        if 0 <= x < 40 and 0 <= y < 24:
            c.p[y][x] = col
    pencil(put, 19, 22, 3, 1, 2, 15)
    return c


def m_appdb(s, c):
    x0, x1, rx, ry, top, bottom = 5, 36, 16.0, 5.0, 7, 30
    tones = [gi.mix(gi.GREY[0], WHITE, 0.6), gi.GREY[0], gi.mix(*gi.GREY, 0.5), gi.GREY[1],
             gi.dim(gi.GREY[1], 0.8)]
    edge = s.line(gi.GREY[1])

    def arc(x):
        return ry * max(0.0, 1 - ((x - 20.5) / rx) ** 2) ** 0.5
    for x in range(x0, x1 + 1):
        a = int(round(arc(x)))
        for y in range(top - a, bottom + a + 1):
            if y <= top + a:                                    # the lid
                p = gi.mix(gi.GREY[0], WHITE, 0.8)
            else:
                p = tones[min(4, (x - x0) * 5 // (x1 - x0 + 1))]
            if x in (x0, x1) or y in (top - a, bottom + a) or y == top + a:
                p = edge
            elif y in (15 + a, 23 + a):                         # the grooves
                p = gi.dim(gi.GREY[1], 0.7)
            c.put(x, y, p)
    # the programs
    for x, y, col in ((9, 14, gi.RED), (17, 16, gi.GREEN), (25, 14, gi.BLUE)):
        c.rect(x, y, x + 6, y + 6, s.line(col[1]))
        c.rect(x + 1, y + 1, x + 5, y + 5, s.ramp(*col)(x, y, x + 6, y + 6))


def m_editor(s, c):
    m_appdb(s, c)
    pencil(c.put, 20, 34, (250, 200, 60),
           BLACK, (240, 215, 170), 18)


def n_appdb(c, sel):
    """ three layers with a program on each; selected: the top one lifts """
    base = gi.Box(9, 24, 8, 5, 5)
    gi.platform(c, 7, 33, 12, 5, base)
    for i, col in enumerate((gi.N_YELLOW, gi.N_GREEN, gi.N_RED)):
        box = gi.Box(9, 24 - 7 * i - (2 if sel and i == 2 else 0), 8, 5, 5)
        box.draw(c, N_SKY, gi.N_BLUE, gi.N_LBLUE, edge=WHITE)
        for t in (2, 3, 4):
            box.face_line(c, t, 14, 19, col)


def n_editor(c, sel):
    """ selected: the pencil has moved """
    n_appdb(c, False)
    d = 2 if sel else 0
    pencil(c.put, 19 + d, 32 - d, gi.N_YELLOW, gi.N_G51, WHITE, 14)


gi.register('appdb', pic_appdb, m_appdb, n_appdb)
gi.register('editor', pic_editor, m_editor, n_editor)

ROLES = ('drawer', 'appdb', 'editor', 'readme', 'license', 'install')
SAMPLES = (('Drawer', 'drawer', WBDRAWER, {}),
           ('AppDb', 'appdb', WBTOOL, {}),
           ('AppDbEditor', 'editor', WBTOOL, {}))

if __name__ == '__main__':
    gi.write_samples(os.path.join(ROOT, 'icons'), SAMPLES, ROLES)
