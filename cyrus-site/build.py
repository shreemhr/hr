#!/usr/bin/env python3
"""Static site generator for Cyrus Steakhouse & Bar. Run: python3 build.py"""
import os
from html import escape
from menu_data import FOOD, DRINKS, NOTE
from icons import svg as icon_svg

ROOT = os.path.dirname(os.path.abspath(__file__))
PHONE = "(918) 622-4000"
TEL = "tel:+19186224000"
PHONE_EXT = "(918) 622-4000 Ext. 7143"
TEL_EXT = "tel:+19186224000,7143"
PHONES = f'<a href="{TEL_EXT}">{PHONE_EXT}</a>'
ADDR1 = "3332 South 79th East Avenue"
ADDR2 = "Tulsa, OK, 74145"
OPENTABLE = "https://www.opentable.com/rest_profile.aspx?rid=1014172&restref=1014172"
DIRECTIONS = "https://goo.gl/maps/1gngZWDQNXr"
FACEBOOK = "https://www.facebook.com/profile.php?id=1738184636271248&ref=br_rs"
TWITTER = "https://twitter.com/CyrusSteakhouse"
MAP = ("https://www.google.com/maps?sll=36.114981,-95.892804&q=3332+South+79th+East+Avenue+"
       "Tulsa,+OK,+74145,+United+States&z=15&output=embed")

NAV = [("Home", "index.html#home-section"), ("Restaurant", "index.html#restaurant-section"),
       ("Menu", "index.html#menu-section"), ("Drinks", "drinks.html"),
       ("Reservations", "index.html#reservations-section"), ("Gallery", "gallery.html"),
       ("Contact Us", "contact.html")]

SLIDES = [
    ("hero-dining", "The Dining Room", "Riveted steel, reclaimed wood & a warm fireplace", "Interior"),
    ("hangar-steak", "Aged & Grilled", "Premium beef, cooked to maximize flavor", "Steaks"),
    ("bar", "The Bar", "Classic cocktails, craft & local beer", "Bar"),
    ("shrimp", "Smoked Shrimp Cocktail", "Horseradish tomato sauce", "Firsts"),
    ("lounge", "The Lounge", "Tufted leather & a quiet corner", "Interior"),
    ("heirloom", "Heirloom Tomatoes", "Burrata cheese, balsamic glaze", "Greens"),
    ("private-dining", "Private Dining", "Celebrations, large & small", "Events"),
    ("farm-chicken", "Farm Chicken", "Warm potato salad, black truffle reduction", "Entrées"),
]

GALLERY = [  # file, alt, category, w, h
    ("hero-dining", "Dining room with riveted steel fireplace wall and longhorn skull", "interiors", 1800, 1201),
    ("hangar-steak", "Sliced grilled steak with rosemary and roasted garlic", "food", 1400, 934),
    ("bar", "Bar with leather stools and shelves of spirits", "interiors", 1400, 933),
    ("shrimp", "Chilled shrimp with horseradish tomato sauce and lemon", "food", 1400, 934),
    ("chef", "Chef standing in front of a beef cuts wall mural", "team", 750, 500),
    ("lounge", "Lounge with tufted leather banquette and pendant lights", "interiors", 750, 500),
    ("heirloom", "Heirloom tomatoes with burrata and basil", "food", 1400, 934),
    ("dining-fireplace", "Dining room and fireplace wall", "interiors", 750, 500),
    ("farm-chicken", "Farm chicken with mushrooms and warm potato salad", "food", 750, 1125),
    ("short-rib-close", "Crispy onions over braised meat and potatoes", "food", 1400, 934),
    ("private-dining", "Private dining table beneath the longhorn wall", "interiors", 750, 500),
    ("meat-cheese", "Cured ham, artisan cheeses and whole grain mustard", "food", 1400, 934),
    ("booths", "High-back leather booths with wall sconces", "interiors", 500, 333),
    ("short-rib", "Plate topped with crispy fried onions", "food", 750, 500),
    ("dining-windows", "Main dining room with stone columns and windows", "interiors", 500, 333),
    ("heirloom-small", "Heirloom tomato salad on an oval plate", "food", 500, 333),
    ("dining-mural", "Dining room with vintage Route 66 gas station mural", "interiors", 750, 500),
    ("pork-chop", "Cheshire pork chop with mustard cream and fingerling potatoes", "food", 750, 500),
    ("bar-marble", "Bar with black marble counter and leather stools", "interiors", 750, 500),
    ("ribeye", "Grilled ribeye with rosemary and roasted garlic", "food", 750, 1125),
    ("lounge-fireplace", "Lounge seating by the stone fireplace", "interiors", 750, 500),
    ("shrimp-top", "Chilled shrimp cocktail with lemon and chives", "food", 500, 333),
    ("private-mural", "Long private dining table beside the mural wall", "interiors", 500, 333),
    ("rock-shrimp", "Crispy rock shrimp with cherry pepper aioli", "food", 750, 500),
    ("meat-cheese-board", "Meat and cheese board with olives and pickles", "food", 500, 333),
]

