#!/usr/bin/env python3
"""Build the hand-drawn SVG pieces for the realximanta profile README.

Standard library only. Fonts are pre-subset WOFF2 files kept in assets/fonts,
so the generated SVGs are fully self-contained.

    python3 scripts/build_profile.py            # rebuild art from data/ledger.json
    python3 scripts/build_profile.py --sync     # refresh counts, feed and art from GitHub

The GitHub API calls use GITHUB_TOKEN when available (the Actions workflow
supplies it); without it they fall back to the public, rate-limited API.
"""
from __future__ import annotations

import base64
import json
import math
import os
import re
import sys
from datetime import datetime, timezone
from pathlib import Path
from urllib.error import HTTPError
from urllib.request import Request, urlopen
from urllib.parse import quote
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "assets"
FONTS = ASSETS / "fonts"
LEDGER = ROOT / "data" / "ledger.json"
README = ROOT / "README.md"
OWNER = "realximanta"

# Counted locally on 17 December 2026 from cloned, non-fork repositories.
LOC = 69261
LOC_REPOS = 32

DEFAULT_FACTS = {
    "repos": 35,
    "android": 13,
    "shipping": 16,
    "stable": 89,
    "prereleases": 3,
    "releases": 92,
    "loc": LOC,
    "loc_repos": LOC_REPOS,
    "date": "17 DEC 2026",
}

PAL = {
    "light": {
        "bg1": "#F5EFE3", "bg2": "#EEE6D5", "ink": "#17261D", "sub": "#4C5D51",
        "accent": "#BF4327", "gold": "#9A7A35", "rule": "#CDBFA5",
        "ring": "#A59474", "dot": "#17261D",
    },
    "dark": {
        "bg1": "#0F1A15", "bg2": "#0A120E", "ink": "#F2EBDC", "sub": "#A7B5A9",
        "accent": "#EF8A66", "gold": "#D2AB68", "rule": "#33463B",
        "ring": "#4C6454", "dot": "#F2EBDC",
    },
}

# --------------------------------------------------------------------------- #
# Fonts
# --------------------------------------------------------------------------- #

FONT_FACES = [
    ("Instrument Serif", "InstrumentSerif-Regular.woff2", 400, "normal"),
    ("Instrument Serif", "InstrumentSerif-Italic.woff2", 400, "italic"),
    ("IBM Plex Mono", "IBMPlexMono-Medium.woff2", 500, "normal"),
    ("IBM Plex Mono", "IBMPlexMono-SemiBold.woff2", 600, "normal"),
    ("Instrument Sans", "InstrumentSans-Medium.woff2", 500, "normal"),
    ("Instrument Sans", "InstrumentSans-SemiBold.woff2", 600, "normal"),
]


def font_css() -> str:
    if not all((FONTS / filename).is_file() for _, filename, _, _ in FONT_FACES):
        existing = ASSETS / "cover-light.svg"
        if existing.exists():
            match = re.search(r"<style>.*?</style>", existing.read_text(encoding="utf-8"), re.S)
            if match:
                return match.group(0)
        raise FileNotFoundError("Keep the original cover-light.svg or original assets/fonts directory")
    rules = []
    for family, filename, weight, style in FONT_FACES:
        data = base64.b64encode((FONTS / filename).read_bytes()).decode("ascii")
        rules.append(
            "@font-face{font-family:'%s';font-style:%s;font-weight:%d;"
            "src:url(data:font/woff2;base64,%s) format('woff2');}"
            % (family, style, weight, data)
        )
    return "<style>" + "".join(rules) + "</style>"


def esc(value: str) -> str:
    return escape(str(value), {'"': "&quot;", "'": "&apos;"})


def svg_open(w: int, h: int, label: str) -> str:
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d" '
        'role="img" aria-label="%s">' % (w, h, w, h, esc(label))
    )


