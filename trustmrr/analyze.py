"""Rank TrustMRR categories and products by how attractive they are to rebuild.

Two questions are answered separately, because TrustMRR's own "most profitable
categories" table answers neither on its own:

1. Which category is worth entering?
   TrustMRR ranks categories by *total* revenue, which is dominated by
   transactional GMV businesses (a Shopify store, a marketplace). A solo builder
   wants *recurring* revenue, so categories are ranked here by recurring
   density: the MRR concentrated in a category's top listings divided by the
   number of startups already competing in it.

2. Which products are worth rebuilding?
   Products are scored inside a buildable MRR band. Below the band the business
   is not worth the effort; above it, the revenue usually comes from an
   enterprise sales motion or a data moat that cannot be cloned. Service,
   agency and holding businesses are excluded - their revenue does not transfer
   to a piece of software.
"""

from __future__ import annotations

import argparse
import json
import re
import statistics
from pathlib import Path

# Products in this band earn real money but are still single-builder scope.
BUILDABLE_MRR_MIN = 3_000
BUILDABLE_MRR_MAX = 60_000

# Revenue from these business models does not transfer to a rebuilt product:
# it comes from people, inventory, or an acquired portfolio, not from code.
_NON_SOFTWARE = re.compile(
    r'\b(agency|agencies|consulting|consultancy|holding company|'
    r'we sell [\w\s]*services|lead generation services|support services|'
    r'fulfillment|dropshipping|resellers?|coaching|done-for-you|'
    r'acquire & scale|digital assets|'
    r'gps tracking|hardware|wearable|delivered safe)\b',
    re.IGNORECASE,
)

# Taglines that describe a company rather than a product give nothing to
# evaluate, so they cannot be scored as rebuild candidates.
_GENERIC = re.compile(
    r'^(we (build|sell|offer|provide|are)[\w\s,&]*'
    r'(software|services|businesses|companies|products)\.?|'
    r'[\w\s]*(ios|android) application\.?)$',
    re.IGNORECASE,
)

MIN_TAGLINE_WORDS = 5


def is_rebuildable(startup: dict) -> bool:
    """True when the product looks like software a builder could re-implement."""
    mrr = startup.get('mrr') or 0
    if not BUILDABLE_MRR_MIN <= mrr <= BUILDABLE_MRR_MAX:
        return False
    tagline = (startup.get('tagline') or '').strip()
    # Too short to say what the product does, so there is nothing to rebuild.
    if len(tagline.split()) < MIN_TAGLINE_WORDS:
        return False
    if _GENERIC.match(tagline):
        return False
    return not _NON_SOFTWARE.search(tagline)


def category_stats(category: dict) -> dict | None:
    """Recurring-revenue profile of one category's listed startups."""
    listed = category['startups']
    known = [s['mrr'] for s in listed if s['mrr'] is not None]
    recurring = [m for m in known if m > 0]
    if not recurring or not category.get('total_startups'):
        return None

    return {
        'slug': category['slug'],
        'title': category.get('title'),
        # How crowded the category already is.
        'competitors': category['total_startups'],
        'listed': len(listed),
        # Share of top listings that earn any recurring revenue at all.
        'recurring_share': round(len(recurring) / len(known) * 100),
        'median_mrr': round(statistics.median(recurring)),
        'top_mrr': round(max(recurring)),
        'total_mrr': round(sum(recurring)),
        # The ranking metric: recurring revenue per competitor already present.
        'mrr_per_competitor': round(sum(recurring) / category['total_startups']),
        'rebuildable': sum(1 for s in listed if is_rebuildable(s)),
    }


def rank_categories(categories: list[dict]) -> list[dict]:
    stats = [s for s in (category_stats(c) for c in categories) if s]
    return sorted(stats, key=lambda s: -s['mrr_per_competitor'])