IC = {  # inline icons
    "phone": '<svg viewBox="0 0 24 24"><path d="M6.6 10.8a15 15 0 006.6 6.6l2.2-2.2a1 1 0 011-.25 11.4 11.4 0 003.6.57 1 1 0 011 1V20a1 1 0 01-1 1A17 17 0 013 4a1 1 0 011-1h3.5a1 1 0 011 1c0 1.25.2 2.45.57 3.57a1 1 0 01-.25 1z"/></svg>',
    "pin": '<svg viewBox="0 0 24 24"><path d="M12 2a7 7 0 00-7 7c0 5.2 7 13 7 13s7-7.8 7-13a7 7 0 00-7-7zm0 9.5A2.5 2.5 0 119.5 9 2.5 2.5 0 0112 11.5z"/></svg>',
    "clock": '<svg viewBox="0 0 24 24"><path d="M12 2a10 10 0 1010 10A10 10 0 0012 2zm4.2 14.2L11 13V7h1.5v5.2l4.5 2.7z"/></svg>',
    "fb": '<svg viewBox="0 0 24 24"><path d="M13.5 21v-7.5h2.5l.5-3h-3V8.6c0-.9.3-1.5 1.6-1.5h1.5V4.2c-.3 0-1.2-.1-2.200-.1-2.200 0-3.700 1.300-3.700 3.800v2.600H8v3h2.500V21z"/></svg>',
    "x": '<svg viewBox="0 0 24 24"><path d="M18.200 2.500h3.100l-6.800 7.700 8 10.600h-6.300l-4.900-6.400-5.600 6.400H2.600l7.300-8.300L2.300 2.500h6.400l4.400 5.900zm-1.100 16.500h1.700L7.500 4.300H5.700z"/></svg>',
    "arrow": '<svg viewBox="0 0 24 24"><path d="M5 12h14m-6-6l6 6-6 6" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>',
}

