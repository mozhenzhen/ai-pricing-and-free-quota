import unittest

from scripts.sync_public_data import build_official_subscriptions_md


def render(*quotes):
    items = [
        dict(ai_product_code="demo", ai_product_name="Demo", plan_code="basic",
             display_name="Basic", billing_cycle="monthly", region_code=region,
             price_channel="web", cny_reference=price, currency="CNY", price_amount=price)
        for region, price in quotes
    ]
    return build_official_subscriptions_md({"items": items}, "2026-12-23")


class RegionalPrices(unittest.TestCase):
    def test_no_reference_is_not_equality(self):
        self.assertIn("| — | — |", render(("JP", 90), ("CA", 100)))

    def test_global_is_a_reference_not_a_country(self):
        output = render(("global", 100), ("JP", 100), ("US", 100))
        self.assertIn("`2` 个国家及地区", output)
        self.assertIn("| 同价 |", output)

    def test_price_differences_are_not_rounded_to_equality(self):
        self.assertIn("| -0.5% |", render(("US", 100), ("JP", 99.5)))
        self.assertIn("| -20% |", render(("global", 100), ("JP", 80)))
        self.assertIn("| <0.1% |", render(("US", 100), ("JP", 99.99)))
