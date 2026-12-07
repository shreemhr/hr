"""Generates images/pattern-light.svg and pattern-dark.svg from icons.py. Run: python3 make_patterns.py"""
from icons import ICONS
T = 420
# (icon, x, y, rotation, scale)
LAYOUT = [("bottle",30,30,-12,1.7),("martini",250,70,10,1.6),("steak",120,170,-8,1.6),("wine",330,210,14,1.5),("chef",40,310,6,1.6),("beer",220,330,-10,1.5)]
def build(color, op):
    g = ""
    for n,x,y,r,s in LAYOUT:
        g += f'<g transform="translate({x} {y}) rotate({r} 12 12) scale({s})">{ICONS[n]}</g>'
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{T}" height="{T}" viewBox="0 0 {T} {T}">'
            f'<g fill="none" stroke="{color}" stroke-opacity="{op}" stroke-width="0.75" stroke-linecap="round" stroke-linejoin="round">{g}</g></svg>')
open("images/pattern-light.svg","w").write(build("#201713",.10))
open("images/pattern-dark.svg","w").write(build("#ffc477",.13))
