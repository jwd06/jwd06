"""Writes the project cards in cards/. Edit PROJECTS and run again to update them."""
import textwrap
from pathlib import Path
from xml.sax.saxutils import escape

# repo, language, language colour, description (newest first)
PROJECTS = [
    ("ai_scouting", "Jupyter Notebook", "#DA5B0B",
     "Premier League scouting system, in progress, that will shortlist transfer targets using scores calculated from player data."),
    ("Breast-Cancer-Analyzing-prediction", "Jupyter Notebook", "#DA5B0B",
     "XGBoost model that flags higher-risk breast cancer patients, with SHAP explaining each prediction."),
    ("HuskyHac", "TypeScript", "#3178c6",
     "Gamified language learning, built with a team: talk your way through an airport, taxi and cafe with AI characters."),
    ("Phalanx", "JavaScript", "#f1e05a",
     "BMR and calorie calculator with a workout split builder that exports to your calendar."),
]

# same fonts as the contribution map
MONO = "ui-monospace,SFMono-Regular,'SF Mono',Menlo,Consolas,monospace"

# background, border, title, body text: the map's cream design, which GitSkins uses in both light and dark mode
BACKGROUND, BORDER, TITLE, BODY = "#f6f0e1", "#d9cfb8", "#1f2a44", "#5a6478"


def card(repo, language, colour, description):
    size = 17 if len(repo) <= 30 else 15
    lines = "".join(f'<text x="22" y="{66 + i * 20}" font-size="12.5" fill="{BODY}">{escape(line)}</text>'
                    for i, line in enumerate(textwrap.wrap(description, 46)))
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="420" height="160" viewBox="0 0 420 160" font-family="{MONO}">
<rect x=".5" y=".5" width="419" height="159" rx="10" fill="{BACKGROUND}" stroke="{BORDER}"/>
<text x="22" y="36" font-size="{size}" font-weight="700" fill="{TITLE}">{escape(repo)}</text>
{lines}
<circle cx="28" cy="137" r="6" fill="{colour}"/>
<text x="42" y="141" font-size="11.5" letter-spacing=".1em" fill="{BODY}">{language.upper()}</text>
</svg>
'''


if __name__ == "__main__":
    out = Path(__file__).parent / "cards"
    out.mkdir(exist_ok=True)
    for repo, *rest in PROJECTS:
        (out / f"{repo}.svg").write_text(card(repo, *rest), encoding="utf-8")
