"""Parsers for TrustMRR pages.

TrustMRR renders its category listings server-side, so the startup cards are
present in the initial HTML. Each card looks like:

    <a class="flex flex-col border rounded-lg ..." href="/startup/{slug}">
      <div ...>FOR SALE</div>                       (optional)
      <h3 class="font-bold text-lg ...">{name}</h3>
      <p class="text-sm text-muted-foreground line-clamp-2 ...">{tagline}</p>
      <div class="grid grid-cols-3 ...">
        <p class="text-[10px] uppercase ...">{metric label}</p>
        <p class="font-mono font-bold text-sm">{metric value}</p>
        ... x3
      </div>
    </a>

Metric labels vary per card ("Revenue (30d)", "MRR", "Total", "GMV"), so they
are read as label/value pairs rather than by position.
"""

from __future__ import annotations

import html as html_mod
import re
from dataclasses import dataclass, field, asdict

# A card anchor: opening <a ...href="/startup/slug">, up to the matching </a>.
# Cards never nest anchors, so a non-greedy match to the first </a> is exact.
_CARD_RE = re.compile(
    r'<a\b[^>]*?href="/startup/(?P<slug>[^"#?]+)"[^>]*>(?P<body>.*?)</a>',
    re.DOTALL,
)
_NAME_RE = re.compile(r'<h3\b[^>]*>(?P<name>.*?)</h3>', re.DOTALL)
_TAGLINE_RE = re.compile(
    r'<p\b[^>]*class="[^"]*line-clamp-2[^"]*"[^>]*>(?P<tagline>.*?)</p>', re.DOTALL
)
# label <p> immediately followed by its value <p class="font-mono ...">
_METRIC_RE = re.compile(
    r'<p\b[^>]*class="[^"]*text-\[10px\][^"]*"[^>]*>(?P<label>.*?)</p>\s*'
    r'<p\b[^>]*class="[^"]*font-mono[^"]*"[^>]*>(?P<value>.*?)</p>',
    re.DOTALL,
)
_FOR_SALE_RE = re.compile(r'>\s*FOR SALE\s*<')
_TAG_RE = re.compile(r'<[^>]+>')
# The heading block interleaves comment nodes and spans ("Discover<!-- -->
# <span>983</span> <!-- -->startups"), so it is matched loosely and the text is
# recovered with strip_tags before the count is read.
_HEADING_BLOCK_RE = re.compile(r'<h1\b[^>]*>(?P<block>.*?)</p>', re.DOTALL)
_HEADING_TITLE_RE = re.compile(r'<h1\b[^>]*>(?P<title>.*?)</h1>', re.DOTALL)
_COUNT_RE = re.compile(r'Discover\s+([\d,]+)\s+startups')

_SUFFIXES = {'k': 1_000, 'm': 1_000_000, 'b': 1_000_000_000}


def strip_tags(fragment: str) -> str:
    """Turn an HTML fragment into collapsed plain text."""
    return re.sub(r'\s+', ' ', html_mod.unescape(_TAG_RE.sub(' ', fragment))).strip()


def parse_money(raw: str) -> float | None:
    """Parse TrustMRR's abbreviated money strings into a float.

    >>> parse_money('$7.1M'), parse_money('$28k'), parse_money('$685'), parse_money('-')
    (7100000.0, 28000.0, 685.0, None)
    """
    if raw is None:
        return None
    text = strip_tags(raw).replace(',', '').replace('$', '').strip()
    match = re.fullmatch(r'(-?\d+(?:\.\d+)?)\s*([kmbKMB]?)', text)
    if not match:
        return None
    value, suffix = match.groups()
    return float(value) * _SUFFIXES.get(suffix.lower(), 1)


def _metric_key(label: str) -> str:
    """Normalise a card metric label to a stable field name."""
    key = strip_tags(label).lower()
    if 'mrr' in key:
        return 'mrr'
    if 'gmv' in key:
        return 'gmv'
    if '30d' in key or '30 d' in key:
        return 'revenue_30d'
    if 'total' in key:
        return 'revenue_total'
    return re.sub(r'[^a-z0-9]+', '_', key).strip('_')


@dataclass
class Startup:
    slug: str
    name: str
    category: str | None = None
    tagline: str | None = None
    for_sale: bool = False
    mrr: float | None = None
    revenue_30d: float | None = None
    revenue_total: float | None = None
    gmv: float | None = None
    url: str = ''
    extra: dict = field(default_factory=dict)

    def as_dict(self) -> dict:
        return asdict(self)


def parse_category_page(html: str, category: str | None = None) -> list[Startup]:
    """Extract every startup card from a /category/{slug} page."""
    startups: list[Startup] = []
    seen: set[str] = set()

    for card in _CARD_RE.finditer(html):
        slug = card.group('slug')
        body = card.group('body')

        name_match = _NAME_RE.search(body)
        if not name_match:
            # Not a startup card (e.g. a plain text link in prose).
            continue
        if slug in seen:
            continue
        seen.add(slug)

        tagline_match = _TAGLINE_RE.search(body)
        startup = Startup(
            slug=slug,
            name=strip_tags(name_match.group('name')),
            category=category,
            tagline=strip_tags(tagline_match.group('tagline')) if tagline_match else None,
            for_sale=bool(_FOR_SALE_RE.search(body)),
            url=f'https://trustmrr.com/startup/{slug}',
        )

        for metric in _METRIC_RE.finditer(body):
            key = _metric_key(metric.group('label'))
            value = parse_money(metric.group('value'))
            if key in {'mrr', 'gmv', 'revenue_30d', 'revenue_total'}:
                setattr(startup, key, value)
            else:
                startup.extra[key] = value

        startups.append(startup)

    return startups


def parse_category_meta(html: str) -> dict:
    """Read the category title and its advertised startup count."""
    title_match = _HEADING_TITLE_RE.search(html)
    if not title_match:
        return {}

    meta = {'title': strip_tags(title_match.group('title'))}

    block_match = _HEADING_BLOCK_RE.search(html)
    if block_match:
        count_match = _COUNT_RE.search(strip_tags(block_match.group('block')))
        if count_match:
            meta['total_startups'] = int(count_match.group(1).replace(',', ''))
    return meta


_CATEGORY_LINK_RE = re.compile(r'href="/category/(?P<slug>[a-z0-9-]+)"')


def parse_category_index(html: str) -> list[str]:
    """List every category slug linked from /category."""
    seen: list[str] = []
    for match in _CATEGORY_LINK_RE.finditer(html):
        slug = match.group('slug')
        if slug not in seen:
            seen.append(slug)
    return seen
