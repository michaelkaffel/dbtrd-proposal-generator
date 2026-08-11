TIMELINE_PHASES = {
    "domain_transfer": {
        "title": "Domain Transfer",
        "is_parallel": True,
        "when": "Starts once access is granted",
        "dev_days": (5, 7),
        "client_days": None,
        "tier_scaled": False,
        "description": (
            "Client to grant Developer access to the registrar and hosting "
            "provider before the transfer can begin. Once access is granted, "
            "the registrar transfer typically takes 5-7 days, subject to "
            "registrar lock periods outside our control -- this runs alongside "
            "all other phases and won't hold up other work, but the site "
            "can't go live until it completes."
        ),
        "requires": [["domain_transfer"]],
    },
    "brand_direction": {
        "title": "Brand Direction & Asset Gathering",
        "is_parallel": False,
        "when": None,
        "dev_days": (2, 3),
        "client_days": (2, 2),
        "tier_scaled": False,
        "description": (
            "Logo, color palette, and font direction drafted for review. "
            "Image curation and asset gathering run in parallel."
        ),
        "requires": [[
            "logo_extension", "logo_from_scratch", "brand_color_direction",
            "font_secondary", "font_full", "image_curation",
        ]],
    },
    "mockup_copy": {
        "title": "Mockup & Copy",
        "is_parallel": False,
        "when": None,
        "dev_days": (3, 4),
        "client_days": (2, 2),
        "tier_scaled": True,
        "description": (
            "Mockup built in approved brand direction using placeholder copy, "
            "while near-final copy is drafted and revised into your own voice."
        ),
        "requires": [[
            "design_mockup", "copy_direction_only", "copy_direction_edit", "copy_full",
        ]],
    },
    "merge_approval": {
        "title": "Merge & Approval",
        "is_parallel": False,
        "when": None,
        "dev_days": (1, 1),
        "client_days": (1, 2),
        "tier_scaled": False,
        "description": (
            "Final copy dropped into the approved mockup; layout confirmed "
            "to fit before development begins."
        ),
        "requires": [
            ["design_mockup"], ["copy_direction_only", "copy_direction_edit", "copy_full"],
        ],
    },
    "development": {
        "title": "Development",
        "is_parallel": False,
        "when": None,
        "dev_days": (4, 5),
        "client_days": None,
        "tier_scaled": True,
        "description": "Site built to the approved mockup and copy.",
        "requires": [["web_dev"]],
    },
    "review_revisions": {
        "title": "Review & Revisions",
        "is_parallel": False,
        "when": None,
        "dev_days": (2, 2),
        "client_days": (2, 2),
        "tier_scaled": False,
        "description": "Revisions implemented based on feedback from the built site (1 round included).",
        "requires": [["web_dev"]],
    },
    "launch": {
        "title": "Launch",
        "is_parallel": False,
        "when": None,
        "dev_days": (1, 1),
        "client_days": None,
        "tier_scaled": False,
        "description": "Domain live, site hosted, deployed, and live.",
        "requires": [["web_dev"]],
    }
}
