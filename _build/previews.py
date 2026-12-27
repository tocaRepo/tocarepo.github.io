"""Build lightweight image variants with ImageMagick from the full-size WebP files."""

from subprocess import run
from build import ROOT, APPS

media = ROOT / "assets/media"
for key, app in APPS.items():
    banner = media / f"{key}.webp"
    if banner.exists():
        run(
            [
                "convert",
                banner,
                "-resize",
                "600x",
                "-quality",
                "87",
                media / f"{key}-card.webp",
            ],
            check=True,
        )
    for i in range(1, len(app["screens"]) + 1):
        run(
            [
                "convert",
                media / f"{key}-{i}.webp",
                "-resize",
                "288x512",
                "-quality",
                "76",
                media / f"{key}-{i}-small.webp",
            ],
            check=True,
        )
