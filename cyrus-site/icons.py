"""Line-art restaurant/bar icons (24x24 viewBox, stroke only). Used for patterns and section decorations."""
ICONS = {
 "bottle": '<path d="M10 2h4v4c0 1.200 2 2.200 2 4.500V21a1 1 0 01-1 1H9a1 1 0 01-1-1V10.500C8 8.200 10 7.200 10 6z"/><path d="M8 13h8v5H8z"/><path d="M10.500 4h3"/>',
 "wine": '<path d="M7 2h10c.3 6-1.200 9.500-5 9.500S6.700 8 7 2z"/><path d="M12 11.500V20M8 21.500h8M7.300 6h9.400"/>',
 "martini": '<path d="M3 4h18l-9 9z"/><path d="M12 13v8M8 21h8"/><circle cx="15.500" cy="7" r="1.200"/><path d="M15.500 7L18 2.500"/>',
 "beer": '<path d="M5 7h10v14H5z"/><path d="M15 10h2.500a2 2 0 012 2v3a2 2 0 01-2 2H15"/><path d="M5 7c-1-2 1.500-3.500 3-2 1-2 4.500-1.500 4.500 0 1.500-.8 3 .5 2.500 2M9 11v6M12 11v6"/>',
 "fork": '<path d="M7 2v6.500a3 3 0 006 0V2M10 2v20"/>',
 "knife": '<path d="M16 2c-3.500 2-5 6-5 10.500h5z"/><path d="M16 12.500V22"/>',
 "steak": '<path d="M4 12.500C3 8 7 4.500 12 5s9 4 8 8.500-6 6-10 5.500-5-3-6-6.500z"/><circle cx="14" cy="12" r="3"/><path d="M7.500 10c1-1.500 2-2 3.500-2.200"/>',
 "chef": '<path d="M7 15c-3.500 0-4.500-4.500-1.500-6.500C5 5 8.500 3 12 5c3.500-2 7 0 6.500 4 3 2 2 6.500-1.500 6.500z"/><path d="M7 15v6h10v-6M7 18h10"/>',
 "flame": '<path d="M12 2c1 4.500 5.500 6.500 5.500 11.500a5.500 5.500 0 01-11 0c0-2.200 1-3.500 2.200-4.500.2 2 1.200 3 2.300 3C11 8.500 10.800 5.500 12 2z"/>',
 "cleaver": '<path d="M3 7h13l1 2v7H3z"/><path d="M17 11h4.500v2H17"/><circle cx="7" cy="11.500" r="1.200"/>',
 "whisk": '<path d="M12 2c-4 5-4 11 0 15 4-4 4-10 0-15zM12 2c-1.800 5-1.800 10 0 15 1.800-5 1.800-10 0-15z"/><path d="M12 17v5"/>',
 "pepper": '<path d="M8 9h8l-1 12H9z"/><path d="M9 9V6a3 3 0 016 0v3M10.500 13h3M10.500 16h3"/>',
 "tomato": '<circle cx="12" cy="13.500" r="7.500"/><path d="M12 6c-1-2-3-2.500-4.500-2 1.500 1 2 2 2 3M12 6c1-2 3-2.500 4.500-2-1.500 1-2 2-2 3M12 6V3"/>',
}

def svg(name, stroke="currentColor", sw=1.2, cls=""):
    return (f'<svg class="{cls}" viewBox="0 0 24 24" fill="none" stroke="{stroke}" stroke-width="{sw}" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICONS[name]}</svg>')
