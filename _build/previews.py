"""Build lightweight image variants with ImageMagick from the full-size WebP files."""

from subprocess import run
from build import ROOT, APPS

media = ROOT / "assets/media"
for key in APPS:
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
