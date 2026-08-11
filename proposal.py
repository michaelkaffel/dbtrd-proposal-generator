from data.pricing import OVERAGE_RATE

def format_price(low, high):
    return f"${low}" if low == high else f"${low}-${high}"

def format_days(low, high):
    if low == high:
        return f"{low} day" if low == 1 else f"{low} days"
    return f"{low}-{high} days"

def revision_cap_text(item):
    if item.revision_cap is None:
        return "Billed hourly, no cap"
    elif item.revision_cap == 1:
        return "1 round included"
    else:
        return f"{item.revision_cap} rounds included"

def render_revision_key(line_items):
    lines = []
    for item in line_items:
        cap_text = revision_cap_text(item)
        lines.append(f"- {item.label}: {cap_text}, then ${OVERAGE_RATE}/hr overage")
    return "\n".join(lines)

def render_timeline(timeline):
    lines = []
    for phase in timeline:
        parallel_note = " (runs in parallel)" if phase["is_parallel"] else ""
        lines.append(f"{phase['title']}{parallel_note}")

        if phase["when"]:
            lines.append(f"  When: {phase['when']}")
        time_parts = []
        if phase["dev_days"]:
            time_parts.append(format_days(*phase["dev_days"]) + " (developer)")
        if phase["client_days"]:
            time_parts.append(format_days(*phase["client_days"]) + " (client, per round)")
        if time_parts:
            lines.append(f"  Time estimate: {' + '.join(time_parts)}")
        
        lines.append(f" {phase['description']}")
        lines.append("")
    return "\n".join(lines).rstrip()

def generate_proposal_text(quote, intro_note, client_name, date, timeline):
    lines = []

    lines.append("DOWN BY THE RIVER DEVELOPMENT")
    lines.append("Project Quote")
    lines.append(f"Prepared for {client_name} - {date}")
    lines.append("")
    lines.append(intro_note)
    lines.append("")

    lines.append("LINE ITEMS")
    for item in quote.line_items:
        low, high = item.get_price_range()
        estimate_note = f" (estimate)" if item.is_estimate else ""
        lines.append(f"- {item.label}: {format_price(low, high)}{estimate_note}")
        lines.append(f"   {item.description}")
    lines.append("")

    itemized_low, itemized_high = quote.get_itemized_total()
    lines.append(f"Total (itemized): {format_price(itemized_low, itemized_high)}")
    lines.append("")

    bundle_low, bundle_high = quote.get_bundle_total()
    bundle_pct = int(quote.bundle_discount_pct * 100)
    lines.append(f"BUNDLE PRICE ({bundle_pct}% off, full package): {format_price(bundle_low, bundle_high)}")
    lines.append("")

    lines.append("REVISIONS & HOURLY BILLING")
    lines.append(render_revision_key(quote.line_items))
    lines.append("")

    lines.append("PROJECT TIMELINE")
    lines.append(render_timeline(timeline))
    lines.append("")

    lines.append("Michael Kaffel")
    lines.append("Down By The River Development")
    lines.append("downbyriverdev.com — michaeldkaffel@gmail.com")

    return "\n".join(lines)


    