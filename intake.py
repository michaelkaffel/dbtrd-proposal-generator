from data.pricing import PRICING
from data.site_tiers import SITE_TIERS

def ask_yes_no(prompt):
    answer = input(f'{prompt} (y/n): ').strip().lower()
    return answer == "y"

def ask_int(prompt):
    return int(input(f"{prompt}: ").strip())

def ask_single_choice(prompt, option_keys, option_labels, include_none=True):
    print(prompt)
    for i, label in enumerate(option_labels, start=1):
        print(f"  {i}. {label}")
    if include_none:
        print(f"  {len(option_labels) +1}. None of these")

    choice_index = ask_int("Choice number") - 1
    if include_none and choice_index == len(option_labels):
        return None
    return option_keys[choice_index]

def collect_selected_items():
    selected_items = []

    skip_keys = {"domain_transfer", "font_secondary", "font_full", "copy_direction_only", "copy_direction_edit", "copy_full"}

    for key, data in PRICING.items():
        if key in skip_keys:
            continue
        if ask_yes_no(f"Include {data['label']}"):
            selected_items.append({"key": key})

    font_keys = ["font_secondary", "font_full"]
    font_choice = ask_single_choice("Font direction:", font_keys, [PRICING[key]["label"] for key in font_keys])
    if font_choice:
        selected_items.append({"key": font_choice})

    copy_keys = ["copy_direction_only", "copy_direction_edit", "copy_full"]
    copy_choice = ask_single_choice("Copy:", copy_keys, [PRICING[key]["label"] for key in copy_keys],)
    if copy_choice:
        selected_items.append({"key": copy_choice})

    if ask_yes_no("Include domain transfer & hosting setup"):
        low_hrs = ask_int("  Low hour estimate")
        high_hrs = ask_int("  High hour estimate")
        selected_items.append({
            "key": "domain_transfer",
            "hour_estimate_range": (low_hrs, high_hrs)
        })

    if ask_yes_no("Include web development?"):
        tier_keys = list(SITE_TIERS.keys())
        tier_key = ask_single_choice("Select a tier:", tier_keys, [SITE_TIERS[key]["label"] for key in tier_keys], include_none=False,)
        if tier_key == "single":
            page_count = SITE_TIERS[tier_key]["page_range"][0]
        else:
            page_count = ask_int("  Page count")
        selected_items.append({
            "key": "web_dev",
            "tier": tier_key,
            "page_count": page_count
        })

    return selected_items

def collect_intake_details():
    client_name = input("Client name: ").strip()
    date = input("Date: ").strip()
    intro_note = input("Intro note: ").strip()
    return client_name, date, intro_note