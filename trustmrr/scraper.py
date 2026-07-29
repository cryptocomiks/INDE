"""Collect verified-revenue data from TrustMRR.

TrustMRR publishes an llms.txt that asks clients not to bulk-scrape the
marketplace and to use its public endpoints instead. This scraper follows that:

  * /api/ai/discovery  - 25 newest + 25 fastest-growing startups (public JSON)
  * /api/ai            - 25 newest listings + 25 best deals, with asking price,
                         multiple and profit margin (public JSON)
  * /category          - the category index (public HTML)
  * /category/{slug}   - the top ~30 startups of a category (public HTML)
  * /startup/{slug}.md - the official AI-readable profile (public Markdown)
  * /api/v1/startups   - full listing with filters and pagination; requires an
                         API key from https://trustmrr.com/dashboard-dev

Set TRUSTMRR_API_KEY to enable the authenticated endpoint.

Usage:
    python -m trustmrr.scraper --out trustmrr/data
    python -m trustmrr.scraper --categories ecommerce analytics --out /tmp/out
"""

from __future__ import annotations

import argparse
import json
import os
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

from .parser import (
    Startup,
    parse_category_index,
    parse_category_meta,
    parse_category_page,
)

BASE = 'https://trustmrr.com'
USER_AGENT = 'trustmrr-research/1.0 (+https://github.com/cryptocomiks/inde)'
DEFAULT_DELAY = 1.0


class FetchError(RuntimeError):
    pass


def fetch(url: str, *, api_key: str | None = None, retries: int = 4) -> str:
    """GET a URL as text, retrying transient failures with exponential backoff."""
    headers = {'User-Agent': USER_AGENT, 'Accept': '*/*'}
    if api_key:
        headers['Authorization'] = f'Bearer {api_key}'

    last: Exception | None = None
    for attempt in range(retries):
        try:
            request = urllib.request.Request(url, headers=headers)
            with urllib.request.urlopen(request, timeout=60) as response:
                return response.read().decode('utf-8', 'replace')
        except urllib.error.HTTPError as exc:
            # 4xx other than 429 will not fix themselves.
            if exc.code != 429 and 400 <= exc.code < 500:
                raise FetchError(f'{url} -> HTTP {exc.code}') from exc
            last = exc
        except (urllib.error.URLError, TimeoutError, OSError) as exc:
            last = exc
        time.sleep(2 ** attempt)
    raise FetchError(f'{url} failed after {retries} attempts: {last}')


def fetch_json(url: str, *, api_key: str | None = None) -> dict:
    return json.loads(fetch(url, api_key=api_key))


def fetch_discovery() -> dict:
    """Public: 25 recently added + 25 fastest-growing startups."""
    return fetch_json(f'{BASE}/api/ai/discovery')


def fetch_marketplace() -> dict:
    """Public: 25 recent listings + up to 25 best deals, with asking prices."""
    return fetch_json(f'{BASE}/api/ai')


def fetch_categories() -> list[str]:
    """Public: every category slug."""
    return parse_category_index(fetch(f'{BASE}/category'))


def fetch_category(slug: str, delay: float = DEFAULT_DELAY) -> dict:
    """Public: one category page, parsed into startup records."""
    html = fetch(f'{BASE}/category/{slug}')
    time.sleep(delay)
    meta = parse_category_meta(html)
    startups = parse_category_page(html, category=slug)
    return {
        'slug': slug,
        'title': meta.get('title'),
        # The page lists the category's top startups, not all of them.
        'total_startups': meta.get('total_startups'),
        'listed_startups': len(startups),
        'startups': [s.as_dict() for s in startups],
    }


def fetch_startup_markdown(slug: str) -> str:
    """Public: the official AI-readable profile for one startup."""
    return fetch(f'{BASE}/startup/{slug}.md')


def fetch_startups_authenticated(
    api_key: str, *, limit: int = 100, max_pages: int = 50
) -> list[dict]:
    """Authenticated: paginate GET /api/v1/startups.

    The response shape is not part of the public contract, so both a bare list
    and the common {data|startups|results: [...]} envelopes are accepted.
    """
    collected: list[dict] = []
    for page in range(1, max_pages + 1):
        url = f'{BASE}/api/v1/startups?limit={limit}&page={page}'
        payload = fetch_json(url, api_key=api_key)
        if isinstance(payload, list):
            batch = payload
        else:
            batch = next(
                (payload[k] for k in ('data', 'startups', 'results') if isinstance(payload.get(k), list)),
                [],
            )
        if not batch:
            break
        collected.extend(batch)
        if len(batch) < limit:
            break
        time.sleep(DEFAULT_DELAY)
    return collected


def parse_local_categories(raw_dir: Path) -> list[dict]:
    """Parse already-downloaded category pages from a directory of .html files."""
    results = []
    for path in sorted(raw_dir.glob('*.html')):
        html = path.read_text(encoding='utf-8', errors='replace')
        meta = parse_category_meta(html)
        startups = parse_category_page(html, category=path.stem)
        results.append(
            {
                'slug': path.stem,
                'title': meta.get('title'),
                'total_startups': meta.get('total_startups'),
                'listed_startups': len(startups),
                'startups': [s.as_dict() for s in startups],
            }
        )
    return results


def write_json(path: Path, payload) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')
    print(f'wrote {path}', file=sys.stderr)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out', default='trustmrr/data', help='output directory')
    parser.add_argument(
        '--categories',
        nargs='*',
        help='category slugs to fetch (default: every category on /category)',
    )
    parser.add_argument(
        '--from-raw',
        type=Path,
        help='parse .html files from this directory instead of fetching',
    )
    parser.add_argument('--delay', type=float, default=DEFAULT_DELAY)
    parser.add_argument('--skip-api', action='store_true', help='skip the public JSON endpoints')
    args = parser.parse_args(argv)

    out = Path(args.out)

    if args.from_raw:
        categories = parse_local_categories(args.from_raw)
    else:
        slugs = args.categories or fetch_categories()
        categories = []
        for slug in slugs:
            try:
                categories.append(fetch_category(slug, delay=args.delay))
                print(f'  {slug}: {categories[-1]["listed_startups"]} cards', file=sys.stderr)
            except FetchError as exc:
                print(f'  {slug}: SKIPPED ({exc})', file=sys.stderr)

    write_json(out / 'categories.json', categories)

    flat = [s for c in categories for s in c['startups']]
    write_json(out / 'startups.json', flat)

    if not args.skip_api and not args.from_raw:
        write_json(out / 'discovery.json', fetch_discovery())
        write_json(out / 'marketplace.json', fetch_marketplace())

        api_key = os.environ.get('TRUSTMRR_API_KEY')
        if api_key:
            write_json(out / 'startups_api.json', fetch_startups_authenticated(api_key))
        else:
            print('TRUSTMRR_API_KEY not set - skipping /api/v1/startups', file=sys.stderr)

    return 0


if __name__ == '__main__':
    raise SystemExit(main())
