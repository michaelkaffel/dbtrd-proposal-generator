from data.pricing import OVERAGE_RATE
from proposal import format_price, format_days, revision_cap_text

STYLE = """
        :root {
            --terracotta: #c96a3e;
            --terracotta-light: #f2e2d8;
            --river-blue: #3e6c96;
            --river-blue-light: #e2ecf2;
            --text-dark: #2b2723;
            --text-muted: #6b6259;
            --border: #e5ddd3;
            --bg: #fdfaf6;
        }

        * {
            box-sizing: border-box;
        }

        body {
            margin: 0;
            padding: 0;
            background: var(--bg);
            color: var(--text-dark);
            font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif;
            line-height: 1.5;
        }

        .wrapper {
            max-width: 680px;
            margin: 0 auto;
            padding: 40px 24px 64px;
        }

        header {
            text-align: center;
            margin-bottom: 40px;
        }

        header .brand {
            font-size: 14px;
            letter-spacing: 0.08em;
            text-transform: uppercase;
            color: var(--terracotta);
            font-weight: 600;
            margin-bottom: 8px;
        }

        header h1 {
            font-size: 28px;
            margin: 0 0 8px;
            font-weight: 700;
        }

        header p {
            color: var(--text-muted);
            margin: 0;
            font-size: 14px;
        }

        .section-title {
            font-size: 13px;
            text-transform: uppercase;
            letter-spacing: 0.06em;
            color: var(--river-blue);
            font-weight: 700;
            margin: 36px 0 12px;
        }

        .note {
            background: var(--river-blue-light);
            border-left: 3px solid var(--river-blue);
            padding: 14px 16px;
            border-radius: 6px;
            font-size: 14px;
            color: var(--text-dark);
            margin-bottom: 8px;
        }

        table {
            width: 100%;
            border-collapse: collapse;
            background: #fff;
            border: 1px solid var(--border);
            border-radius: 10px;
            overflow: hidden;
        }

        th,
        td {
            text-align: left;
            padding: 12px 16px;
            font-size: 14px;
            border-bottom: 1px solid var(--border);
        }

        th {
            background: var(--terracotta-light);
            color: var(--text-dark);
            font-weight: 600;
            font-size: 12px;
            text-transform: uppercase;
            letter-spacing: 0.04em;
        }

        td.price {
            text-align: right;
            font-weight: 600;
            white-space: nowrap;
        }

        td.desc {
            color: var(--text-muted);
            font-size: 13px;
        }

        tr:last-child td {
            border-bottom: none;
        }

        .total-row td {
            background: var(--terracotta-light);
            font-weight: 700;
            font-size: 15px;
            border-top: 2px solid var(--terracotta);
        }

        .bundle-box {
            margin-top: 20px;
            background: #fff;
            border: 2px solid var(--terracotta);
            border-radius: 10px;
            padding: 20px;
            display: flex;
            justify-content: space-between;
            align-items: center;
            flex-wrap: wrap;
            gap: 12px;
        }

        .bundle-box .label {
            font-size: 14px;
            color: var(--text-muted);
        }

        .bundle-box .label strong {
            display: block;
            font-size: 16px;
            color: var(--text-dark);
            margin-bottom: 2px;
        }

        .bundle-box .amount {
            font-size: 24px;
            font-weight: 700;
            color: var(--terracotta);
        }

        .revision-key {
            background: #fff;
            border: 1px solid var(--border);
            border-radius: 10px;
            padding: 4px 0;
            margin-top: 8px;
        }

        .revision-key td {
            font-size: 13px;
            padding: 10px 16px;
        }

        .revision-key td.item {
            color: var(--text-dark);
            font-weight: 600;
        }

        .revision-key td.cap {
            color: var(--river-blue);
        }

        .revision-key td.overage {
            color: var(--text-muted);
        }

        .timeline {
            font-size: 13px;
            color: var(--text-muted);
            margin-top: 10px;
        }

        .timeline-section {
            margin-top: 20px;
        }

        .timeline-track {
            position: relative;
            margin-top: 20px;
            padding-left: 28px;
            border-left: 2px solid var(--border);
        }

        .timeline-step {
            position: relative;
            padding-bottom: 24px;
        }

        .timeline-step:last-child {
            padding-bottom: 0;
        }

        .timeline-step::before {
            content: "";
            position: absolute;
            left: -34px;
            top: 2px;
            width: 12px;
            height: 12px;
            border-radius: 50%;
            background: var(--terracotta);
            border: 2px solid var(--bg);
            box-shadow: 0 0 0 2px var(--terracotta);
        }

        .timeline-step.parallel::before {
            background: var(--river-blue);
            box-shadow: 0 0 0 2px var(--river-blue);
        }

        .timeline-step .step-title {
            font-weight: 700;
            font-size: 14px;
            color: var(--text-dark);
        }

        .timeline-step .step-when {
            font-size: 12px;
            color: var(--river-blue);
            font-weight: 600;
            margin-top: 2px;
        }

        .timeline-step .step-desc {
            font-size: 13px;
            color: var(--text-muted);
            margin-top: 4px;
        }

        footer {
            margin-top: 48px;
            padding-top: 24px;
            border-top: 1px solid var(--border);
            text-align: center;
            font-size: 13px;
            color: var(--text-muted);
        }

        footer .signoff {
            font-weight: 600;
            color: var(--text-dark);
            margin-bottom: 4px;
        }

        @media print {
            body {
                background: #fff;
            }

            .wrapper {
                max-width: 100%;
                padding: 20px 24px;
            }

            .note,
            .bundle-box,
            table,
            .revision-key,
            .timeline-step,
            header,
            tr {
                break-inside: avoid;
                page-break-inside: avoid;
            }

            .section-title {
                break-after: avoid;
                page-break-after: avoid;
            }

            .timeline-block {
                break-before: page;
                page-break-before: always;
            }

            .timeline-track {
                break-inside: auto;
            }

            a {
                color: inherit;
                text-decoration: none;
            }

            footer {
                margin-top: 16px;
                padding-top: 12px;
            }
        }
"""

