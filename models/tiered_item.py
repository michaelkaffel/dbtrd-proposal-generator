from data.site_tiers import SITE_TIERS
from models.line_item import LineItem

class TieredItem(LineItem):
    def __init__(self, key, label, description, revision_cap, is_estimate, price_range, page_range, handicap, page_count, tier):
        super().__init__(key, label, description, revision_cap, is_estimate)
        self.price_range = price_range
        self.page_range = page_range
        self.handicap = handicap
        self.page_count = page_count
        self.tier = tier

    @classmethod
    def from_catalog(cls, tier_key, page_count):
        data = SITE_TIERS[tier_key]
        return cls(
            key="web_dev",
            tier=tier_key,
            label=data["label"],
            description=data["description"],
            revision_cap=data["revision_cap"],
            is_estimate=data["is_estimate"],
            page_range=data["page_range"],
            price_range=data["price_range"],
            handicap=data["handicap"],
            page_count=page_count,
        )

    def get_price_range(self):
        low, high = self.price_range
        min_pages, max_pages = self.page_range
        if min_pages == max_pages:
            return (low, high)
        effective = max(min_pages, min(self.page_count + self.handicap, max_pages))
        fraction = (effective - min_pages) / (max_pages - min_pages)
        price = low + fraction * (high - low)
        return (round(price), round(price))