HEAD = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="#120e0b">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="images/hero-dining.webp">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Poppins:ital,wght@0,300;0,400;0,500;0,600;0,700;1,300;1,400&display=swap">
<link rel="stylesheet" href="css/style.css">
<link rel="icon" href="images/logo.webp" type="image/webp">
</head>
<body class="{body}">
<div class="preloader" aria-hidden="true"><img src="images/logo.webp" alt="" width="180" height="93"></div>
<div class="progress" aria-hidden="true"></div>
"""


def header(active):
    items = ""
    for label, href in NAV:
        cls = ' class="active"' if label == active else ""
        if label == "Menu":
            items += (f'<li class="has-sub"><a href="{href}"{cls}>{label}<i class="caret"></i></a><ul class="sub">'
                      f'<li><a href="food.html">{icon_svg("chef")}<span><b>Food Menu</b><small>Firsts · Steaks · Entrées · Sides</small></span></a></li>'
                      f'<li><a href="drinks.html">{icon_svg("martini")}<span><b>Drinks Menu</b><small>Cocktails · Beer · Wine</small></span></a></li></ul></li>')
        else:
            items += f'<li><a href="{href}"{cls}>{label}</a></li>'
    return f"""<header class="nav" id="nav">
  <div class="wrap nav-in">
    <a class="brand" href="index.html#home-section" aria-label="Cyrus Steakhouse &amp; Bar — Home"><img src="images/logo.webp" alt="Cyrus Steakhouse Tulsa" width="120" height="62"></a>
    <nav aria-label="Main"><ul class="menu" id="menu">{items}<li class="menu-cta"><a class="btn btn-sm" href="{OPENTABLE}" target="_blank" rel="noopener">Find a Table</a></li></ul></nav>
    <button class="burger" id="burger" aria-label="Toggle menu" aria-expanded="false" aria-controls="menu"><span></span><span></span><span></span></button>
  </div>
</header>
"""


def footer():
    return f"""<footer class="footer">
  <div class="wrap foot-grid">
    <div class="foot-brand"><img src="images/logo.webp" alt="Cyrus Steakhouse Tulsa" width="170" height="88" loading="lazy">
      <p>Locally Sourced × Crafted with Love</p></div>
    <div><h4>Visit</h4><address>Cyrus Steakhouse &amp; Bar<br>{ADDR1}<br>{ADDR2}<br>United States<br><a href="{TEL_EXT}">{PHONE_EXT}</a></address>
      <a class="text-link" href="{DIRECTIONS}" target="_blank" rel="noopener">Get Directions {IC['arrow']}</a></div>
    <div><h4>Explore</h4><ul class="foot-links"><li><a href="food.html">Food Menu</a></li><li><a href="drinks.html">Drinks Menu</a></li><li><a href="gallery.html">Gallery</a></li><li><a href="contact.html">Contact Us</a></li><li><a href="{OPENTABLE}" target="_blank" rel="noopener">Reservations</a></li></ul></div>
    <div><h4>Hours</h4><ul class="foot-hours"><li><span>Restaurant</span>5p–10p</li><li><span>Room Service</span>5p–11p</li><li><span>Bar</span>5p–11p</li></ul>
      <div class="social"><a href="{FACEBOOK}" target="_blank" rel="noopener" aria-label="Facebook">{IC['fb']}</a><a href="{TWITTER}" target="_blank" rel="noopener" aria-label="Twitter / X">{IC['x']}</a></div></div>
  </div>
  <div class="foot-bar"><div class="wrap"><span>© <span id="year">2026</span> Cyrus Steakhouse &amp; Bar. All rights reserved.</span><span>{ADDR1}, {ADDR2}</span></div></div>
</footer>
<a href="#" class="to-top" id="toTop" aria-label="Back to top">{IC['arrow']}</a>
<script src="js/main.js" defer></script>
</body>
</html>
"""


def item(it):
    price, name, desc = it
    d = f'<p class="mi-desc">{escape(desc)}</p>' if desc else ""
    return (f'<li class="mi reveal"><div class="mi-top"><span class="mi-name">{escape(name)}</span>'
            f'<span class="mi-dots"></span><span class="mi-price">{escape(price)}</span></div>{d}</li>')


def items(lst):
    return "".join(item(i) for i in lst)


def head(title, desc, body=""):
    return HEAD.format(title=title, desc=desc, body=body)


def deco(*specs):
    """specs: (icon, css-position-style)"""
    return '<div class="deco" aria-hidden="true">' + "".join(
        f'<span style="{st}">{icon_svg(n, sw=0.6)}</span>' for n, st in specs) + '</div>'


def section_head(eyebrow, title, light=False, center=True):
    return (f'<div class="sec-head{" center" if center else ""}{" on-dark" if light else ""} reveal">'
            f'<span class="eyebrow">{eyebrow}</span><h2>{title}</h2><span class="orn"><i></i></span></div>')


def page_hero(eyebrow, title, img, sub=""):
    return f"""<section class="page-hero" style="--bg:url(../images/{img}.webp)">
  <div class="ph-bg" data-speed="0.25"></div>
  <div class="wrap ph-in"><span class="eyebrow">{eyebrow}</span><h1>{title}</h1>{f'<p>{sub}</p>' if sub else ''}
  <nav class="crumbs" aria-label="Breadcrumb"><a href="index.html">Home</a><span>/</span><b>{eyebrow}</b></nav></div>