def paper_defs(p: dict, w: int, h: int) -> str:
    return (
        '<defs><linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">'
        '<stop stop-color="%s"/><stop offset="1" stop-color="%s"/></linearGradient>'
        '<radialGradient id="fade"><stop stop-color="%s" stop-opacity=".16"/>'
        '<stop offset="1" stop-color="%s" stop-opacity="0"/></radialGradient>'
        '<pattern id="dots" width="23" height="23" patternUnits="userSpaceOnUse">'
        '<circle cx="1.1" cy="1.1" r=".85" fill="%s" fill-opacity=".10"/></pattern>'
        '<clipPath id="round"><rect width="%d" height="%d" rx="16"/></clipPath></defs>'
        % (p["bg1"], p["bg2"], p["accent"], p["accent"], p["dot"], w, h)
    )


# --------------------------------------------------------------------------- #
# Cover
# --------------------------------------------------------------------------- #

def ripple(cx: int, cy: int, radii: list[int], p: dict, squish: float = 0.95) -> str:
    """Concentric, slightly irregular contour rings: the ripple of 'made nearby'."""
    parts = []
    for index, base in enumerate(radii):
        points = []
        for degree in range(0, 360, 4):
            theta = math.radians(degree)
            wobble = (
                1
                + 0.040 * math.sin(3 * theta + index * 0.83)
                + 0.022 * math.sin(5 * theta + index * 1.71)
                + 0.010 * math.sin(8 * theta + index * 2.27)
            )
            radius = base * wobble
            points.append((cx + radius * math.cos(theta), cy + radius * math.sin(theta) * squish))
        path = "M" + " L".join("%.1f %.1f" % point for point in points) + " Z"
        if index == 4:
            stroke, width, opacity = p["accent"], 1.7, 0.75
        else:
            stroke, width, opacity = p["ring"], 1.2, max(0.28, 0.70 - index * 0.055)
        parts.append(
            '<path d="%s" fill="none" stroke="%s" stroke-width="%.1f" stroke-opacity="%.2f"/>'
            % (path, stroke, width, opacity)
        )
    parts.append('<circle cx="%d" cy="%d" r="5.5" fill="%s"/>' % (cx, cy, p["accent"]))
    parts.append(
        '<circle cx="%d" cy="%d" r="12" fill="none" stroke="%s" stroke-width="1.3" stroke-opacity=".7"/>'
        % (cx, cy, p["accent"])
    )
    return "".join(parts)


