from intake import collect_selected_items, collect_intake_details
from models.quote import Quote
from models.timeline import build_timeline
from proposal import generate_proposal_text
from proposal_html import generate_proposal_html

bundle_discount_pct = 0.10

selected_items = collect_selected_items()
client_name, date, intro_note = collect_intake_details()

quote = Quote.from_selected_items(selected_items, bundle_discount_pct)
timeline = build_timeline(quote.line_items)

proposal_text = generate_proposal_text(quote, intro_note, client_name, date, timeline)
print(proposal_text)

proposal_html = generate_proposal_html(quote, intro_note, client_name, date, timeline)
with open("proposal.html", "w") as f:
    f.write(proposal_html)
print("\nHTML proposal written to proposal.html")