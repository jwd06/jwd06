tech_stack = ["python", "java", "clojure", "C", "JavaScript", "TypeScript", "HTML", "CSS", "SQL", "React", "React Native", "Expo", "Node.js", "Express.js",
              "Tailwind CSS", "Three.js", "Git", "Supabase", "Figma", "GitHub Actions", "Redis",
              "Sentry", "ESLint", "EAS Build", "Xcode", "App Store Connect", "pandas", "numpy", "scikit-learn",
              "XGBoost", "SHAP", "pytest", "Expo Router", "OpenAI API", "Google Gemini API",
              "REST APIs", "vercel", "cloudflare", "jupyter"]

import base64
from pathlib import Path
from xml.sax.saxutils import escape

HERE = Path(__file__).parent
ROW = 3180                       # width of one copy of the row, and the scroll distance
PITCH = ROW / len(tech_stack)    # horizontal space per tile
TILE, ICON, VIEW, HEIGHT, SECONDS = 64, 40, 850, 100, 50

# Names whose icon file isn't just the lowercased name with dashes
FILES = {"Node.js": "nodejs", "Express.js": "express", "Tailwind CSS": "tailwindcss",
         "Three.js": "threejs", "OpenAI API": "openai", "Google Gemini API": "google-gemini",
         "REST APIs": "rest-api"}


def data_uri(name):
    stem = FILES.get(name, name.lower().replace(" ", "-"))
    path = next(p for p in (HERE / "icons" / f"{stem}.svg", HERE / "icons" / f"{stem}.png") if p.exists())
    mime = "image/svg+xml" if path.suffix == ".svg" else "image/png"
    return f"data:{mime};base64,{base64.b64encode(path.read_bytes()).decode()}"


def label_lines(name, limit=13):
    lines = []
    for word in name.split():
        if lines and len(lines[-1]) + 1 + len(word) <= limit:
            lines[-1] += " " + word
        else:
            lines.append(word)
    return lines


def tile(i, name):
    mid = PITCH / 2
    width = 56 if name == "XGBoost" else ICON    # wide wordmark
    text = "".join(f'<text x="{mid:.2f}" y="{80 + n * 12}">{escape(line)}</text>'
                   for n, line in enumerate(label_lines(name)))
    return (f'<g transform="translate({i * PITCH:.3f} 0)">'
            f'<rect x="{mid - TILE / 2:.2f}" y="2" width="{TILE}" height="{TILE}" rx="14" fill="#fff" stroke="#d0d7de"/>'
            f'<image x="{mid - width / 2:.2f}" y="{2 + (TILE - ICON) / 2}" width="{width}" height="{ICON}" href="{data_uri(name)}"/>'
            f'{text}</g>')


def build():
    tiles = "".join(tile(i, name) for i, name in enumerate(tech_stack))
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{VIEW}" height="{HEIGHT}" viewBox="0 0 {VIEW} {HEIGHT}" role="img" aria-label="Tech stack: {escape(", ".join(tech_stack))}">
<style>
.track {{ animation: scroll {SECONDS}s linear infinite; }}
@keyframes scroll {{ to {{ transform: translateX(-{ROW}px); }} }}
text {{ font: 11px -apple-system, "Segoe UI", Helvetica, Arial, sans-serif; fill: #7d8590; text-anchor: middle; }}
</style>
<defs>
<linearGradient id="fade"><stop offset="0" stop-color="#000"/><stop offset=".08" stop-color="#fff"/><stop offset=".92" stop-color="#fff"/><stop offset="1" stop-color="#000"/></linearGradient>
<mask id="edges"><rect width="{VIEW}" height="{HEIGHT}" fill="url(#fade)"/></mask>
</defs>
<g mask="url(#edges)"><g class="track">
<g id="row">{tiles}</g>
<use href="#row" x="{ROW}"/>
</g></g>
</svg>
'''


if __name__ == "__main__":
    (HERE / "tech_stack.svg").write_text(build(), encoding="utf-8")
