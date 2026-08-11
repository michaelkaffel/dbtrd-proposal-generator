from data.pricing import PRICING
from models.line_item import LineItem

class HourlyItem(LineItem):
    def __init__(self, key, label, description, revision_cap, is_estimate, hourly_rate, hour_estimate_range):
        super().__init__(key, label, description, revision_cap, is_estimate)
        self.hourly_rate = hourly_rate
        self.hour_estimate_range = hour_estimate_range

    @classmethod
    def from_catalog(cls, item_key, hour_estimate_range):
        data = PRICING[item_key]
        return cls(
            key=item_key,
            label=data["label"],
            description=data["description"],
            revision_cap=data["revision_cap"],
            is_estimate=data["is_estimate"],
            hourly_rate=data["hourly_rate"],
            hour_estimate_range=hour_estimate_range,
        )

    def get_price_range(self):
        low_hrs, high_hrs = self.hour_estimate_range
        return (low_hrs * self.hourly_rate, high_hrs * self.hourly_rate)