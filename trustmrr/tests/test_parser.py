import unittest
from pathlib import Path

from trustmrr.analyze import (
    category_stats,
    is_rebuildable,
    market_multiples,
    rank_categories,
    rank_products,
)
from trustmrr.parser import (
    parse_category_index,
    parse_category_meta,
    parse_category_page,
    parse_money,
    strip_tags,
)

FIXTURE = Path(__file__).parent / 'fixtures' / 'category-analytics.html'


class TestMoney(unittest.TestCase):
    def test_suffixes(self):
        self.assertEqual(parse_money('$7.1M'), 7_100_000)
        self.assertEqual(parse_money('$28k'), 28_000)
        self.assertEqual(parse_money('$2.3B'), 2_300_000_000)
        self.assertEqual(parse_money('$685'), 685)
        self.assertEqual(parse_money('$1,250'), 1250)
        self.assertEqual(parse_money('$0'), 0)

    def test_unparseable_is_none(self):
        for raw in ('-', '', '_', 'n/a', None):
            self.assertIsNone(parse_money(raw))

    def test_strips_markup(self):
        self.assertEqual(parse_money('<p class="font-mono">$28k</p>'), 28_000)

    def test_strip_tags_unescapes_and_collapses(self):
        self.assertEqual(strip_tags('<h3>Store&#x27;s\n  API</h3>'), "Store's API")


class TestCategoryPage(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.html = FIXTURE.read_text(encoding='utf-8')
        cls.startups = parse_category_page(cls.html, category='analytics')

    def test_meta(self):
        meta = parse_category_meta(self.html)
        self.assertEqual(meta['title'], 'Analytics startups')
        # The page advertises the full category but only lists its top slice.
        self.assertEqual(meta['total_startups'], 983)
        self.assertLess(len(self.startups), meta['total_startups'])

    def test_finds_every_card(self):
        self.assertEqual(len(self.startups), 30)

    def test_slugs_are_unique(self):
        slugs = [s.slug for s in self.startups]
        self.assertEqual(len(slugs), len(set(slugs)))

    def test_every_card_has_a_name_and_url(self):
        for startup in self.startups:
            self.assertTrue(startup.name)
            self.assertEqual(startup.url, f'https://trustmrr.com/startup/{startup.slug}')
            self.assertEqual(startup.category, 'analytics')

    def test_metrics_are_read_by_label_not_position(self):
        cometly = next(s for s in self.startups if s.slug == 'cometly')
        self.assertEqual(cometly.mrr, 208_000)
        self.assertEqual(cometly.revenue_30d, 222_000)
        self.assertEqual(cometly.revenue_total, 9_400_000)
        self.assertIn('attribution', cometly.tagline)

    def test_for_sale_badge(self):
        one_lookup = next(s for s in self.startups if s.slug == '1lookup')
        self.assertTrue(one_lookup.for_sale)
        self.assertFalse(next(s for s in self.startups if s.slug == 'cometly').for_sale)

    def test_zero_mrr_is_kept_distinct_from_missing(self):
        shugert = next(s for s in self.startups if s.slug == 'shugert-marketing')
        self.assertEqual(shugert.mrr, 0)
        self.assertIsNotNone(shugert.revenue_30d)

    def test_category_index(self):
        slugs = parse_category_index('<a href="/category/ai">AI</a><a href="/category/ai">dup</a>'
                                     '<a href="/category/sales">Sales</a>')
        self.assertEqual(slugs, ['ai', 'sales'])


def _category(slug, startups, total):
    return {'slug': slug, 'title': slug, 'total_startups': total, 'startups': startups}


def _startup(slug, mrr, tagline='An AI tool that schedules social posts', **kw):
    base = {
        'slug': slug,
        'name': slug,
        'tagline': tagline,
        'mrr': mrr,
        'for_sale': False,
        'url': f'https://trustmrr.com/startup/{slug}',
    }
    base.update(kw)
    return base


class TestRebuildFilter(unittest.TestCase):
    def test_mrr_band(self):
        self.assertFalse(is_rebuildable(_startup('tiny', 500)))
        self.assertTrue(is_rebuildable(_startup('mid', 20_000)))
        self.assertFalse(is_rebuildable(_startup('huge', 500_000)))

    def test_excludes_non_software_business_models(self):
        for tagline in (
            'We sell CRM and Lead generation services to builders',
            'Certified Shopify Experts agency solving your problems',
            'We Build, Acquire & Scale Digital Assets',
            'GPS tracking and 24/7 recovery for your stolen bike',
        ):
            self.assertFalse(is_rebuildable(_startup('x', 20_000, tagline)), tagline)

    def test_excludes_taglines_that_describe_no_product(self):
        for tagline in ('', 'Superwall ios application', 'We build and sell software for businesses.'):
            self.assertFalse(is_rebuildable(_startup('x', 20_000, tagline)), tagline)

    def test_keeps_a_concrete_product(self):
        self.assertTrue(
            is_rebuildable(
                _startup('x', 20_000, 'Post your content to multiple social media platforms at once')
            )
        )


class TestRanking(unittest.TestCase):
    def setUp(self):
        self.categories = [
            # Same total MRR, but ten times the competition.
            _category('crowded', [_startup('a', 20_000), _startup('b', 20_000)], total=1000),
            _category('open', [_startup('c', 20_000), _startup('d', 20_000)], total=100),
        ]

    def test_competition_decides_the_ranking(self):
        ranked = rank_categories(self.categories)
        self.assertEqual([r['slug'] for r in ranked], ['open', 'crowded'])
        self.assertEqual(ranked[0]['mrr_per_competitor'], 400)
        self.assertEqual(ranked[1]['mrr_per_competitor'], 40)

    def test_zero_mrr_listings_lower_the_recurring_share(self):
        stats = category_stats(
            _category('mixed', [_startup('a', 10_000), _startup('b', 0)], total=10)
        )
        self.assertEqual(stats['recurring_share'], 50)
        self.assertEqual(stats['median_mrr'], 10_000)

    def test_category_with_no_recurring_revenue_is_dropped(self):
        self.assertIsNone(category_stats(_category('dead', [_startup('a', 0)], total=10)))

    def test_products_are_deduplicated_across_categories(self):
        shared = _startup('shared', 20_000)
        categories = [
            _category('crowded', [shared], total=1000),
            _category('open', [shared], total=100),
        ]
        products = rank_products(categories, rank_categories(categories))
        self.assertEqual(len(products), 1)
        # Kept under the category where it scores best.
        self.assertEqual(products[0]['category'], 'open')
        self.assertEqual(products[0]['arr'], 240_000)


class TestMarketMultiples(unittest.TestCase):
    def test_dedupes_overlapping_groups(self):
        listing = {
            'slug': 'a',
            'multiple': 2.0,
            'askingPrice': 100_000,
            'profitMarginLast30Days': 80,
        }
        other = dict(listing, slug='b', multiple=4.0)
        stats = market_multiples({'bestDeals': [listing, other], 'recentlyListedStartups': [listing]})
        self.assertEqual(stats['listings'], 2)
        self.assertEqual(stats['median_multiple'], 3.0)

    def test_ignores_listings_without_a_price(self):
        self.assertEqual(
            market_multiples({'bestDeals': [{'slug': 'a', 'multiple': 2.0, 'askingPrice': 0}]}), {}
        )


if __name__ == '__main__':
    unittest.main()