</section>
"""


# ───────────────────────── HOME ─────────────────────────
def home():
    marquee_txt = "".join(
        f"<span>{t}</span><i>✦</i>" for t in
        ["Locally Sourced × Crafted with Love", "Premium Aged Beef", "Farm-Fresh Sides", "Classic Cocktails",
         "Craft &amp; Local Beer", "Tulsa’s Mother Road Spirit"] * 2)

    slides = "".join(
        f'<figure class="slide" data-i="{i}"><img src="images/{f}.webp" alt="{escape(t)}" loading="lazy" draggable="false">'
        f'<figcaption><small>{c}</small><b>{escape(t)}</b><span>{escape(s)}</span></figcaption></figure>'
        for i, (f, t, s, c) in enumerate(SLIDES))

    tabs = [("firsts", "shrimp"), ("soups-greens", "heirloom"), ("steaks", "hangar-steak"), ("entrees", "farm-chicken")]
    food = {k: (n, s, l) for k, n, s, l in FOOD}
    tab_btns, tab_panels, tab_imgs = "", "", ""
    for i, (k, img) in enumerate(tabs):
        n, s, l = food[k]
        on = " is-active" if i == 0 else ""
        tab_btns += f'<button role="tab" class="tab{on}" data-tab="{k}" aria-selected="{"true" if i == 0 else "false"}">{n}</button>'
        extra = ""
        if k == "steaks":
            _, an, asub, al = [x for x in FOOD if x[0] == "additions"][0]
            extra = (f'<h4 class="sub-h">Additions <small>Make it yours</small></h4><ul class="chips">'
                     + "".join(f'<li><b>{p}</b> {escape(nm)}</li>' for p, nm, _ in al) + "</ul>")
        tab_panels += (f'<div role="tabpanel" class="panel{on}" id="p-{k}"><p class="panel-sub">{s}</p>'
                       f'<ul class="menu-list">{items(l)}</ul>{extra}</div>')
        tab_imgs += f'<img class="tab-img{on}" data-for="{k}" src="images/{img}.webp" alt="" loading="lazy">'

    cocktails = DRINKS[0][3]
    draft = DRINKS[1][3]
    reds = [x for x in DRINKS if x[0] == "red"][0][3][:5]
    whites = [x for x in DRINKS if x[0] == "white"][0][3][:5]

    def mini(lst):
        return "".join(item(i) for i in lst)

    return head("Cyrus Steakhouse & Bar | Tulsa, Oklahoma",
                "Exceptional food and drink, excellent service, casually elegant. Premium aged steaks, craft cocktails and local favorites in Tulsa, OK.",
                "home") + header("Home") + f"""
<main>
<!-- HERO -->
<section class="hero" id="home-section">
  <div class="hero-bg"></div><div class="hero-shade"></div>
  <span class="ember e1"></span><span class="ember e2"></span><span class="ember e3"></span><span class="ember e4"></span><span class="ember e5"></span>
  <div class="wrap hero-in">
    <img class="hero-logo" src="images/logo.webp" alt="Cyrus Steakhouse Tulsa" width="260" height="134" fetchpriority="high">
    <p class="hero-kicker"><span></span>Steakhouse &amp; Bar · Tulsa, Oklahoma<span></span></p>
    <h1 class="hero-title"><span class="line"><em>unique</em> culinary</span><span class="line">experience</span></h1>
    <p class="hero-tag">Locally Sourced <b>×</b> Crafted with Love</p>
    <p class="hero-copy">Exceptional food and drink, excellent service, all in a casually elegant setting. Your culinary adventure awaits — from an intimate dinner for two to a special celebration for a group.</p>
    <div class="hero-btns"><a class="btn" href="{OPENTABLE}" target="_blank" rel="noopener">Reserve a Table</a><a class="btn btn-ghost" href="food.html">View Our Menu</a></div>
  </div>
  <a class="scroll-cue" href="#restaurant-section" aria-label="Scroll down"><span></span></a>