def rank_products(categories: list[dict], ranked_categories: list[dict]) -> list[dict]:
    """Rebuildable products, ordered by MRR weighted by category attractiveness."""
    weight = {
        s['slug']: s['mrr_per_competitor'] for s in ranked_categories
    }
    best = max(weight.values()) if weight else 1

    products: dict[str, dict] = {}
    for category in categories:
        for startup in category['startups']:
            if not is_rebuildable(startup):
                continue
            # A startup can appear in several categories; keep the strongest one.
            factor = weight.get(category['slug'], 0) / best
            score = round((startup['mrr'] or 0) * (0.5 + 0.5 * factor))
            existing = products.get(startup['slug'])
            if existing and existing['score'] >= score:
                continue
            products[startup['slug']] = {
                'slug': startup['slug'],
                'name': startup['name'],
                'category': category['slug'],
                'tagline': startup['tagline'],
                'mrr': startup['mrr'],
                'arr': round((startup['mrr'] or 0) * 12),
                'for_sale': startup['for_sale'],
                'url': startup['url'],
                'score': score,
            }
    return sorted(products.values(), key=lambda p: -p['score'])


def market_multiples(marketplace: dict) -> dict:
    """What the market actually pays for small products, from live listings."""
    listings = [
        s
        for group in ('bestDeals', 'recentlyListedStartups')
        for s in marketplace.get(group, [])
        if s.get('multiple') and (s.get('askingPrice') or 0) > 0
    ]
    # Deduplicate: the two groups overlap.
    unique = {s['slug']: s for s in listings}.values()
    multiples = sorted(s['multiple'] for s in unique)
    if not multiples:
        return {}
    return {
        'listings': len(multiples),
        'median_multiple': round(statistics.median(multiples), 2),
        'p25_multiple': round(multiples[len(multiples) // 4], 2),
        'p75_multiple': round(multiples[3 * len(multiples) // 4], 2),
        'median_margin': round(
            statistics.median(
                [s['profitMarginLast30Days'] for s in unique if s.get('profitMarginLast30Days')]
            )
        ),
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--data', type=Path, default=Path('trustmrr/data'))
    parser.add_argument('--top', type=int, default=20)
    parser.add_argument('--json', action='store_true', help='emit JSON instead of tables')
    args = parser.parse_args(argv)

    categories = json.loads((args.data / 'categories.json').read_text())
    ranked = rank_categories(categories)
    products = rank_products(categories, ranked)

    marketplace_path = args.data / 'marketplace.json'
    multiples = (
        market_multiples(json.loads(marketplace_path.read_text()))
        if marketplace_path.exists()
        else {}
    )

    if args.json:
        print(
            json.dumps(
                {'categories': ranked, 'products': products[: args.top], 'multiples': multiples},
                indent=2,
                ensure_ascii=False,
            )
        )
        return 0

    print('CATEGORIES - ranked by recurring MRR per competitor\n')
    header = f'{"category":18}{"competitors":>12}{"recurring":>10}{"median MRR":>12}{"MRR/comp":>10}'
    print(header)
    print('-' * len(header))
    for stat in ranked:
        print(
            f'{stat["slug"]:18}{stat["competitors"]:>12}{stat["recurring_share"]:>9}%'
            f'{stat["median_mrr"]:>12,}{stat["mrr_per_competitor"]:>10,}'
        )

    print(f'\n\nREBUILD CANDIDATES - ${BUILDABLE_MRR_MIN:,}-${BUILDABLE_MRR_MAX:,} MRR\n')
    for product in products[: args.top]:
        flag = ' [FOR SALE]' if product['for_sale'] else ''
        print(f'  ${product["mrr"]:>8,.0f}/mo  ${product["arr"]:>9,}/yr  {product["name"]}{flag}')
        print(f'      {product["category"]}  |  {(product["tagline"] or "")[:88]}')

    if multiples:
        print(
            f'\n\nMARKET PRICING ({multiples["listings"]} live listings): '
            f'median {multiples["median_multiple"]}x annual revenue '
            f'(p25 {multiples["p25_multiple"]}x - p75 {multiples["p75_multiple"]}x), '
            f'median margin {multiples["median_margin"]}%'
        )

    return 0


if __name__ == '__main__':
    raise SystemExit(main())