def cover(mode: str, facts: dict) -> str:
    p = PAL[mode]
    width, height = 1280, 620
    cx, cy = 1000, 316
    radii = [30, 52, 78, 108, 142, 178, 214]
    parts = [paper_defs(p, width, height), '<g clip-path="url(#round)">']
    parts.append('<rect width="%d" height="%d" fill="url(#bg)"/>' % (width, height))
    parts.append('<rect width="%d" height="%d" fill="url(#dots)"/>' % (width, height))
    parts.append('<circle cx="%d" cy="%d" r="330" fill="url(#fade)"/>' % (cx, cy))
    parts.append(ripple(cx, cy, radii, p))

    labels = [
        ("for my brother", 52, -38, "start", 10, 5),
        ("for my college", 108, 150, "end", -8, 7),
        ("for my own days", 142, 52, "start", 9, 6),
        ("for anyone", 214, 116, "middle", 0, -3),
    ]
    for text, radius, angle, anchor, dx, dy in labels:
        theta = math.radians(angle)
        x = cx + radius * math.cos(theta) + dx
        y = cy + radius * math.sin(theta) * 0.95 + dy
        parts.append(
            '<text x="%.1f" y="%.1f" font-family="\'Instrument Serif\',Georgia,serif" '
            'font-style="italic" font-size="21" fill="%s" text-anchor="%s" stroke="%s" '
            'stroke-width="5" stroke-linejoin="round" paint-order="stroke" stroke-opacity=".86">%s</text>'
            % (x, y, p["sub"], anchor, p["bg1"], esc(text))
        )

    mono = "font-family=\"'IBM Plex Mono',monospace\""
    sans = "font-family=\"'Instrument Sans',Arial,sans-serif\""
    serif = "font-family=\"'Instrument Serif',Georgia,serif\""

    parts.append('<rect x="64" y="50" width="9" height="9" fill="%s"/>' % p["accent"])
    parts.append(
        '<text x="86" y="61" %s font-weight="600" font-size="15" letter-spacing="3.1" fill="%s">XIMANTA BHUYAN</text>'
        % (mono, p["ink"])
    )
    parts.append(
        '<text x="1216" y="61" %s font-weight="500" font-size="12.5" letter-spacing="1.5" fill="%s" text-anchor="end">KAZIRANGA, ASSAM  ·  26.58°N 93.35°E</text>'
        % (mono, p["sub"])
    )
    parts.append('<path d="M64 83 H1216" stroke="%s" stroke-width="1.3"/>' % p["rule"])
    parts.append(
        '<text x="58" y="226" %s font-size="118" fill="%s">Small software,</text>' % (serif, p["ink"])
    )
    parts.append(
        '<text x="58" y="342" %s font-style="italic" font-size="118" fill="%s">made nearby.</text>'
        % (serif, p["accent"])
    )
    parts.append(
        '<text x="66" y="413" %s font-weight="500" font-size="21" letter-spacing="0.1" fill="%s">Android apps, Go backends, Python bots and developer tools.</text>'
        % (sans, p["ink"])
    )
    parts.append(
        '<text x="66" y="443" %s font-weight="500" font-size="21" letter-spacing="0.1" fill="%s">Built for people I know. Opened for anyone with the same problem.</text>'
        % (sans, p["sub"])
    )
    parts.append('<path d="M64 549 H1216" stroke="%s" stroke-width="1.3"/>' % p["rule"])
    parts.append(
        '<text x="64" y="582" %s font-weight="600" font-size="12.5" letter-spacing="1.9" fill="%s">SINCE MAY 2026  ·  %s PUBLIC REPOSITORIES  ·  %s SHIPPING  ·  %s RELEASES</text>'
        % (mono, p["sub"], facts["repos"], facts["shipping"], facts["releases"])
    )
    parts.append(
        '<text x="1216" y="582" %s font-weight="600" font-size="12.5" letter-spacing="2.0" fill="%s" text-anchor="end">FIELD NOTES / 01</text>'
        % (mono, p["accent"])
    )
    parts.append("</g>")
    parts.append(
        '<rect x="0.75" y="0.75" width="%d" height="%d" rx="16" fill="none" stroke="%s" stroke-width="1.5"/>'
        % (width - 1.5, height - 1.5, p["rule"])
    )
    label = "Small software, made nearby. Ximanta Bhuyan, Kaziranga, Assam."
    return svg_open(width, height, label) + font_css() + "".join(parts) + "</svg>\n"


# --------------------------------------------------------------------------- #
# Ledger
# --------------------------------------------------------------------------- #