</section>
<div class="marquee" aria-hidden="true"><div class="marquee-track">{marquee_txt}</div></div>

<!-- RESTAURANT -->
<section class="sec light pattern-diamond" id="restaurant-section">
    <div class="wrap about">
    <div class="about-media">
      <div class="frame f1 reveal-img"><img src="images/dining-fireplace.webp" alt="Cyrus dining room with fireplace" width="750" height="500" loading="lazy" data-speed="-0.04"></div>
      <div class="frame f2 reveal-img" data-delay="200"><img src="images/farm-chicken.webp" alt="Farm chicken with mushrooms and warm potato salad" width="750" height="1125" loading="lazy"></div>
      <div class="badge-spin" aria-hidden="true"><svg viewBox="0 0 120 120"><defs><path id="c" d="M60,60 m-44,0 a44,44 0 1,1 88,0 a44,44 0 1,1 -88,0"/></defs><text><textPath href="#c">Locally Sourced · Crafted with Love · </textPath></text></svg><b>✦</b></div>
    </div>
    <div class="about-text">
      <div class="sec-head reveal"><span class="eyebrow">The Restaurant</span><h2>A Tulsa-centric food experience</h2><span class="orn"><i></i></span></div>
      <p class="lead reveal">Exceptional food and drink — excellent service, all in a casually elegant setting. Your culinary adventure awaits!</p>
      <p class="reveal">From an intimate dinner for 2 or a special celebration for a group, you can enjoy a Tulsa-centric food experience that embraces the spirit of the “Mother Road”.</p>
      <p class="reveal">Our carefully curated menu features the finest premium beef, aged and prepared to maximize flavor and tenderness. Choose the way we prepare your steak…perhaps with a savory Garlic Horseradish Crust or a rich, elegant Truffle Butter. We offer 9 delicious, imaginative preparation additions, including Oscar, Lobster and a Bacon Peppercorn Crust. The possibilities are endless!</p>
      <p class="reveal">While our steaks are the centerpiece of the menu, you will also find outstanding alternate options, including local favorites such as Farm Chicken, Braised Short Rib and Cheshire Pork Chop. Add a selection or two from our family style sides to enhance your meal. Choose farm-fresh vegetables from the local area, prepared specifically to enhance our steaks, a 1lb Baked Potato or a creamy smoked Gouda Mac &amp; Cheese. Order a few and be prepared to share!</p>
      <p class="reveal">An exceptional meal includes your favorite libation, and we offer a variety of classic cocktails made with premium spirits, a large selection of craft and local beers, as well as a variety of unique, interesting wines.</p>
    </div>
  </div>
  <div class="wrap info-cards">
    <div class="info reveal"><span class="ico">{IC['phone']}</span><h4>Phone</h4>{PHONES}</div>
    <div class="info reveal" data-delay="120"><span class="ico">{IC['pin']}</span><h4>Location</h4><p>{ADDR1}, {ADDR2}</p><a class="text-link" href="{DIRECTIONS}" target="_blank" rel="noopener">Directions {IC['arrow']}</a></div>
    <div class="info reveal" data-delay="240"><span class="ico">{IC['clock']}</span><h4>Hours</h4><ul><li><span>Restaurant</span> 5p–10p</li><li><span>Room Service</span> 5p–11p</li><li><span>Bar</span> 5p–11p</li></ul></div>
  </div>
