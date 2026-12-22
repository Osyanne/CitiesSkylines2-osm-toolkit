"""Generador de landing page (visualizer/index.html) desde cities.json + manifests."""
import argparse
import html
import json
from pathlib import Path

from shared.registry import load_cities, load_manifest


MODULE_LABELS = {
    "zoning": "Zoning",
    "vial": "Vial",
    "services": "Servicios",
}

REPO_URL = "https://github.com/Osyanne/CitiesSkylines2-osm-toolkit"
ISSUE_NEW_URL = f"{REPO_URL}/issues/new?template=city-request.yml"
KOFI_URL = "https://ko-fi.com/osyanne"
GITHUB_SPONSORS_URL = "https://github.com/sponsors/Osyanne"
PATREON_URL = "https://www.patreon.com/c/CS2OSMToolkit"

# Vista previa al compartir (Reddit, Discord, X): la raíz y map.html repiten estos valores a mano
SITE_URL = "https://osyanne.github.io/CitiesSkylines2-osm-toolkit/visualizer/"
OG_IMAGE_URL = f"{SITE_URL}assets/og-image.jpg"
SITE_TITLE = "CS2 OSM Toolkit: real-city zoning maps for Cities: Skylines 2"
SITE_DESCRIPTION = (
    "See which Cities: Skylines 2 zone goes on every block of real cities, built from "
    "OpenStreetMap, and export the playable area as a PNG for the Image Overlay mod. "
    "Free, in your browser."
)

# Region display names for pills (slug → label)
REGION_LABELS = {
    "all": "All",
    "north-america": "North America",
    "europe": "Europe",
    "south-america": "South America",
    "asia": "Asia",
    "africa": "Africa",
    "oceania": "Oceania",
    "other": "Other",
}


def _format_count(n: int) -> str:
    """Format feature count humanizado: 12345 → '12.3k', 1500000 → '1.5M'."""
    n = max(0, n)
    if n >= 1_000_000:
        return f"{n/1_000_000:.1f}M"
    if n >= 1_000:
        return f"{n/1_000:.1f}k"
    return str(n)


def country_to_flag(code: str | None) -> str:
    """ISO 3166-1 alpha-2 code → flag emoji via regional indicator chars.

    Returns empty string for falsy or invalid input (graceful fallback for
    cities without a country_code field).
    """
    if not code or len(code) != 2 or not code.isalpha():
        return ""
    return "".join(chr(0x1F1E6 + ord(c.upper()) - ord("A")) for c in code)


COUNTRY_TO_REGION = {
    # North America
    "USA": "north-america",
    "Canada": "north-america",
    "Mexico": "north-america",
    "Dominican Republic": "north-america",
    # Europe
    "Netherlands": "europe",
    "Norway": "europe",
    "Romania": "europe",
    "Germany": "europe",
    "France": "europe",
    "Switzerland": "europe",
    "UK": "europe",
    "United Kingdom": "europe",
    "Spain": "europe",
    "Italy": "europe",
    "Portugal": "europe",
    "Belgium": "europe",
    "Poland": "europe",
    "Russia": "europe",
    "Ukraine": "europe",
    "Slovenia": "europe",
    "Moldova": "europe",
    "Denmark": "europe",
    "Ireland": "europe",
    "Sweden": "europe",
    "Hungary": "europe",
    "Latvia": "europe",
    # South America
    "Brazil": "south-america",
    "Argentina": "south-america",
    "Chile": "south-america",
    "Colombia": "south-america",
    "Paraguay": "south-america",
    # Asia (placeholder for future)
    "Japan": "asia",
    "China": "asia",
    "South Korea": "asia",
    "Malaysia": "asia",
    "Hong Kong": "asia",
    "Indonesia": "asia",
    "India": "asia",
    "Türkiye": "asia",
    "Philippines": "asia",
    "Singapore": "asia",
    "United Arab Emirates": "asia",
    "Israel": "asia",
    "Kyrgyzstan": "asia",
    # Africa
    "Morocco": "africa",
    # Oceania
    "Australia": "oceania",
}


