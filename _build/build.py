"""Render the public static HTML. Run from the checkout with python3 _build/build.py."""

from html import escape as esc
from pathlib import Path
import json
from icons import logo, star, up, right, down, search, google, ico

ROOT = Path(__file__).resolve().parents[1]
BASE = "https://aeoliancodelab.uk"
CONTACT = "mailto:aeoliancodelab@gmail.com"
APPS = json.loads((ROOT / "_build/catalog.json").read_text())
FEATURED = [
    "you-are-the-zombies",
    "zombie-base",
    "illuminati-conspiracy-idle-clicker",
    "72-days",
]
LISTED = [key for key in APPS if APPS[key].get("listed", True)]
GENRES = {
    "idle": (
        "Idle",
        "Idle games",
        "Earn gold on Mars, build a secret society or keep a midnight café running. Choose an idle clicker for Android and decide where to spend your next upgrade.",
    ),
    "tower-defense": (
        "Tower defense",
        "Tower defense games",
        "Defend a gate against zombies or switch sides and command the horde. Explore classic and reverse tower defense games for Android.",
    ),
    "puzzle": (
        "Puzzle",
        "Puzzle games",
        "Sort layers of liquid in Sorty, match colors in Trend Swipe or use each pour to complete a piece of pixel art in Image Color Pouring.",
    ),
    "strategy": (
        "Strategy",
        "Strategy games",
        "Plan the growth of an island city, run a gladiator school or plot your next move on a hexagonal board. Explore strategy games for Android.",
    ),
    "roguelike": (
        "Roguelike",
        "Roguelike games",
        "Choose a deck of cards, an unexpected object or a hero in a scrapyard. Compare three ways to take on a fresh run on Android.",
    ),
    "simulation": (
        "Simulation",
        "Simulation games",
        "Run a shop, scrub a rug clean or build a startup. Discover management games and simulators that put you in charge on Android.",
    ),
    "party": (
        "Party & trivia",
        "Party & trivia games",
        "Host 90-ball bingo on your phone, take on an Italian word quiz or read a riddle aloud and see who gets the answer first.",
    ),
    "arcade": (
        "Action",
        "Action games",
        "Make a quick match, time a jump or fight your way through the wasteland. Find a new Android game for a short burst of action.",
    ),
    "app": (
        "Apps",
        "Android apps",
        "Record a dream, save an Italian joke or find a game to play with your pet. Explore Aeolian codelab’s collection of Android apps.",
    ),
}
GENRE_PATH = {
    k: "/"
    + {"app": "apps", "party": "party-trivia-games", "arcade": "action-games"}.get(
        k, k + "-games"
    )
    + "/"
    for k in GENRES
}
ORG = {
    "@type": "Organization",
    "@id": BASE + "/#studio",
    "name": "Aeolian codelab",
    "url": BASE + "/",
    "logo": BASE + "/assets/mark.svg",
}
PUBLISHER = {"@id": ORG["@id"]}
PAGES = []


def play(app):
    return "https://play.google.com/store/apps/details?id=" + app["package"]


def icon(key):
    return "/assets/icons/" + key + ".webp"


def genre_links():
    return "".join(
        f'<a href="{GENRE_PATH[k]}">{esc(g[1])}</a>' for k, g in GENRES.items()
    )


def nav():
    return f"""<header><div class="wrap">
<a href="/" aria-label="Aeolian codelab home">{logo}</a>
<nav aria-label="Main"><a href="/#games">Games &amp; apps</a>
<details><summary>Genres {ico("M6 9l6 6 6-6",15)}</summary><div class="dropdown">{genre_links()}</div></details>
<a href="/#studio">Studio</a></nav>
<a class="outline" href="{CONTACT}">{ico('M3 5h18v14H3z M3 6l9 7 9-7',17)}Contact</a>
<details class="menu"><summary aria-label="Menu">{ico('M2 6h20M2 12h20M2 18h20',24)}</summary>
<div class="dropdown"><a href="/#games">Games &amp; apps</a>{genre_links()}<a href="/#studio">Studio</a><a href="{CONTACT}">Contact</a></div></details>
</div></header>"""


def foot():
    return f"""<footer><div class="wrap"><a href="/">{logo}</a><span>© 2026 Aeolian codelab</span>
<aside><a href="/#games">All games</a><a href="/#studio">Studio</a><a href="{CONTACT}">Contact {up}</a></aside></div></footer>"""


