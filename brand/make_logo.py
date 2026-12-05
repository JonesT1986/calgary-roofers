"""Regenerates the Calgary Roofers logo kit (svg/, png/, favicon/, social/).
Needs: python3, fontTools, rsvg-convert, ImageMagick `convert`, Poppins fonts in D below.
Run from anywhere: python3 brand/make_logo.py
"""
import os, subprocess, shutil
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
D="/usr/share/fonts/truetype/google-fonts/"
bold=TTFont(D+"Poppins-Bold.ttf"); med=TTFont(D+"Poppins-Medium.ttf")

def text_path(font, text, x, y, size, tracking=0):
    gs=font.getGlyphSet(); cmap=font.getBestCmap(); upm=font["head"].unitsPerEm
    sc=size/upm; cx=x; out=[]
    for ch in text:
        g=cmap[ord(ch)]; pen=SVGPathPen(gs)
        tp=TransformPen(pen,(sc,0,0,-sc,cx,y)); gs[g].draw(tp)
        out.append(pen.getCommands()); cx+=gs[g].width*sc+tracking
    return " ".join(out), cx

def mark(navy,accent,l1,l2,l3,bg=True):
    s=""
    if bg: s+=f'<rect width="56" height="56" rx="11" fill="{navy}"/>'
    s+=(f'<path d="M28 11 49 22.5 28 34 7 22.5z" fill="{accent}"/>'
        f'<path d="M7 22.5 28 34v6L7 28.5z" fill="{l1}"/>'
        f'<path d="M49 22.5 28 34v6l21-11.5z" fill="{l2}"/>'
        f'<path d="M7 28.5 28 40v6L7 34.5z" fill="{l3}"/>'
        f'<path d="M49 28.5 28 40v6l21-11.5z" fill="{l3}" opacity=".7"/>')
    return s

def logo(navy_text, accent, markbg, ml, tag):
    # wordmark
    p1,x1=text_path(bold,"CALGARY",70,28,25,0.6)
    p2,x2=text_path(bold,"ROOFERS",x1+9,28,25,0.6)
    # fit tagline width to wordmark width
    t,tx=text_path(med,"FLAT ROOF REPAIR  ·  REPLACEMENT",71,47,10.2,1.55)
    W=max(x2,tx)+4
    svg=(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W:.0f} 56" width="{W:.0f}" height="56" role="img" aria-label="Calgary Roofers">'
         + mark(*markbg,*ml) +
         f'<path d="{p1}" fill="{navy_text}"/><path d="{p2}" fill="{accent}"/><path d="{t}" fill="{tag}"/></svg>')
    return svg,W

NAVY="#0f2a43"; OR="#f97316"; SLATE="#5b6b7b"
OUT=os.path.dirname(os.path.abspath(__file__))
for d in ("svg","png","favicon","social"):
    shutil.rmtree(f"{OUT}/{d}",ignore_errors=True); os.makedirs(f"{OUT}/{d}")
L=("#ffffff","#dbe4ee","#9fb2c6")

def horiz(word1,word2,tag,mk,bg=None):
    p1,x1=text_path(bold,"CALGARY",70,28,25,0.6); p2,x2=text_path(bold,"ROOFERS",x1+9,28,25,0.6)
    t,tx=text_path(med,"FLAT ROOF REPAIR  ·  REPLACEMENT",71,47,10.2,1.55); W=max(x2,tx)+4
    s=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W:.0f} 56" width="{W:.0f}" height="56" role="img" aria-label="Calgary Roofers">'
    if bg: s+=f'<rect width="{W:.0f}" height="56" fill="{bg}"/>'
    s+=mk+f'<path d="{p1}" fill="{word1}"/><path d="{p2}" fill="{word2}"/><path d="{t}" fill="{tag}"/></svg>'
    return s

def stacked(word1,word2,tag,mk,bg=None):
    # centred: mark on top, wordmark, tagline
    p1,x1=text_path(bold,"CALGARY",0,0,25,0.6); p2,x2=text_path(bold,"ROOFERS",0,0,25,0.6)
    w1=x1-0.6; w2=x2-0.6; t,tx=text_path(med,"FLAT ROOF REPAIR",0,0,9.6,1.7); wt=tx-1.7
    W=max(w1,w2)+40; cx=W/2
    s=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W:.0f} 172" width="{W:.0f}" height="172" role="img" aria-label="Calgary Roofers">'
    if bg: s+=f'<rect width="{W:.0f}" height="172" fill="{bg}"/>'
    s+=f'<g transform="translate({cx-28:.1f} 8)">{mk}</g>'
    s+=f'<g transform="translate({cx-w1/2:.1f} 102)"><path d="{p1}" fill="{word1}"/></g>'
    s+=f'<g transform="translate({cx-w2/2:.1f} 130)"><path d="{p2}" fill="{word2}"/></g>'
    s+=f'<g transform="translate({cx-wt/2:.1f} 154)"><path d="{t}" fill="{tag}"/></g></svg>'
    return s

