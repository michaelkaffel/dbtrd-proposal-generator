# Down By The River Development — Proposal Generator

A Python CLI tool that walks through a client intake, prices out the selected
services, and prints a formatted project proposal — modeled on Down By The
River Development's real freelance pricing menu and quote format (see
`project-quote.html` for the original design reference).

This started as a Nucamp Python bootcamp project for practicing OOP
(inheritance, polymorphism, encapsulation), then grew into an actual tool.

## Features

- Interactive intake: numbered single-select prompts for font direction,
  copy, and web-dev tier (page-count prompt is skipped for the single-page
  tier), yes/no prompts for the remaining flat-priced services, and an
  hourly estimate range for domain transfer & hosting setup.
- Pricing engine built on a small class hierarchy (`LineItem` and its
  subclasses) so every catalog item — flat, hourly, or tiered — prices itself
  the same way, no matter how differently it's actually calculated.
- Itemized total *and* a bundle-discount total, shown side by side.
- Revision-cap + hourly-overage summary per line item.
- A project timeline, dynamically built from whichever services were
  selected — phases like Brand Direction, Mockup & Copy, and Development only
  show up if you picked something that needs them, and web dev's Mockup/
  Development phases scale by tier.
- Both a plain-text proposal (ready to paste into an email) and a styled
  HTML proposal (`proposal_html.py`, written to `proposal.html`) generated
  from the exact same `Quote`/timeline data.

## Requirements

- Python 3.9 (developed against pyenv-managed 3.9.9)

## Running it

```
cd project
python main.py
```

You'll be walked through the intake prompts, then the full proposal prints
to the terminal.


## Not yet built

- Input validation on the CLI prompts (e.g. a non-numeric tier pick will
  currently crash rather than re-prompt).

## License
  +
MIT — see `LICENSE`.