from models.flat_item import FlatItem
from models.hourly_item import HourlyItem
from models.tiered_item import TieredItem

def build_line_item(item):
    key = item["key"]

    if key == "web_dev":
        return TieredItem.from_catalog(item["tier"], item["page_count"])
    elif key == "domain_transfer":
        return HourlyItem.from_catalog(key, item["hour_estimate_range"])
    else:
        return FlatItem.from_catalog(key)