def crumbs(pairs):
    return {
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": i, "name": name, "item": BASE + path}
            for i, (name, path) in enumerate([("Home", "/")] + pairs, 1)
        ],
    }


def listing(keys):
    return {
        "@type": "ItemList",
        "numberOfItems": len(keys),
        "itemListElement": [
            {
                "@type": "ListItem",
                "position": i,
                "name": APPS[k]["name"],
                "url": BASE + "/" + k + "/",
            }
            for i, k in enumerate(keys, 1)
        ],
    }


def render(path, title, description, body, nodes, game=None):
    preload = ""
    if path == "/":
        preload = """<link rel="preload" as="image" href="/assets/sky-small.webp" media="(max-width:850px)" fetchpriority="high">
<link rel="preload" as="image" href="/assets/sky.webp" media="(min-width:851px)" fetchpriority="high">"""
    elif game and (ROOT / f"assets/media/{game}.webp").is_file():
        preload = f'<link rel="preload" as="image" href="/assets/media/{game}-card.webp" media="(max-width:600px)" fetchpriority="high">'
    url = BASE + path
    title = esc(title + " | Aeolian codelab")
    desc = esc(description)
    share = BASE + "/assets/share/" + (game or "studio") + ".jpg"
    favicon = icon(game) if game else "/assets/mark.svg"
    graph = json.dumps(
        {"@context": "https://schema.org", "@graph": [ORG, *nodes]},
        ensure_ascii=False,
        indent=2,
    ).replace("<", r"\u003c")
    if path == "/404.html":
        canonical = '<meta name="robots" content="noindex">'
        out = ROOT / "404.html"
    else:
        canonical = f'<link rel="canonical" href="{url}">'
        PAGES.append(url)
        out = ROOT / path.strip("/") / "index.html"
    out.parent.mkdir(exist_ok=True)
    out.write_text(f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
{canonical}
<meta property="og:type" content="website">
<meta property="og:site_name" content="Aeolian codelab">
<meta property="og:url" content="{url}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="{share}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{title}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{desc}">
<meta name="twitter:image" content="{share}">
<link rel="icon" href="{favicon}">
<link rel="preload" href="/assets/fonts/jakarta.woff2" as="font" type="font/woff2" crossorigin>
{preload}
<link rel="stylesheet" href="/assets/site.css">
<script defer src="/assets/site.js"></script>
<script type="application/ld+json">{graph}</script>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
{nav()}
<main id="main">{body}</main>
{foot()}
</body>
</html>
""")


def store(key, large=False):
    app = APPS[key]
    if not app["package"]:
        return ""
    name = esc(app["name"])
    label = f"{google}Get it on Google Play {up}" if large else f"{google} Google Play"
    return f'<a class="{"btn" if large else "store"}" href="{play(app)}" aria-label="Get {name} on Google Play" rel="noopener noreferrer" target="_blank">{label}</a>'


def cards(keys, compact=False):
    result = []
    for key in keys:
        app = APPS[key]
        name = esc(app["name"])
        tags = esc(" ".join(app["categories"]))
        extra = (
            ""
            if compact
            else f"""<div class="quick">{store(key)}
<a href="/{key}/documents/privacy.html" aria-label="{name} privacy policy">Privacy</a>
<a href="/{key}/documents/termsandcondition.html" aria-label="{name} terms">Terms</a></div>"""
        )
        result.append(
            f"""<article data-tags="{tags}" data-search="{esc(app['keywords'])}">
<a class="entry" href="/{key}/"><img src="{icon(key)}" width="69" height="69" alt="" loading="lazy">
<span><b>{name}</b><small>{esc(app['genre'])}</small></span>{right}</a>
{extra}</article>"""
        )
    return '<div class="grid games">' + "\n".join(result) + "</div>"


def homepage():
    features = []
    for key in FEATURED:
        app = APPS[key]
        features.append(
            f"""<figure><a href="/{key}/">
<div class="cover"><img src="/assets/media/{key}-card.webp" alt="" width="600" height="293" loading="lazy"></div>
<div class="cap"><h3>{esc(app['name'])}{right}</h3><p>{esc(app['genre'])}</p></div></a></figure>"""
        )
    filters = "".join(
        f'<button type="button" data-filter="{key}" aria-pressed="false">{esc(g[0])}</button>'
        for key, g in GENRES.items()
    )
    body = f"""
<div class="hero"><div class="wrap"><em>{star} INDEPENDENT GAME STUDIO</em>
<h1>Indie games.<br><span>Tiny worlds.</span></h1>
<p>Build a city, solve a puzzle or lead a zombie horde. Explore {len(LISTED)} games and apps for Android.</p>
<a class="btn" href="#games">Browse all games {down}</a></div></div>
<div class="wrap">
<section><div class="row"><h2>Featured games</h2><a href="#games" class="link">View all {right}</a></div>
<div class="grid features">{''.join(features)}</div></section>
<section class="catalog" id="games"><div class="row">
<h2>Games &amp; apps <sup aria-live="polite" id="total">{len(LISTED)}</sup></h2>
<label class="search">{search}<input type="search" aria-label="Search games and apps" placeholder="Search by title or genre"></label></div>
<div class="tabs"><button type="button" data-filter="all" aria-pressed="true">All</button>{filters}</div>
{cards(LISTED)}
<p id="empty" hidden>No matches. <button type="button">Reset filters</button></p>
<div class="more"><button type="button" hidden class="outline">Show more {down}</button></div>
</section>
<section class="studio" id="studio"><div><em>{star} THE STUDIO</em><h2>Aeolian codelab</h2></div>
<div><p>We make independent games and apps for Android. Sometimes you defend the last gate against the undead. Sometimes you lead the horde. Our smaller experiments include Italian word games, a dream journal and even a game for cats.</p>
<a href="{CONTACT}" class="link">Contact the studio {up}</a></div></section>
<section><h2>Explore by genre</h2><div class="genres">{genre_links()}</div></section></div>"""
    render(
        "/",
        "Indie Android Games & Apps",
        "Explore indie Android games and apps from Aeolian codelab. Find tower defense games, idle clickers, roguelikes and color puzzles on Google Play.",
        body,
        [
            {
                "@type": "WebSite",
                "name": "Aeolian codelab",
                "url": BASE + "/",
                "publisher": PUBLISHER,
            },
            listing(LISTED),
        ],
    )


def category(cat):
    _, name, desc = GENRES[cat]
    path = GENRE_PATH[cat]
    keys = [k for k in LISTED if cat in APPS[k]["categories"]]
    body = f"""<div class="wrap"><div class="bread"><a href="/">Home</a> / {esc(name)}</div>
<section class="intro"><em>{star} ANDROID COLLECTION</em><h1>{esc(name)}</h1><p>{esc(desc)}</p></section>
{cards(keys)}<section><h2>Explore by genre</h2><div class="genres">{genre_links()}</div></section></div>"""
    render(
        path,
        name if cat == "app" else name + " for Android",
        desc,
        body,
        [crumbs([(name, path)]), listing(keys)],
    )


def detail(key, app):
    path = "/" + key + "/"
    url = BASE + path
    name = esc(app["name"])
    genre = esc(app["genre"])
    desc = esc(app["description"])
    cat = app["categories"][0]
    category_name = GENRES[cat][1]
    category_url = GENRE_PATH[cat]
    is_app = cat == "app" and key != "paw-sprint-cat-game"
    guide_title = "How to use it" if is_app else "How to play"
    heading = name
    if " " in name:
        head, tail = name.rsplit(" ", 1)
        heading = f"{head} <span>{tail}</span>"
    banner = f"/assets/media/{key}.webp"
    if (ROOT / banner.lstrip("/")).exists():
        art = f'<picture class="poster"><source media="(max-width:600px)" srcset="/assets/media/{key}-card.webp"><img src="{banner}" alt="{name} artwork" width="1024" height="500" fetchpriority="high"></picture>'
    else:
        art = f'<div class="art"><img src="{icon(key)}" alt="{name} icon" width="192" height="192" fetchpriority="high"></div>'
    screenshots = []
    gallery = ""
    for i, alt in enumerate(app["screens"], 1):
        src = f"/assets/media/{key}-{i}.webp"
        screenshots.append(
            f'<a href="{src}"><img src="/assets/media/{key}-{i}-small.webp" alt="{esc(alt)}" loading="lazy" fetchpriority="low" width="288" height="512"></a>'
        )
    if screenshots:
        gallery = f"""<section><div class="row"><h2>{"App" if is_app else "Game"} screenshots</h2>
<span class="muted">{ico('M3 9V3h6m6 0h6v6M3 15v6h6m6 0h6v-6',16)} Tap to enlarge</span></div>
<div class="shots">{''.join(screenshots)}</div>
<dialog aria-label="Screenshot viewer"><form method="dialog"><button aria-label="Close">×</button></form>
<button data-step="-1" aria-label="Previous screenshot">‹</button><img alt="">
<button data-step="1" aria-label="Next screenshot">›</button></dialog></section>"""
    steps = "".join(
        f"<div><em>0{i}</em><h3>{esc(title)}</h3><p>{esc(copy)}</p></div>"
        for i, (title, copy) in enumerate(app["guide"], 1)
    )
    questions = list(app["faq"])
    questions.append(
        (
            f'How can I get support for {app["name"]}?',
            f"Email aeoliancodelab@gmail.com with the title, your Android device model and a description of what happened.",
        )
    )
    faq = "".join(
        f'<details{" open" if not i else ""}><summary>{esc(q)}</summary><p>{esc(a)}</p></details>'
        for i, (q, a) in enumerate(questions)
    )

    def relevance(k):
        tags = APPS[k]["categories"]
        return (cat in tags, len(set(tags) & set(app["categories"])), k in FEATURED)

    related = sorted([k for k in LISTED if k != key], key=relevance, reverse=True)[:3]
    body = f"""<div class="top"><div class="wrap">
<div class="bread"><a href="/#games">Games &amp; apps</a> / <a href="{category_url}">{esc(category_name)}</a> / <b>{name}</b></div>
<div class="pair"><div><em>{star} {genre.upper()} · ANDROID</em><h1>{heading}</h1>
<p>{desc}</p>
<div class="actions">{store(key,True)}<a href="#guide">{guide_title} {down}</a></div>
</div>{art}</div></div></div>
<div class="wrap">{gallery}
<section id="guide" class="learn"><h2>{guide_title}</h2><div class="grid">{steps}</div></section>
<section class="faq"><h2>Common questions</h2><div>{faq}</div></section>
<section><h2>More to explore</h2>{cards(related,True)}
<div class="legal"><a href="documents/privacy.html">Privacy policy {right}</a>
<a href="documents/termsandcondition.html">Terms &amp; conditions {right}</a></div></section></div>"""
    product = {
        "@type": "MobileApplication" if is_app else ["MobileApplication", "VideoGame"],
        "name": app.get("fullName", app["name"]),
        "genre": app["genre"],
        "url": url,
        "description": app["description"],
        "operatingSystem": "Android",
        "image": BASE + icon(key),
        "publisher": PUBLISHER,
        "applicationCategory": "LifestyleApplication" if is_app else "GameApplication",
    }
    if screenshots:
        product["screenshot"] = [
            BASE + f"/assets/media/{key}-{i}.webp"
            for i in range(1, len(screenshots) + 1)
        ]
    if app["package"]:
        product["downloadUrl"] = play(app)
    if "fullName" in app:
        product["alternateName"] = app["name"]
    title = app.get("fullName", app["name"])
    if (
        app["genre"].lower() not in title.lower()
        and len(title) + len(app["genre"]) < 43
    ):
        title += " – " + app["genre"]
    render(
        path,
        title,
        app["description"],
        body,
        [crumbs([(category_name, category_url), (app["name"], path)]), product],
        key,
    )


def build():
    PAGES.clear()
    homepage()
    for cat in GENRES:
        category(cat)
    for key, app in APPS.items():
        detail(key, app)
    render(
        "/404.html",
        "Page not found",
        "Return to the Aeolian codelab catalogue.",
        f'<section class="wrap intro"><em>{star} ERROR 404</em><h1>Page not found</h1><p>Try the catalogue to find your game or app.</p><a class="btn" href="/#games">Browse all games {right}</a></section>',
        [],
    )
    (ROOT / "robots.txt").write_text(
        f"User-agent: *\nAllow: /\n\nSitemap: {BASE}/sitemap.xml\n"
    )
    (ROOT / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "".join(f"  <url><loc>{esc(url)}</loc></url>\n" for url in PAGES)
        + "</urlset>\n"
    )


if __name__ == "__main__":
    build()
