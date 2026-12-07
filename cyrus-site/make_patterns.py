"""Generates images/pattern-light.svg and pattern-dark.svg from icons.py. Run: python3 make_patterns.py"""
from icons import ICONS
T = 300
# (icon, x, y, rotation, scale)
LAYOUT = [("bottle",18,16,-14,1.7),("wine",112,40,10,1.5),("steak",205,12,-8,1.6),
          ("fork",252,92,16,1.5),("martini",24,104,12,1.6),("beer",118,128,-10,1.6),
          ("chef",206,150,8,1.7),("bottle",30,206,18,1.6),("knife",108,226,-14,1.5),
          ("flame",178,232,6,1.5),("pepper",246,222,-12,1.4),("tomato",70,160,0,1.1),
          ("cleaver",150,84,-20,1.2),("wine",250,170,-18,1.1)]
def build(color, op):
    g = ""
    for n,x,y,r,s in LAYOUT:
        g += f'<g transform="translate({x} {y}) rotate({r} 12 12) scale({s})">{ICONS[n]}</g>'
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{T}" height="{T}" viewBox="0 0 {T} {T}">'
            f'<g fill="none" stroke="{color}" stroke-opacity="{op}" stroke-width="0.75" stroke-linecap="round" stroke-linejoin="round">{g}</g></svg>')
open("images/pattern-light.svg","w").write(build("#201713",.13))
open("images/pattern-dark.svg","w").write(build("#ffc477",.16))
