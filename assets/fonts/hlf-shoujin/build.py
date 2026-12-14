"""Rebuild with uv run --with fonttools --with brotli python build.py.
Original three-glyph display face. Coordinates use a 100-unit square, y down.
"""
from pathlib import Path
from fontTools.fontBuilder import FontBuilder
from fontTools.pens.ttGlyphPen import TTGlyphPen

glyphs = {'.notdef': TTGlyphPen(None).glyph()}
cmap = {}

def start(char):
    global pen
    pen = TTGlyphPen(None)
    cmap[ord(char)] = 'uni%04X' % ord(char)

def finish():
    glyphs[list(cmap.values())[-1]] = pen.glyph()

def stroke(*points):
    def xy(x, y):
        return round(10*x), round(850-10*y)
    pen.moveTo(xy(*points[0]))
    for p in points[1:]:
        if len(p) == 2:
            pen.lineTo(xy(*p))
        else:
            pen.qCurveTo(xy(*p[:2]), xy(*p[2:]))
    pen.closePath()

def bar(x,y,r,end):
    stroke((x,y-1),(x+5,y+.3),(r-8,end),(r-4,end-2),(r+2,end+1),
           (r,end+2.3),(r-7,end+1.6),(x+4,y+2.7))

def down(x,y,end):
    stroke((x-3,y-2),(x+3,y+1),(x+1.2,y+7),(x+1.7,end-6),
           (x+.2,end+1),(x-2.5,end-5),(x-1,y+4))

def left(x,y,r,end):
    stroke((x-2,y-3),(x+3,y+2),((x+r)/2+4,(y+end)/2+6,r,end),
           ((x+r)/2+2,(y+end)/2+2,x-2,y+1))

def sweep(x,y,r,end):
    stroke((x,y),(r-12,end-4,r+2,end),(r-10,end+.3),
           (r-14,end-1,x,y))

start('何')
left(31,9,3,53)
down(20,33,94)
bar(34,22,92,16)
stroke((75,19),(81,21),(79.3,26),(80,84),(78,90,74,94),(72,89),(60,80),
       (75,85),(76.5,84),(76,26))
stroke((33,40),(39,43),(41,68),(38,65))
stroke((37,43),(57,40),(60,37),(65,41),(62,44),(58,61),(54,62),(58,42),(38,45))
bar(39,63,59,60)
finish()

start('凌')
stroke((7,18),(22,23,20,31),(16,30),(13,25,7,18))
stroke((4,67),(11,69),(30,40),(15,72),(18,84),(14,82),(10,74))
bar(36,24,79,20)
down(58,7,36)
bar(26,40,92,35)
left(49,43,24,62)
sweep(66,40,95,55)
left(54,51,22,79)
stroke((49,61),(69,58),(73,55),(78,59),(74,62),(55,89,18,96),
       (51,85,69,60),(47,64))
sweep(40,65,95,90)
finish()

start('峰')
down(20,25,69)
stroke((4,42),(9,45),(8,68),(31,63),(32,65),(9,71),(6,74),(3,69),(5,66))
stroke((29,37),(35,40),(33,44),(32,69),(29,65),(30,43))
left(58,7,33,35)
stroke((52,18),(72,14),(76,11),(81,15),(77,18),(60,39,34,46),
       (58,35,72,16),(50,21))
sweep(49,21,96,40)
bar(44,51,82,47)
bar(45,62,80,58)
bar(33,74,92,69)
down(63,40,96)
finish()

fb = FontBuilder(1000, isTTF=True)
fb.setupGlyphOrder(list(glyphs))
fb.setupCharacterMap(cmap)
fb.setupGlyf(glyphs)
fb.setupHorizontalMetrics({k:(1000,getattr(g,'xMin',0)) for k,g in glyphs.items()})
fb.setupHorizontalHeader(ascent=850,descent=-150)
fb.setupNameTable(dict(familyName='HLF Shoujin',styleName='Regular',
    fullName='HLF Shoujin Regular',psName='HLFShoujin-Regular',
    copyright='Copyright 2026 The HLF Shoujin Project Authors',
    licenseDescription='SIL Open Font License 1.1',licenseInfoURL='https://openfontlicense.org/'))
fb.setupOS2(sTypoAscender=850,sTypoDescender=-150,usWinAscent=850,usWinDescent=150)
fb.setupPost()
fb.font.flavor='woff2'
fb.save(Path(__file__).with_name('HLFShoujin.woff2'))
