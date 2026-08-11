from data.site_tiers import SITE_TIERS
from data.timeline_phases import TIMELINE_PHASES

def build_timeline(line_items):
    selected_keys = {item.key for item in line_items}
    tier_index = _get_tier_index(line_items)

    timeline = []
    for phase in TIMELINE_PHASES.values():
        if not _is_triggered(phase, selected_keys):
            continue

        dev_days = phase["dev_days"]
        if phase["tier_scaled"] and dev_days is not None:
            low, high = dev_days
            dev_days = (low + tier_index, high + tier_index)

        timeline.append({
            "title": phase["title"],
            "is_parallel": phase["is_parallel"],
            "when": phase["when"],
            "dev_days": dev_days,
            "client_days": phase["client_days"],
            "description": phase["description"],
        })
    return timeline

def _is_triggered(phase, selected_keys):
    return all(
        any(key in selected_keys for key in group)
        for group in phase["requires"]
    )

def _get_tier_index(line_items):
    tier_keys = list(SITE_TIERS.keys())
    for item in line_items:
        if item.key == "web_dev":
            return tier_keys.index(item.tier)
    return 0