def format_price_html(item):
    low, high = item.get_price_range()
    price_text = format_price(low, high)
    return f"~{price_text}" if item.is_estimate else price_text

def render_line_items_html(quote):
    has_estimate = any(item.is_estimate for item in quote.line_items)
    rows = []

    for item in quote.line_items:
        rows.append(f"""
                <tr>
                    <td>
                        {item.label}
                        <div class="desc">{item.description}</div>
                    </td>
                    <td class="price">{format_price_html(item)}</td>
                </tr>""")

    itemized_low, itemized_high = quote.get_itemized_total()
    total_price = format_price(itemized_low, itemized_high)
    if has_estimate:
        total_price = f"~{total_price}"

    rows.append(f"""
                <tr class="total-row">
                    <td>Total (itemized)</td>
                    <td class="price">{total_price}</td>
                </tr>""")

    return "".join(rows)

def render_bundle_html(quote):
    has_estimate = any(item.is_estimate for item in quote.line_items)
    bundle_low, bundle_high = quote.get_bundle_total()
    bundle_price = format_price(bundle_low, bundle_high)
    if has_estimate:
        bundle_price = f"~{bundle_price}"
    bundle_pct = int(quote.bundle_discount_pct * 100)

    return f"""
        <div class="bundle-box">
            <div class="label">
                <strong>Bundle Price</strong>
                <span style="font-size: 12px;">Full package, all items above ({bundle_pct}% off)</span>
            </div>
            <div class="amount">{bundle_price}</div>
        </div>"""

def render_revision_key_html(line_items):
    rows = []
    for item in line_items:
        cap_text = revision_cap_text(item)
        rows.append(f"""
            <tr>
                <td class="item">{item.label}</td>
                <td class="cap">{cap_text}</td>
                <td class="overage">then ${OVERAGE_RATE}/hr</td>
            </tr>""")
    return "".join(rows)

def render_timeline_html(timeline):
    steps = []
    for phase in timeline:
        parallel_class = " parallel" if phase["is_parallel"] else ""
        parallel_note = (
            ' <span style="font-weight: 400; color: var(--river-blue); font-size: 12px;">(runs in parallel)</span>'
            if phase["is_parallel"] else ""
        )

        when_lines = []
        if phase["when"]:
            when_lines.append(f'<div class="step-when">When: {phase["when"]}</div>')

        time_parts = []
        if phase["dev_days"]:
            time_parts.append(format_days(*phase["dev_days"]) + " (developer)")
        if phase["client_days"]:
            time_parts.append(format_days(*phase["client_days"]) + " (client, per round)")
        if time_parts:
            when_lines.append(f'<div class="step-when">Time estimate: {" + ".join(time_parts)}</div>')

        steps.append(f"""
                    <div class="timeline-step{parallel_class}">
                        <div class="step-title">{phase["title"]}{parallel_note}</div>
                        {"".join(when_lines)}
                        <div class="step-desc">{phase["description"]}</div>
                    </div>""")
    return "".join(steps)

def generate_proposal_html(quote, intro_note, client_name, date, timeline):
    body = f"""
        <header>
            <div class="brand">Down By The River Development</div>
            <h1>Project Quote</h1>
            <p>Prepared for {client_name} &middot; {date}</p>
        </header>

        <div class="note">{intro_note}</div>

        <div class="section-title">Line Items</div>
        <table>
            <thead>
                <tr>
                    <th>Item</th>
                    <th style="text-align:right;">Price</th>
                </tr>
            </thead>
            <tbody>{render_line_items_html(quote)}
            </tbody>
        </table>
        {render_bundle_html(quote)}

        <div class="section-title">Revisions &amp; Hourly Billing</div>
        <table class="revision-key">{render_revision_key_html(quote.line_items)}
        </table>

        <div class="timeline-block">
            <div class="section-title">Project Timeline</div>
            <div class="timeline">Timeline below is built from working-day estimates rather than a fixed
                weekly schedule — phases vary in length based on actual effort required.</div>
            <div class="note" style="margin-top: 10px; margin-bottom: 0;">
                This timeline moves in both directions: if a revision round is needed at any step, that phase
                (and everything after it) shifts back accordingly — Developer will share an updated estimate
                at that point. Likewise, if Client turns around approvals or copy faster than expected, later
                phases can start early. Developer days and Client turnaround days are tracked separately below
                since they run on different clocks — Developer's pace is steady, Client's depends on response
                time.
            </div>
            <div class="timeline-section">
                <div class="timeline-track">{render_timeline_html(timeline)}
                </div>
            </div>
        </div>

        <footer>
            <div class="signoff">Michael Kaffel</div>
            Down By The River Development<br>
            downbyriverdev.com &middot; michaeldkaffel@gmail.com
        </footer>"""

    return f"""<!DOCTYPE html>
<html lang="en">

<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Project Quote — Down By The River Development</title>
    <style>{STYLE}</style>
</head>

<body>
    <div class="wrapper">{body}
    </div>
</body>

</html>"""
