"""Saves a copy of the GitSkins project map with our own heading. Run again to refresh it."""
import urllib.parse
import urllib.request
from pathlib import Path

OLD = "Everything I build, and how it connects"
NEW = "I build things"
AVATAR = "https://avatars.githubusercontent.com/u/268443288?u=3c0bfc465d42341749fda5de89cc6728d624e939&v=4"
# grows the whole web by about 10 px in width and height, around the centre of the map
SCALE = 1.04

# makes the centre picture 10 px wider (68 -> 78), with its pulsing ring
BIGGER = {
    'r="44" fill="none"': 'r="49" fill="none"',
    'r="34"/></clipPath>': 'r="39"/></clipPath>',
    'x="406" y="256" width="68" height="68"': 'x="401" y="251" width="78" height="78"',
}

for mode in ("light", "dark"):
    query = urllib.parse.urlencode({"username": "jwd06", "avatar": AVATAR, "mode": mode, "v": "2026-11-11"})
    request = urllib.request.Request(f"https://www.gitskins.com/api/section/map-graph?{query}",
                                     headers={"User-Agent": "readme-map"})
    with urllib.request.urlopen(request, timeout=30) as response:
        svg = response.read().decode("utf-8")
    for old, new in {OLD: NEW, **BIGGER}.items():
        if old not in svg:
            raise SystemExit(f"{old!r} not found in the {mode} map; nothing written for it")
        svg = svg.replace(old, new)
    start, end = svg.find("<line "), svg.rfind("<text ")  # first line, then the gitskins.com credit
    if not 0 <= start < end:
        raise SystemExit(f"web not found in the {mode} map; nothing written for it")
    group = f'<g transform="translate(440 290) scale({SCALE}) translate(-440 -290)">'
    svg = svg[:start] + group + svg[start:end] + "</g>" + svg[end:]
    Path(__file__).with_name(f"map-{mode}.svg").write_text(svg, encoding="utf-8")