def region_counts(cities: dict) -> dict[str, int]:
    """Count cities per region for filter pills. Always includes 'all' key."""
    counts = {"all": len(cities)}
    for entry in cities.values():
        region = COUNTRY_TO_REGION.get(entry["country"], "other")
        counts[region] = counts.get(region, 0) + 1
    return counts


def _read_version_short(default: str = "v3.4") -> str:
    """Reads major.minor from pyproject.toml. Falls back to default on any error.

    Note: pyproject.toml lives at src/pyproject.toml — `parents[1]` from
    `src/shared/landing.py` resolves to `src/`.
    """
    try:
        import tomllib  # Python 3.11+
        pyproject = Path(__file__).resolve().parents[1] / "pyproject.toml"
        data = tomllib.loads(pyproject.read_text(encoding="utf-8"))
        full = data["project"]["version"]  # e.g. "3.4.0"
        parts = full.split(".")
        return f"v{parts[0]}.{parts[1]}"
    except Exception:
        return default


def build_stats(cities: dict, manifests: dict) -> dict:
    """Compute 4 stats for the hero banner."""
    total_features = 0
    for slug, manifest in manifests.items():
        if not manifest:
            continue
        for mod in manifest.get("modules", {}).values():
            total_features += mod.get("features", 0)
    return {
        "cities_count": len(cities),
        "features_total": _format_count(total_features),
        "countries_count": len(set(c["country"] for c in cities.values())),
        "version": _read_version_short(),
    }


def _card_html(slug: str, entry: dict, manifest: dict | None) -> str:
    """Generate the <a class='card'> for one city."""
    name = html.escape(entry["display_name"])
    country = html.escape(entry["country"])
    country_code = entry.get("country_code", "")
    tagline = html.escape(entry["tagline"])
    nickname = entry.get("nickname", "")
    flag = country_to_flag(country_code)
    region = COUNTRY_TO_REGION.get(entry["country"], "other")

    # Precomputed lowercase search index (avoids client-side toLowerCase per keystroke)
    search_index = html.escape(
        f"{entry['display_name']} {nickname} {entry['country']} {entry['tagline']}".lower()
    )
    # Apodo opcional que eligió quien pidió la ciudad: chico, entre paréntesis
    nick_html = (
        f' <small class="nick">({html.escape(nickname)})</small>' if nickname else ""
    )

    # Module dots — fixed order: zoning, vial, services
    if manifest is None or not manifest.get("modules"):
        mods_html = (
            '<span class="mod off" aria-label="Zoning not available"></span>'
            '<span class="mod off" aria-label="Vial not available"></span>'
            '<span class="mod off" aria-label="Services not available"></span>'
        )
        total = 0
    else:
        present = manifest.get("modules", {})
        labels = {
            "zoning": "Zoning",
            "vial": "Vial",
            "services": "Services",
        }
        dot_pieces = []
        for key in ("zoning", "vial", "services"):
            label = labels[key]
            if key in present:
                dot_pieces.append(
                    f'<span class="mod" aria-label="{label} available"></span>'
                )
            else:
                dot_pieces.append(
                    f'<span class="mod off" aria-label="{label} not available"></span>'
                )
        mods_html = "".join(dot_pieces)
        total = sum(d.get("features", 0) for d in present.values())

    flag_html = f"{flag} " if flag else ""

    return (
        f'<a href="map.html?city={html.escape(slug)}" class="card"'
        f' data-region="{region}"'
        f' data-search="{search_index}">'
        f'<div class="thumb">'
        f'<img loading="lazy" src="assets/thumbnails/{html.escape(slug)}.png"'
        f' alt="Zoning map of {name}">'
        f'</div>'
        f'<div class="body">'
        f'<h4>{name}{nick_html}</h4>'
        f'<div class="loc">{flag_html}{country}</div>'
        f'<div class="tag">{tagline}</div>'
        f'<div class="meta">'
        f'<div class="modules">{mods_html}</div>'
        f'<span class="count">{_format_count(total)}</span>'
        f'</div>'
        f'</div>'
        f'</a>'
    )


