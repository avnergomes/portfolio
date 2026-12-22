"""Copy the featured cards from projects/index.html (all projects) into the home page.

projects/index.html is the one place where cards are edited. Run this after changing it;
_generate_case_studies_2026.py calls it too.
"""
import re
from pathlib import Path

ROOT = Path(__file__).parent
START, END = "<!-- FEATURED:START -->", "<!-- FEATURED:END -->"
FEATURED = (
    "datageo-parana",
    "eudr-deforestation-verification",
    "datageo-comando",
    "carbon-land-assessment",
    "transit-corridor-parcels",
    "landsat-timelapse-parana",
    "lidar-building-heights",
    "serra-do-mar-atlas",
)
CARD = re.compile(r'[ \t]*<article class="project-card"[^>]*data-slug="([^"]+)".*?</article>\r?\n', re.S)


def read(path: Path) -> str:
    return path.read_bytes().decode("utf-8")


def build() -> None:
    cards = {m[1]: m[0] for m in CARD.finditer(read(ROOT / "projects" / "index.html"))}
    missing = [slug for slug in FEATURED if slug not in cards]
    assert not missing, f"featured cards not found: {missing}"
    block = "".join(
        cards[slug].replace('src="../', 'src="').replace('href="', 'href="projects/', 1) for slug in FEATURED
    )
    home = ROOT / "index.html"
    html = read(home)
    pre, rest = html.split(START, 1)
    _, post = rest.split(END, 1)
    home.write_bytes(f"{pre}{START}\r\n{block}                {END}{post}".encode("utf-8"))


if __name__ == "__main__":
    build()
