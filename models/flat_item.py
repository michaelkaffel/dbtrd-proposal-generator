from data.pricing import PRICING
from models.line_item import LineItem


class FlatItem(LineItem):
    def __init__(self, key, label, description, revision_cap, is_estimate, price_range):
        super().__init__(key, label, description, revision_cap, is_estimate)
        self.price_range = price_range

    @classmethod
    def from_catalog(cls, item_key):
        data = PRICING[item_key]
        return cls(
            key=item_key,
            label=data["label"],
            description=data["description"],
            revision_cap=data["revision_cap"],
            is_estimate=data["is_estimate"],
            price_range=data["price_range"],
        )

    def get_price_range(self):
        return self.price_range