</section>

<!-- SLIDER -->
<section class="sec dark slider-sec" id="slider-section">
  <div class="wrap">{section_head("Inside Cyrus", "Taste the <em>atmosphere</em>", light=True)}</div>
  <div class="vslider" id="vslider" aria-roledescription="carousel" aria-label="Photo slider">
    <div class="vtrack">{slides}</div>
    <div class="vctrl wrap">
      <button class="vbtn" id="vprev" aria-label="Previous slide">{IC['arrow']}</button>
      <div class="vmeta"><span id="vcur">01</span><div class="vbar"><i id="vprog"></i></div><span id="vtot">{len(SLIDES):02d}</span></div>
      <button class="vbtn" id="vnext" aria-label="Next slide">{IC['arrow']}</button>
    </div>
  </div>
</section>

<!-- MENU -->
<section class="sec light" id="menu-section">
  {deco(("steak","right:-40px;top:60px;--r:-10deg"),("fork","left:-10px;bottom:60px;--r:14deg"))}
  <div class="wrap">{section_head("The Menu", "From the <em>kitchen</em>")}
    <div class="menu-grid">
      <div class="menu-media reveal"><div class="mm-frame">{tab_imgs}</div></div>
      <div class="menu-body">
        <div class="tabs reveal" role="tablist">{tab_btns}</div>
        <div class="panels">{tab_panels}</div>
        <div class="menu-actions reveal"><a class="btn btn-dark" href="food.html">View Food Menu {IC['arrow']}</a><a class="btn btn-ghost-dark" href="drinks.html">Drinks Menu</a></div>
      </div>
    </div>
  </div>
</section>

<!-- DRINKS -->
<section class="sec dark pattern-plate drinks" id="drinks-section">
  <div class="drinks-bg" data-speed="0.15" style="--bg:url(../images/bar.webp)"></div>
  <div class="wrap">{section_head("Drinks", "Raise a <em>glass</em>", light=True)}
    <div class="drinks-grid">
      <div class="dcol"><h3 class="col-h">Cocktails</h3><ul class="menu-list dark-list">{mini(cocktails)}</ul></div>
      <div class="dcol"><h3 class="col-h">Draft</h3><ul class="menu-list dark-list">{mini(draft)}</ul>
        <h3 class="col-h mt">Wine <small>Glass / Bottle</small></h3><ul class="menu-list dark-list">{mini(whites[:3] + reds[:3])}</ul></div>
    </div>
    <div class="center reveal"><a class="btn" href="drinks.html">Full Drinks Menu {IC['arrow']}</a></div>
  </div>
</section>

<!-- RESERVATIONS -->
<section class="reserve" id="reservations-section">
  <div class="reserve-bg" data-speed="0.2" style="--bg:url(../images/private-dining.webp)"></div><div class="reserve-shade"></div>
  <div class="wrap reserve-in">
    <div class="reserve-card reveal">
      <span class="eyebrow">Powered by OpenTable</span>
      <h2>Make a Reservation</h2><span class="orn"><i></i></span>
      <a class="btn btn-lg" href="{OPENTABLE}" target="_blank" rel="noopener">Find a Table</a>
      <p>Call <a href="{TEL_EXT}">{PHONE_EXT}</a> from 5p – 10p daily, or book online with OpenTable.</p>
      <p class="req">Reservations required for parties of 6 or more.</p>
    </div>
  </div>