def ledger(mode: str, facts: dict) -> str:
    p = PAL[mode]
    width, height = 1280, 258
    items = [
        (str(facts["repos"]), "PUBLIC REPOSITORIES", "non-fork, including this one", True),
        (str(facts["android"]), "ANDROID APPS", "repos with an AndroidManifest", False),
        (str(facts["shipping"]), "REPOSITORIES SHIPPING", "with at least one release", False),
        (str(facts["releases"]), "RELEASES", "published on GitHub", False),
        ("{:,}".format(facts["loc"]), "LINES OF SOURCE", "snapshot: %d repos" % facts["loc_repos"], True),
    ]
    mono = "font-family=\"'IBM Plex Mono',monospace\""
    sans = "font-family=\"'Instrument Sans',Arial,sans-serif\""
    serif = "font-family=\"'Instrument Serif',Georgia,serif\""
    parts = [paper_defs(p, width, height), '<g clip-path="url(#round)">']
    parts.append('<rect width="%d" height="%d" fill="url(#bg)"/>' % (width, height))
    parts.append('<rect width="%d" height="%d" fill="url(#dots)"/>' % (width, height))
    parts.append('<rect x="64" y="36" width="9" height="9" fill="%s"/>' % p["accent"])
    parts.append(
        '<text x="86" y="47" %s font-weight="600" font-size="14" letter-spacing="2.4" fill="%s">THE LEDGER  ·  %s</text>'
        % (mono, p["accent"], esc(facts["date"]))
    )
    parts.append(
        '<text x="1216" y="47" %s font-weight="500" font-size="12" letter-spacing="1.4" fill="%s" text-anchor="end">COUNTED FROM THE PUBLIC REPOSITORIES</text>'
        % (mono, p["sub"])
    )
    parts.append('<path d="M64 68 H1216" stroke="%s" stroke-width="1.3"/>' % p["rule"])
    column = 1152 / 5
    for index, (number, label, sub, accent) in enumerate(items):
        x = 64 + index * column
        if index:
            parts.append('<path d="M%.1f 94 V214" stroke="%s" stroke-width="1.2"/>' % (x - 20, p["rule"]))
        size = 68 if len(number) < 4 else 60
        parts.append(
            '<text x="%.1f" y="156" %s font-size="%d" fill="%s">%s</text>'
            % (x, serif, size, p["accent"] if accent else p["ink"], number)
        )
        parts.append(
            '<text x="%.1f" y="191" %s font-weight="600" font-size="11.5" letter-spacing="1.6" fill="%s">%s</text>'
            % (x, mono, p["ink"], label)
        )
        parts.append(
            '<text x="%.1f" y="213" %s font-weight="500" font-size="15" fill="%s">%s</text>'
            % (x, sans, p["sub"], sub)
        )
    parts.append("</g>")
    parts.append(
        '<rect x="0.75" y="0.75" width="%d" height="%d" rx="16" fill="none" stroke="%s" stroke-width="1.5"/>'
        % (width - 1.5, height - 1.5, p["rule"])
    )
    label = "The ledger: %s public repositories, %s Android apps, %s repositories shipping, %s releases, %s lines of source." % (
        facts["repos"], facts["android"], facts["shipping"], facts["releases"], "{:,}".format(facts["loc"])
    )
    return svg_open(width, height, label) + font_css() + "".join(parts) + "</svg>\n"


def build_art(facts: dict) -> None:
    for mode in PAL:
        (ASSETS / ("cover-%s.svg" % mode)).write_text(cover(mode, facts), encoding="utf-8")
        (ASSETS / ("ledger-%s.svg" % mode)).write_text(ledger(mode, facts), encoding="utf-8")


# --------------------------------------------------------------------------- #
# GitHub sync
# --------------------------------------------------------------------------- #

def api(path: str, token: str | None = None, timeout: int = 30, paginated: bool = False):
    headers = {"Accept": "application/vnd.github+json", "User-Agent": "ximanta-profile-builder"}
    if token:
        headers["Authorization"] = "Bearer " + token
    url = "https://api.github.com" + path
    result = []
    seen = set()
    while url:
        if not url.startswith("https://api.github.com/") or url in seen:
            raise ValueError("Unexpected pagination URL")
        seen.add(url)
        request = Request(url, headers=headers)
        with urlopen(request, timeout=timeout) as response:
            page = json.load(response)
            if not paginated:
                return page
            if not isinstance(page, list):
                raise ValueError("Expected a paginated list")
            result.extend(page)
            match = re.search(r'<([^>]+)>;\s*rel="next"', response.headers.get("Link", ""))
            url = match.group(1) if match else None
    return result


