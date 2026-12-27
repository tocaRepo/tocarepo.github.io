"""Generate Open Graph cards from local site art with Python Playwright and Chromium."""

from base64 import b64encode
from playwright.sync_api import sync_playwright
from build import ROOT, APPS, logo, esc
from shutil import which


def data(path, mime="image/webp"):
    return (
        "data:"
        + mime
        + ";base64,"
        + b64encode((ROOT / "assets" / path).read_bytes()).decode()
    )


def make_cards():
    font = data("fonts/jakarta.woff2", "font/woff2")
    with sync_playwright() as tool:
        browser = tool.chromium.launch(executable_path=which("chromium"))
        tab = browser.new_page(viewport={"width": 1200, "height": 630})
        (ROOT / "assets/share").mkdir(exist_ok=True)
        for key in ["studio", *APPS]:
            art = "sky.webp"
            picture = ""
            name = "Indie games.<br>Tiny worlds."
            genre = "GAMES &amp; APPS"
            if key != "studio":
                name = esc(APPS[key]["name"])
                genre = esc(APPS[key]["genre"]).upper()
                picture = f'<img src="{data("icons/"+key+".webp")}">'
            tab.set_content(f"""<style>
            @font-face{{font-family:Jak;src:url({font});font-weight:200 800}}
            body{{background:linear-gradient(90deg,#0b0e1b 1%,#0b0e1bd9 46%,#080e2138),url({data(art)}) center/cover;color:white;font:700 34px Jak;margin:64px}}
            b{{display:flex;align-items:center;gap:8px;letter-spacing:-1px}}b span{{color:#ccd0f3;font-weight:400}}
            div{{position:absolute;top:180px;width:700px;font-weight:800;font-size:{76 if len(name)>27 else 89}px;letter-spacing:-4px;line-height:1.08;text-wrap:balance}}
            img{{position:absolute;right:76px;top:158px;width:312px;border-radius:68px;box-shadow:0 10px 70px #060a19}}
            small{{position:absolute;bottom:64px;font-size:23px;color:#70f4d4;letter-spacing:3px}}
            </style>{logo}<div>{name}</div>{picture}<small>{genre} · ANDROID</small>""")
            tab.evaluate("document.fonts.ready")
            assert tab.locator("div").bounding_box()["height"] < 350, key
            tab.screenshot(path=ROOT / f"assets/share/{key}.jpg", quality=88)
        browser.close()


if __name__ == "__main__":
    make_cards()