def _build_pills_html(cities: dict) -> str:
    """Generate the filter pill buttons. 'all' is always active by default."""
    counts = region_counts(cities)
    # Always include 'all' first
    pills = [("all", counts["all"])]
    # Then any region present (in defined order)
    for slug in ("north-america", "europe", "south-america", "asia", "africa", "oceania", "other"):
        if slug in counts:
            pills.append((slug, counts[slug]))
    pieces = []
    for i, (slug, count) in enumerate(pills):
        active = ' class="active" aria-pressed="true"' if i == 0 else ' aria-pressed="false"'
        label = REGION_LABELS.get(slug, slug.title())
        pieces.append(
            f'<button{active} data-region="{slug}">{label} · {count}</button>'
        )
    return "\n        ".join(pieces)


def build_landing_html(cities: dict, manifests: dict) -> str:
    """Build the complete landing HTML."""
    cards = "\n".join(
        _card_html(slug, entry, manifests.get(slug))
        for slug, entry in cities.items()
    )
    stats = build_stats(cities, manifests)
    pills_html = _build_pills_html(cities)

    return f'''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{SITE_TITLE}</title>
  <meta name="description" content="{SITE_DESCRIPTION}">
  <link rel="canonical" href="{SITE_URL}">
  <meta property="og:type" content="website">
  <meta property="og:site_name" content="CS2 OSM Toolkit">
  <meta property="og:title" content="{SITE_TITLE}">
  <meta property="og:description" content="{SITE_DESCRIPTION}">
  <meta property="og:url" content="{SITE_URL}">
  <meta property="og:image" content="{OG_IMAGE_URL}">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta property="og:image:alt" content="Zoning map of Minneapolis for Cities: Skylines 2">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{SITE_TITLE}">
  <meta name="twitter:description" content="{SITE_DESCRIPTION}">
  <meta name="twitter:image" content="{OG_IMAGE_URL}">
  <link rel="icon" href="assets/favicon-32.png" sizes="32x32">
  <link rel="icon" href="assets/favicon.svg" type="image/svg+xml">
  <link rel="apple-touch-icon" href="assets/apple-touch-icon.png">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="assets/landing.css">
  <script src="assets/visits.js" defer></script>
</head>
<body>
  <div class="wrap">
    <nav class="top">
      <div class="brand">
        <div class="logo">🏙</div>
        CS2 OSM Toolkit
        <span class="ver">{stats["version"]}</span>
      </div>
      <div class="links">
        <a href="{REPO_URL}#readme" data-secondary>Docs</a>
        <a href="{REPO_URL}/blob/main/METHODOLOGY.md" data-secondary>Methodology</a>
        <a href="{REPO_URL}" class="star-link" target="_blank" rel="noopener" aria-label="Star CS2 OSM Toolkit on GitHub">★ Star <span id="star-count" class="star-count" hidden></span></a>
        <details class="support">
          <summary class="cta">Support ▾</summary>
          <div class="support-menu">
            <a href="{KOFI_URL}"><span class="ico" aria-hidden="true">☕</span><strong>Ko-fi</strong><span class="desc">One-off tip, no account needed</span></a>
            <a href="{GITHUB_SPONSORS_URL}"><span class="ico" aria-hidden="true">♡</span><strong>GitHub Sponsors</strong><span class="desc">Through your GitHub account</span></a>
            <a href="{PATREON_URL}"><span class="ico" aria-hidden="true">◆</span><strong>Patreon</strong><span class="desc">Monthly, with perks</span></a>
          </div>
        </details>
      </div>
    </nav>

    <section class="hero">
      <div class="copy">
        <a class="badge" href="{REPO_URL}#using-the-map-in-cs2-image-overlay"><span class="dot"></span> Works with the Image Overlay mod</a>
        <h1>Real-city zoning maps<br>for <span class="grad">Cities: Skylines 2</span>.</h1>
        <p class="lede">See which CS2 zone goes on every block of a real city, frame the playable area and export it as a PNG for the Image Overlay mod. Free, in your browser, nothing to install.</p>
        <ol class="steps">
          <li>Pick one of the {stats["cities_count"]} cities</li>
          <li>Turn on <strong>Playable area</strong> and drag the square</li>
          <li>Press <strong>Export PNG</strong> and load it with Image Overlay</li>
        </ol>
        <div class="ctas">
          <a href="#gallery" class="primary">Browse cities ↓</a>
          <a href="{ISSUE_NEW_URL}" class="secondary" target="_blank" rel="noopener">Request your city</a>
        </div>
      </div>
      <a class="shot" href="map.html?city=minneapolis#frame=44.96500,-93.27000">
        <img src="assets/hero.jpg" width="1200" height="900" alt="Open the Minneapolis zoning map with the CS2 playable area">
      </a>

      <div class="stats" role="list" aria-label="Project stats">
        <div role="listitem"><strong>{stats["cities_count"]}</strong><span>Cities</span></div>
        <div role="listitem"><strong>{stats["features_total"]}</strong><span>Features</span></div>
        <div role="listitem"><strong>{stats["countries_count"]}</strong><span>Countries</span></div>
        <div role="listitem"><strong>{stats["version"]}</strong><span>Version</span></div>
      </div>
    </section>

    <section id="gallery">
      <h2 class="sr-only">Featured cities</h2>
      <div class="filter-bar">
        <label class="sr-only" for="search">Search cities</label>
        <div class="filter-pills" role="group" aria-label="Filter by region">
        {pills_html}
        </div>
        <div class="search">
          <input id="search" type="search" placeholder="Search cities…" autocomplete="off">
        </div>
      </div>

      <div class="grid">
{cards}
        <a class="card request" href="{ISSUE_NEW_URL}" target="_blank" rel="noopener">
          <svg class="plus" viewBox="0 0 24 24" width="32" height="32" stroke="currentColor" stroke-width="1.5" fill="none" aria-hidden="true">
            <line x1="12" y1="5" x2="12" y2="19"/>
            <line x1="5" y1="12" x2="19" y2="12"/>
          </svg>
          <h4>Request your city</h4>
          <p>Ask for it on GitHub (free account), or turn on the playable area in any map, move it onto your city and press Request this area. New cities go out in weekly batches.</p>
          <span class="cta">Open issue template →</span>
        </a>
      </div>

      <div id="empty-state" class="empty-state">
        <p>No cities match. Try a different filter, or <a href="{ISSUE_NEW_URL}" target="_blank" rel="noopener">request your city →</a></p>
      </div>
    </section>

    <footer>
      <div>MIT licensed · OSM data © OpenStreetMap contributors · Built by <a href="https://github.com/Osyanne">@Osyanne</a></div>
      <div class="right">
        <a href="{REPO_URL}">★ Star on GitHub</a>
        <a href="{KOFI_URL}" class="support-link">Ko-fi</a>
        <a href="{GITHUB_SPONSORS_URL}">GitHub Sponsors</a>
        <a href="{PATREON_URL}">Patreon</a>
        <a href="{ISSUE_NEW_URL}" target="_blank" rel="noopener">Request a city</a>
      </div>
    </footer>
  </div>

  <script>
  (() => {{
    const countLabel = document.getElementById('star-count');
    const cacheKey = 'cs2-osm-toolkit-stars';
    const showCount = count => {{
      countLabel.textContent = count.toLocaleString('en-US');
      countLabel.hidden = false;
    }};
    try {{
      const cached = JSON.parse(sessionStorage.getItem(cacheKey));
      if (cached && Number.isInteger(cached.count) && cached.count >= 0 &&
          Number.isFinite(cached.expiresAt) && cached.expiresAt > Date.now()) {{
        showCount(cached.count);
        return;
      }}
    }} catch (error) {{
      // Storage may be unavailable; the star link still works.
    }}
    Promise.resolve().then(() => fetch('https://api.github.com/repos/Osyanne/CitiesSkylines2-osm-toolkit'))
      .then(response => {{
        if (!response.ok) throw new Error('GitHub API unavailable');
        return response.json();
      }})
      .then(repo => {{
        const count = repo.stargazers_count;
        if (!Number.isInteger(count) || count < 0) return;
        showCount(count);
        try {{
          sessionStorage.setItem(cacheKey, JSON.stringify({{ count, expiresAt: Date.now() + 3600000 }}));
        }} catch (error) {{
          // Private browsing can disable storage.
        }}
      }})
      .catch(() => {{ /* Keep the star link without a count. */ }});
  }})();
  (() => {{
    // Menú Support: se cierra con clic afuera o Escape
    const support = document.querySelector('details.support');
    document.addEventListener('click', e => {{
      if (support.open && !support.contains(e.target)) support.open = false;
    }});
    document.addEventListener('keydown', e => {{
      if (e.key === 'Escape' && support.open) {{
        support.open = false;
        support.querySelector('summary').focus();
      }}
    }});
  }})();
  (() => {{
    const cards = document.querySelectorAll('.card[data-region]');
    const pills = document.querySelectorAll('.filter-pills button');
    const search = document.getElementById('search');
    const empty = document.getElementById('empty-state');
    let region = 'all', query = '';
    function apply() {{
      let visible = 0;
      cards.forEach(c => {{
        const okRegion = region === 'all' || c.dataset.region === region;
        const okQuery = !query || c.dataset.search.includes(query);
        const show = okRegion && okQuery;
        c.style.display = show ? '' : 'none';
        if (show) visible++;
      }});
      empty.classList.toggle('visible', visible === 0);
    }}
    pills.forEach(p => p.addEventListener('click', () => {{
      pills.forEach(x => {{
        x.classList.toggle('active', x === p);
        x.setAttribute('aria-pressed', x === p ? 'true' : 'false');
      }});
      region = p.dataset.region;
      apply();
    }}));
    search.addEventListener('input', e => {{
      query = e.target.value.toLowerCase().trim();
      apply();
    }});
  }})();
  </script>
</body>
</html>
'''