def collect(token: str | None) -> tuple[dict, list[dict]]:
    """Read every public non-fork repository and its releases; return facts and feed."""
    repos = [r for r in api("/users/%s/repos?per_page=100&type=owner" % OWNER, token, paginated=True) if not r["fork"]]
    stable = 0
    prereleases = 0
    shipping = 0
    android = 0
    feed = []

    for repo in repos:
        name = repo["name"]
        releases = api("/repos/%s/%s/releases?per_page=100" % (OWNER, quote(name, safe="")), token, paginated=True)
        releases = [r for r in releases if not r.get("draft")]
        repo_feed = []
        if releases:
            shipping += 1
        for release in releases:
            if release.get("prerelease"):
                prereleases += 1
            else:
                stable += 1
                looks_preview = re.search(
                    r"(^|[._-])(dev|alpha|beta|rc|pre|preview|nightly|test)([._-]?\d|$)", release["tag_name"].lower()
                )
                if release.get("published_at") and release.get("assets") and not looks_preview:
                    repo_feed.append(
                        {
                            "repo": name,
                            "tag": release["tag_name"],
                            "url": release["html_url"],
                            "date": release["published_at"][:10],
                            "published": release["published_at"],
                        }
                    )
        if repo_feed:
            feed.append(max(repo_feed, key=lambda item: item["published"]))

        try:
            tree = api("/repos/%s/%s/git/trees/%s?recursive=1" % (OWNER, quote(name, safe=""), quote(repo["default_branch"], safe="")), token)
            if tree.get("truncated"):
                raise ValueError("Incomplete source tree for " + name)
            if any(entry["path"].endswith("AndroidManifest.xml") for entry in tree.get("tree", [])):
                android += 1
        except HTTPError as error:
            if error.code not in (404, 409):  # empty repositories answer 409
                raise

    now = datetime.now(timezone.utc)
    facts = {
        "repos": len(repos),
        "android": android,
        "shipping": shipping,
        "stable": stable,
        "prereleases": prereleases,
        "releases": stable + prereleases,
        "loc": LOC,
        "loc_repos": LOC_REPOS,
        "date": now.strftime("%d %b %Y").upper(),
    }
    unique = {}
    for item in feed:
        unique.setdefault((item["repo"], item["tag"], item["url"]), item)
    ordered = sorted(unique.values(), key=lambda item: item["published"], reverse=True)
    return facts, ordered


def replace_markers(text: str, facts: dict) -> str:
    for key in ("repos", "android", "shipping", "stable", "prereleases", "releases"):
        text = re.sub(
            r"(<!--N:%s-->).*?(<!--/N-->)" % key,
            lambda match, value=str(facts[key]): match.group(1) + value + match.group(2),
            text,
            flags=re.S,
        )
    return text


def md_label(value: str) -> str:
    return re.sub(r"([\\`*_\[\]<>])", r"\\\1", value)


def render_feed(releases: list[dict], limit: int = 6) -> str:
    lines = []
    for item in releases[:limit]:
        date = datetime.strptime(item["date"], "%Y-%m-%d")
        lines.append(
            "- **[%s · %s](%s)** <sub>%s</sub>"
            % (md_label(item["repo"]), md_label(item["tag"]), item["url"].replace("(", "%28").replace(")", "%29"), date.strftime("%d %b %Y").lstrip("0"))
        )
    return "\n".join(lines) if lines else "- Nothing published yet."


def sync() -> int:
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    try:
        facts, releases = collect(token)
    except Exception as error:  # keep the previous, already-valid data
        print("Sync failed; files left untouched:", type(error).__name__, error, file=sys.stderr)
        return 1

    text = README.read_text(encoding="utf-8")
    text = replace_markers(text, facts)
    start, end = "<!-- SHIPPED:START -->", "<!-- SHIPPED:END -->"
    if start not in text or end not in text:
        raise SystemExit("README is missing the shipped-release markers")
    head, rest = text.split(start, 1)
    _, tail = rest.split(end, 1)
    text = head + start + "\n\n" + render_feed(releases) + "\n\n" + end + tail
    # Prepare all outputs before writing any of them. A failed fetch or render
    # therefore leaves the last known-good snapshot intact.
    generated = {ASSETS / f"cover-{mode}.svg": cover(mode, facts) for mode in PAL}
    generated.update({ASSETS / f"ledger-{mode}.svg": ledger(mode, facts) for mode in PAL})
    generated[LEDGER] = json.dumps(facts, indent=2) + "\n"
    generated[README] = text
    for path, content in generated.items():
        temporary = path.with_suffix(path.suffix + ".tmp")
        temporary.write_text(content, encoding="utf-8")
        temporary.replace(path)
    print("Synced: %d repos, %d Android apps, %d shipping, %d stable releases." % (
        facts["repos"], facts["android"], facts["shipping"], facts["stable"]))
    return 0


def main() -> int:
    if "--sync" in sys.argv:
        return sync()
    facts = json.loads(LEDGER.read_text(encoding="utf-8")) if LEDGER.exists() else dict(DEFAULT_FACTS)
    build_art(facts)
    print("Rebuilt cover and ledger from data/ledger.json (%s)." % facts.get("date", "unknown date"))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
