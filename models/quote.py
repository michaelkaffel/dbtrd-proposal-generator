from models.item_factory import build_line_item


class Quote:
    def __init__(self, line_items, bundle_discount_pct):
        self.line_items = line_items
        self.bundle_discount_pct = bundle_discount_pct

    @classmethod
    def from_selected_items(cls, selected_items, bundle_discount_pct):
        line_items = [build_line_item(item) for item in selected_items]
        return cls(line_items, bundle_discount_pct)

    def get_itemized_total(self):
        low = sum(item.get_price_range()[0] for item in self.line_items)
        high = sum(item.get_price_range()[1] for item in self.line_items)
        return (round(low), round(high))

    def get_bundle_total(self):
        low, high = self.get_itemized_total()
        discount = self.bundle_discount_pct
        return (round(low * (1 - discount)), round(high * (1 - discount)))