</section>
</main>
""" + footer()


# ───────────────────────── MENU PAGES (food / drinks) ─────────────────────────
def menu_pages(kind):
    drink = kind == "drinks"
    cats = DRINKS if drink else FOOD

    def block(cat):
        k, n, sub, l = cat
        ul = f'<ul class="menu-list{" dark-list" if drink else ""} cols">{items(l)}</ul>'
        return (f'<section class="mcat" id="{k}"><div class="mcat-head reveal"><h2>{n}</h2>'
                f'{f"<span>{sub}</span>" if sub else ""}</div>{ul}</section>')

    switch = (f'<a class="sw{"" if drink else " on"}" href="food.html">{icon_svg("steak")}Food</a>'
              f'<a class="sw{" on" if drink else ""}" href="drinks.html">{icon_svg("martini")}Drinks</a><span class="sep"></span>')
    chips = switch + "".join(f'<a href="#{k}" data-spy="{k}">{n}</a>' for k, n, *_ in cats)
    if drink:
        title, desc = "Drinks Menu | Cyrus Steakhouse & Bar, Tulsa", "Cocktails, draft and bottled beer, and wine at Cyrus Steakhouse & Bar in Tulsa."
        hero = page_hero("Drinks Menu", "Drinks <em>Menu</em>", "bar", "Classic cocktails, craft &amp; local beer, unique wines")
        deco_html = deco(("bottle", "left:-20px;top:80px;--r:-8deg"), ("wine", "right:-10px;top:30%;--r:10deg"),
                         )
        body = (f'<section class="sec dark menu-page">{deco_html}<div class="wrap narrow">'
                f'<div class="group-title on-dark reveal"><span>Drinks</span></div>{"".join(block(c) for c in cats)}</div></section>')
    else:
        title, desc = "Food Menu | Cyrus Steakhouse & Bar, Tulsa", "Firsts, soups & greens, steaks, entrées and sides at Cyrus Steakhouse & Bar in Tulsa."
        hero = page_hero("Food Menu", "Food <em>Menu</em>", "hangar-steak", "Premium aged beef, local favorites &amp; family style sides")
        deco_html = deco(("steak", "right:-40px;top:90px;--r:-10deg"), ("fork", "left:-10px;top:40%;--r:14deg"),
                         )
        body = (f'<section class="sec light menu-page">{deco_html}<div class="wrap narrow">'
                f'<div class="group-title reveal"><span>Food</span></div>{"".join(block(c) for c in cats)}'
                f'<p class="note reveal">{NOTE}</p></div></section>')
    return head(title, desc, "subpage") + header("Menu") + hero + f"""
<div class="chipbar" id="chipbar"><div class="wrap"><div class="chips-scroll">{chips}</div></div></div>
<main>
{body}
<section class="cta-strip"><div class="wrap"><h3>Hungry yet?</h3><a class="btn btn-dark" href="{OPENTABLE}" target="_blank" rel="noopener">Reserve a Table</a><span>or call <a href="{TEL_EXT}">{PHONE_EXT}</a></span></div></section>
</main>
""" + footer()


# ───────────────────────── GALLERY ─────────────────────────
def gallery_page():
    figs = ""
    for i, (f, alt, cat, w, h) in enumerate(GALLERY):
        figs += (f'<a class="g-item reveal" href="images/{f}.webp" data-cat="{cat}" data-alt="{escape(alt)}">'
                 f'<img src="images/{f}.webp" alt="{escape(alt)}" width="{w}" height="{h}" loading="lazy">'
                 f'<span class="g-cap"><i>+</i>{escape(alt)}</span></a>')
    return head("Gallery | Cyrus Steakhouse & Bar, Tulsa",
                "Photos of the dining room, bar, lounge, chef and the food at Cyrus Steakhouse & Bar in Tulsa.",
                "subpage") + header("Gallery") + page_hero("Gallery", "Our <em>Gallery</em>", "bar",
                "A look at the room, the plates &amp; the people") + f"""
<main>
<section class="sec light">
  <div class="wrap">
    <div class="filters reveal" role="tablist"><button class="fbtn is-active" data-f="all">All</button><button class="fbtn" data-f="interiors">Interiors</button><button class="fbtn" data-f="food">Food</button><button class="fbtn" data-f="team">Chef</button></div>
    <div class="masonry" id="masonry">{figs}</div>
  </div>
