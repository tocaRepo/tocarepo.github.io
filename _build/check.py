"""Offline release checks. No store requests."""

import json
from html.parser import HTMLParser
from urllib.parse import urljoin, urlsplit
from xml.etree import ElementTree
from build import ROOT, BASE, LISTED, FEATURED, APPS, GENRE_PATH, play


class Page(HTMLParser):
    def __init__(self, source):
        super().__init__()
        self.elements = []
        self.feed(source)

    def handle_starttag(self, tag, attrs):
        self.elements.append((tag, dict(attrs)))

    def values(self, tag, key, **criteria):
        return [
            attrs.get(key)
            for t, attrs in self.elements
            if t == tag and all(attrs.get(k) == v for k, v in criteria.items())
        ]


def check():
    urls = [
        e.text for e in ElementTree.parse(ROOT / "sitemap.xml").iterfind(".//{*}loc")
    ]
    expected = ["/"] + list(GENRE_PATH.values()) + ["/" + k + "/" for k in APPS]
    assert sorted(urls) == sorted(BASE + path for path in expected)
    assert BASE + "/sitemap.xml" in (ROOT / "robots.txt").read_text()
    descriptions = set()
    for url in urls + [BASE + "/404.html"]:
        path = urlsplit(url).path
        file = ROOT / path.lstrip("/")
        source = (file / "index.html" if file.is_dir() else file).read_text()
        page = Page(source)
        canonical = page.values("link", "href", rel="canonical")
        assert canonical == ([url] if url in urls else []), url
        assert page.values("meta", "content", property="og:url") == [url]
        assert len(page.values("h1", "id")) == 1
        (desc,) = page.values("meta", "content", name="description")
        assert desc and desc not in descriptions
        descriptions.add(desc)
        graph = json.loads(
            source.split('type="application/ld+json">')[1].split("</script>")[0]
        )["@graph"]
        refs = page.values("a", "href")
        for tag, attrs in page.elements:
            if tag == "img":
                assert (
                    all(k in attrs for k in ["width", "height", "alt"])
                    or "src" not in attrs
                )
            if attrs.get("property") == "og:image":
                refs.append(attrs["content"])
            if tag in ["script", "img", "link"] and ("src" in attrs or "href" in attrs):
                refs.append(attrs.get("src", attrs.get("href")))
        for ref in refs:
            dest = urlsplit(urljoin(url, ref))
            if dest.hostname != urlsplit(BASE).hostname:
                continue
            target = ROOT / dest.path.lstrip("/")
            if target.is_dir():
                target = target / "index.html"
            assert target.is_file(), (url, ref)
            if dest.fragment:
                assert 'id="' + dest.fragment + '"' in target.read_text(), (url, ref)
        stores = [r for r in refs if r.startswith("https://play.google.com")]
        if path == "/":
            assert [play(APPS[k]) for k in LISTED] == stores
            assert [e["url"] for e in graph[-1]["itemListElement"]] == [
                BASE + "/" + k + "/" for k in LISTED
            ]
            assert [k for k in LISTED if "/" + k + "/" not in refs] == []
            assert all("/" + k + "/" in refs for k in FEATURED)
        if path.strip("/") in APPS:
            app = APPS[path.strip("/")]
            assert stores == ([play(app)] if app["package"] else [])
            assert "screenshot" not in source.lower(), path
            assert 'class="shots"' not in source, path
            assert 'id="guide"' in source, path
    print(
        "Verified",
        len(urls),
        "sitemap entries, 404, metadata, internal targets and",
        len(LISTED),
        "store destinations.",
    )


if __name__ == "__main__":
    check()