tile=lambda c: f'<rect width="56" height="56" rx="11" fill="{c}"/>'
M_color=tile(NAVY)+mark(NAVY,OR,*L,bg=False)
M_ondark=tile("#143a5c")+mark(NAVY,OR,*L,bg=False)
M_mono_navy=mark(NAVY,NAVY,NAVY,NAVY,NAVY,bg=False)   # flat single-colour (layers via opacity)
def mono(c):
    return (f'<path d="M28 11 49 22.5 28 34 7 22.5z" fill="{c}"/>'
            f'<path d="M7 22.5 28 34v6L7 28.5z" fill="{c}" opacity=".75"/><path d="M49 22.5 28 34v6l21-11.5z" fill="{c}" opacity=".55"/>'
            f'<path d="M7 28.5 28 40v6L7 34.5z" fill="{c}" opacity=".4"/><path d="M49 28.5 28 40v6l21-11.5z" fill="{c}" opacity=".3"/>')
files={
 "svg/logo-horizontal-color.svg": horiz(NAVY,OR,SLATE,M_color),
 "svg/logo-horizontal-onDark.svg": horiz("#ffffff",OR,"#aebccb",M_ondark),
 "svg/logo-horizontal-mono-navy.svg": horiz(NAVY,NAVY,NAVY,mono(NAVY)),
 "svg/logo-horizontal-mono-white.svg": horiz("#ffffff","#ffffff","#ffffff",mono("#ffffff")),
 "svg/logo-stacked-color.svg": stacked(NAVY,OR,SLATE,M_color),
 "svg/logo-stacked-onDark.svg": stacked("#ffffff",OR,"#aebccb",M_ondark),
 "svg/icon-color.svg": f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 56 56">{M_color}</svg>',
 "svg/icon-mono-navy.svg": f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 56 56">{mono(NAVY)}</svg>',
 "svg/icon-mono-white.svg": f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 56 56">{mono("#ffffff")}</svg>',
 "svg/icon-orange-tile.svg": f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 56 56">{tile(OR)}{mono("#ffffff")}</svg>',
}
for k,v in files.items(): open(f"{OUT}/{k}","w").write(v)

def png(src,dst,w=None,h=None,bg=None):
    a=["rsvg-convert",f"{OUT}/{src}","-o",f"{OUT}/{dst}"]
    if w:a+=["-w",str(w)]
    if h:a+=["-h",str(h)]
    if bg:a+=["-b",bg]
    subprocess.run(a,check=True)
for n,bg in (("logo-horizontal-color",None),("logo-horizontal-onDark",None),("logo-stacked-color",None),("logo-stacked-onDark",None)):
    png(f"svg/{n}.svg",f"png/{n}-1200w.png",w=1200)
png("svg/logo-horizontal-color.svg","png/logo-horizontal-color-600w.png",w=600)
for s in (512,256,128):
    png("svg/icon-color.svg",f"png/icon-{s}.png",w=s,h=s)
# favicons
for s in (16,32,48): png("svg/icon-color.svg",f"favicon/favicon-{s}.png",w=s,h=s)
png("svg/icon-color.svg","favicon/apple-touch-icon.png",w=180,h=180)
png("svg/icon-color.svg","favicon/icon-192.png",w=192,h=192)
png("svg/icon-color.svg","favicon/icon-512.png",w=512,h=512)
shutil.copy(f"{OUT}/svg/icon-color.svg",f"{OUT}/favicon/icon.svg")
subprocess.run(["convert",f"{OUT}/favicon/favicon-16.png",f"{OUT}/favicon/favicon-32.png",f"{OUT}/favicon/favicon-48.png",f"{OUT}/favicon/favicon.ico"],check=True)
# social: profile avatar (square, padded) + OG share image 1200x630
av=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400"><rect width="400" height="400" fill="{NAVY}"/><g transform="translate(60 60) scale(5)">{mark(NAVY,OR,*L,bg=False)}</g></svg>'
open(f"{OUT}/social/avatar.svg","w").write(av); png("social/avatar.svg","social/avatar-400.png",w=400,h=400)
og=('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 630"><rect width="1200" height="630" fill="#0b1a2b"/>'
    f'<rect x="0" y="618" width="1200" height="12" fill="{OR}"/>')
p1,x1=text_path(bold,"CALGARY",0,0,54,1.2); p2,x2=text_path(bold,"ROOFERS",0,0,54,1.2)
h1,hx=text_path(bold,"Flat roofing in Calgary",0,0,86,0)
h2,hx2=text_path(med,"Repair, leaks and replacement. TPO, EPDM and torch-on.",0,0,34,0)
og+=f'<g transform="translate(80 84) scale(2.4)">{tile("#143a5c")}{mark(NAVY,OR,*L,bg=False)}</g>'
og+=f'<g transform="translate(240 164)"><path d="{p1}" fill="#fff"/></g><g transform="translate({240+x1+16:.0f} 164)"><path d="{p2}" fill="{OR}"/></g>'
og+=f'<g transform="translate(80 400)"><path d="{h1}" fill="#fff"/></g><g transform="translate(80 470)"><path d="{h2}" fill="#aebccb"/></g>'
og+='</svg>'
open(f"{OUT}/social/og-image.svg","w").write(og); png("social/og-image.svg","social/og-image-1200x630.png",w=1200,h=630)
print("ok")