</section>
</main>
<div class="lightbox" id="lb" role="dialog" aria-modal="true" aria-label="Image viewer" hidden>
  <button class="lb-x" id="lbx" aria-label="Close">×</button>
  <button class="lb-n lb-prev" id="lbp" aria-label="Previous">{IC['arrow']}</button>
  <figure><img id="lbi" alt=""><figcaption id="lbc"></figcaption></figure>
  <button class="lb-n lb-next" id="lbn" aria-label="Next">{IC['arrow']}</button>
</div>
""" + footer()


# ───────────────────────── CONTACT ─────────────────────────
def contact_page():
    return head("Contact Us | Cyrus Steakhouse & Bar, Tulsa",
                "Contact Cyrus Steakhouse & Bar, 3332 South 79th East Avenue, Tulsa, OK 74145. Call (918) 622-4000 Ext. 7143.",
                "subpage") + header("Contact Us") + page_hero("Contact Us", "Get in <em>Touch</em>", "lounge",
                "We’d love to hear from you") + f"""
<main>
<section class="sec light">
  <div class="wrap contact-grid">
    <div class="contact-info">
      <div class="sec-head reveal"><span class="eyebrow">Our Location</span><h2>Come <em>visit</em> us</h2><span class="orn"><i></i></span></div>
      <address class="loc reveal">{ADDR1}<br>{ADDR2}<br>United States</address>
      <div class="info reveal"><span class="ico">{IC['phone']}</span><h4>Phone</h4>{PHONES}</div>
      <div class="info reveal"><span class="ico">{IC['clock']}</span><h4>Hours</h4><ul><li><span>Restaurant</span> 5p–10p</li><li><span>Room Service</span> 5p–11p</li><li><span>Bar</span> 5p–11p</li></ul></div>
      <a class="btn btn-dark reveal" href="{DIRECTIONS}" target="_blank" rel="noopener">Get Directions {IC['arrow']}</a>
    </div>
    <div class="form-card reveal">
      <h3>Contact Us</h3>
      <p>Send us a message and we’ll get back to you as soon as possible. You can also reach us by phone at {PHONE_EXT}. Looking forward to hearing from you.</p>
      <form id="cform" novalidate>
        <fieldset><legend>Name <b>*</b></legend>
          <div class="row2"><div class="field"><input id="fn" name="first" type="text" placeholder=" " autocomplete="given-name" required><label for="fn">First Name</label><em></em></div>
          <div class="field"><input id="ln" name="last" type="text" placeholder=" " autocomplete="family-name" required><label for="ln">Last Name</label><em></em></div></div></fieldset>
        <div class="field"><input id="em" name="email" type="email" placeholder=" " autocomplete="email" required><label for="em">Email Address *</label><em></em></div>
        <div class="field"><input id="sb" name="subject" type="text" placeholder=" " required><label for="sb">Subject *</label><em></em></div>
        <div class="field"><textarea id="ms" name="message" rows="5" placeholder=" " required></textarea><label for="ms">Message *</label><em></em></div>
        <button class="btn btn-lg" type="submit"><span>Send Message</span></button>
        <p class="form-status" id="fstatus" role="status" aria-live="polite"></p>
      </form>
    </div>
  </div>
</section>
<section class="map-sec"><iframe title="Map to Cyrus Steakhouse &amp; Bar" src="{MAP}" loading="lazy" referrerpolicy="no-referrer-when-downgrade" allowfullscreen></iframe><a class="btn map-link" href="https://www.google.com/maps?q=3332+South+79th+East+Avenue+Tulsa,+OK,+74145" target="_blank" rel="noopener">Open in Google Maps</a></section>
</main>
""" + footer()


def write(name, html):
    with open(os.path.join(ROOT, name), "w", encoding="utf-8") as f:
        f.write(html)
    print("wrote", name, len(html) // 1024, "KB")


if __name__ == "__main__":
    write("index.html", home())
    write("food.html", menu_pages("food"))
    write("drinks.html", menu_pages("drinks"))
    write("gallery.html", gallery_page())
    write("contact.html", contact_page())