def build_sitemap(cities: dict, manifests: dict) -> str:
    """sitemap.xml del sitio: la landing y el mapa de cada ciudad, fechado con su manifest."""
    urls = [f"  <url><loc>{SITE_URL}</loc></url>"]
    for slug in cities:
        loc = html.escape(f"{SITE_URL}map.html?city={slug}")
        lastmod = ((manifests.get(slug) or {}).get("generated_at") or "")[:10]
        urls.append(f"  <url><loc>{loc}</loc>" + (f"<lastmod>{lastmod}</lastmod>" if lastmod else "") + "</url>")
    return (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "\n".join(urls) + "\n</urlset>\n"
    )


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Generate landing index.html from cities.json + manifests"
    )
    parser.add_argument(
        "--cities-file", default=None,
        help="Path a cities.json (default: <repo_root>/cities.json)",
    )
    parser.add_argument(
        "--visualizer-root", default=None,
        help="Path a visualizer/ (default: <repo_root>/visualizer)",
    )
    parser.add_argument(
        "--out", default=None,
        help="Path al index.html de salida (default: <visualizer_root>/index.html)",
    )
    args = parser.parse_args(argv)

    repo_root = Path(__file__).resolve().parents[2]
    cities_file = Path(args.cities_file) if args.cities_file else repo_root / "cities.json"
    vis_root = Path(args.visualizer_root) if args.visualizer_root else repo_root / "visualizer"
    out_path = Path(args.out) if args.out else vis_root / "index.html"

    cities = load_cities(cities_file)
    manifests = {slug: load_manifest(vis_root, slug) for slug in cities}

    html_content = build_landing_html(cities, manifests)
    out_path.write_text(html_content, encoding="utf-8")

    # Copiar cities.json a visualizer/ — necesario porque GH Pages sirve
    # solo desde /visualizer (no puede acceder a ../cities.json).
    # El root cities.json sigue siendo source of truth; este es deployment artifact.
    deployed_registry = vis_root / "cities.json"
    deployed_registry.write_text(
        json.dumps(cities, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )

    sitemap = vis_root / "sitemap.xml"
    sitemap.write_text(build_sitemap(cities, manifests), encoding="utf-8")

    print(f"Landing generada: {out_path}")
    print(f"Registro deployado: {deployed_registry}")
    print(f"Sitemap: {sitemap}")
    print(f"Cities incluidas: {sorted(cities.keys())}")
