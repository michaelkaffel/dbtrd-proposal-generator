# Down By The River Development — Proposal Generator

## What this project is

A Python CLI tool that takes structured client intake data and generates a
formatted project proposal (line items, pricing, revision policy, timeline) —
modeled on Down By The River Development's real freelance pricing menu and
proposal format.

This is also a learning project for a Nucamp Python bootcamp (OOP unit).
Code here should demonstrate real OOP principles — inheritance, polymorphism,
encapsulation — not just "work." Prefer the more object-oriented solution
when there's a choice, and explain *why* it's more OOP if asked.

## Architecture
project/
├── data/
│ ├── pricing.py # PRICING dict — flat/ranged line items, OVERAGE_RATE
│ ├── site_tiers.py # SITE_TIERS dict — web dev tiers (price scales w/ page count)
│ └── timeline_phases.py # TIMELINE_PHASES dict — phase templates (title, day ranges, trigger rules)
├── models/
│ ├── line_item.py # LineItem — abstract base class
│ ├── flat_item.py # FlatItem(LineItem) — fixed/ranged price items
│ ├── hourly_item.py # HourlyItem(LineItem) — domain transfer, billed hourly
│ ├── tiered_item.py # TieredItem(LineItem) — web dev, scales w/ page count + handicap
│ ├── item_factory.py # build_line_item() — the ONE place that branches on item type
│ ├── quote.py # Quote — holds line_items, computes itemized/bundle totals
│ └── timeline.py # build_timeline() — filters TIMELINE_PHASES by selected items, applies tier scaling
├── intake.py # CLI input collection — selected_items, client_name, date, intro_note
├── proposal.py # Plain-text proposal renderer — Quote + timeline + intro_note -> formatted string
└── main.py # Entry point — wires intake -> Quote -> timeline -> proposal, prints result

**Design principles already established — do not silently deviate:**

- `data/` = plain dicts, no behavior. `models/` = classes with behavior that read from `data/`.
- **Catalog vs. per-client split**: `PRICING`/`SITE_TIERS`/`TIMELINE_PHASES` are client-independent
  catalog data. Per-client specifics (`page_count`, `hour_estimate_range`, `client_name`, `date`)
  are passed into `from_catalog()`/collection functions and stored on the resulting object or
  returned value — never baked into the catalog itself.
- **Polymorphism over branching**: every `LineItem` subclass implements `get_price_range()`
  with zero arguments (all state lives on `self`, set at construction). The only `if/elif`
  branching on item type lives in `item_factory.py::build_line_item()` — a deliberate Factory
  pattern. Don't reintroduce type-checking branches elsewhere.
- **`price_range` is always a tuple**, even for flat prices (e.g. `(150, 150)`) — normalized
  on purpose so every calculation path is uniform. Timeline day ranges (`dev_days`/`client_days`
  in `TIMELINE_PHASES`) follow the same convention: always a tuple when present, `None` when
  not applicable to that phase (e.g. `client_days` for Development/Launch).
- **`domain_transfer` is the one item priced by `hourly_rate` instead of `price_range`** in the
  raw `PRICING` dict — this is intentional, not an inconsistency to "fix."
- **`TieredItem.key` is always `"web_dev"`** — matching the selector used in `selected_items`,
  consistent with every other `LineItem` subclass. The specific tier name (e.g. `"established"`)
  lives on `TieredItem.tier` instead. Behavior differences that depend on the specific tier or
  item type should go through `isinstance()` checks, not by overloading `.key`.
- **Bundle discount is unconditional**: every generated quote shows itemized total AND
  bundle-discount total side by side (matches the real DBTRD quote template). It is NOT
  conditional on "did the client accept everything" — there's no acceptance-tracking feature.
- Selected items are always `{"key": ..., ...extra params}` dicts — every entry in
  `selected_items` has this shape, even simple ones like `{"key": "logo_extension"}`, for
  consistency (no bare strings mixed into the list).
- **Timeline phase inclusion is data-driven** via `TIMELINE_PHASES[...]["requires"]`: a list of
  groups, where each group is a list of item keys. A phase is included only if *every* group has
  at least one matching key present among the built `Quote.line_items` (AND across groups, OR
  within a group). `models/timeline.py::_is_triggered()` is the one generic rule that evaluates
  this — don't add special-cased phase-inclusion `if` branches elsewhere.
- **Data-building vs. rendering are separate layers**: `Quote`, `build_timeline()`, and the
  revision-cap summary all produce plain structured data (tuples, dicts, `LineItem` objects) —
  never pre-formatted text. Only `proposal.py` turns that structured data into strings. This is
  deliberate so a future HTML renderer can consume the exact same `Quote`/timeline data without
  touching the data-building layer — see "Not yet built" below.

## Key domain facts (don't relitigate these)

- Revision caps: fixed and uniform per catalog item — no per-client overrides.
- Overage billing past a cap: flat `$40/hr` (`OVERAGE_RATE`), stored once, not repeated per item.
- `web_dev` pricing scales with page count *within* a tier's price range, with a "handicap"
  (extra effective pages) added for higher tiers, then clamped to the tier's page range.
- Client-authored freeform text (e.g. `intro_note`) is typed in per project — never
  auto-generated from flags. (`problem_solution` and `out_of_scope` fields were considered
  and explicitly cut from scope.)
- **Timeline is in scope** (it was briefly deferred during planning, then reinstated — data
  lives in `data/timeline_phases.py`, phase-filtering/scaling logic in
  `models/timeline.py::build_timeline()`).
- **Mockup & Copy** and **Development** timeline phases scale by tier: +1 day added to both ends
  of their `dev_days` range per tier step, using `SITE_TIERS`' own key order as the step count
  (`single`=+0, `foundational`=+1, `established`=+2, `custom`=+3) — this is *not* the same as
  `handicap` (which is 0/1/2/4 and represents effective extra pages for pricing, a different
  concept).
- **Merge & Approval** timeline phase only appears when *both* `design_mockup` and a copy item
  (`copy_direction_only`/`copy_direction_edit`/`copy_full`) are selected — it doesn't make sense
  with just one or the other.
- Client name and date are collected via `intake.py::collect_intake_details()` alongside
  `intro_note`.

## Working style for this project

- Michael prefers **predict-first**: pose a question or trade-off before jumping to the
  full answer, when the next step involves a real design decision.
- Trace bugs by pointing at the specific line/logic rather than just stating the fix.
- Michael has a JS background — analogies to JS (`.filter()`, array destructuring, etc.)
  land well for explaining Python idioms.
- Common recurring bugs to watch for in his code: missing `()` on method calls, `self.x`
  vs. local var confusion, copy-paste typos in classmethod names, forgetting to pass a
  required field into `cls(...)`, and indentation slips that move a line into/out of the
  wrong `if`/`else`/`for` block (seen repeatedly when transcribing multi-branch functions
  like `render_timeline()`).
- Michael hand-transcribes code Claude generates in chat (rather than having Claude write
  files directly) as part of the learning process — review transcribed files for typos/bugs
  by reading them fresh, since there's no git history to diff against.
- Interactive (`input()`-driven) scripts get tested by Michael in his own terminal, not by
  piping simulated stdin through the assistant's shell.

## Not yet built

- **HTML output.** `proposal.py` currently only renders plain text. `project-quote.html`
  remains the tone/structure reference for a future HTML renderer that would consume the
  exact same `Quote` + `timeline` structured data as the text renderer — see the
  "Data-building vs. rendering are separate layers" principle above.
- Input validation/retry loops in `intake.py` (e.g. non-numeric answers, out-of-range tier
  picks) were deliberately skipped for now as a minimal-first pass.
