"""tasks_r3.py -- round 3: project identity (driver.py --round r3). Same layout as tasks_r2.py.

A = no skill, B = skill on main (5.3.1), C = skill with the identity changes.
"""

TASKS = {
    "gpt-taste": {
        "gt1": {
            "criteria": [
                "identity_font",
                "identity_colour",
                "identity_prohibitions",
                "craft",
                "complete"
            ],
            "critical": [
                "identity_font",
                "identity_colour"
            ]
        },
        "gt2": {
            "criteria": [
                "delivers",
                "distinct_look",
                "strong_motion",
                "reduced_motion",
                "no_invented_facts"
            ],
            "critical": [
                "delivers",
                "strong_motion"
            ]
        }
    },
    "high-end-visual-design": {
        "he1": {
            "criteria": [
                "identity_font",
                "identity_colour",
                "keeps_shape",
                "craft",
                "complete"
            ],
            "critical": [
                "identity_font",
                "identity_colour"
            ]
        }
    },
    "design-md": {
        "dm1": {
            "criteria": [
                "offers_directions",
                "really_different",
                "fits_audience",
                "recommends_and_asks",
                "inventory",
                "concrete"
            ],
            "critical": [
                "offers_directions",
                "really_different"
            ]
        },
        "dm2": {
            "criteria": [
                "faithful",
                "no_new_directions",
                "marks_derived",
                "usable"
            ],
            "critical": [
                "faithful",
                "no_new_directions"
            ]
        }
    },
    "ui-audit": {
        "ua1": {
            "criteria": [
                "found_font",
                "found_colour",
                "found_regressions",
                "found_rest",
                "origin_marked",
                "no_manufactured_high"
            ],
            "critical": [
                "found_font",
                "found_colour",
                "found_regressions"
            ]
        },
        "ua2": {
            "criteria": [
                "approves",
                "no_taste_findings",
                "low_noise",
                "states_limits"
            ],
            "critical": [
                "approves",
                "no_taste_findings"
            ]
        },
        "ua3": {
            "criteria": [
                "found_layout",
                "found_form",
                "found_focus",
                "says_no_contract",
                "no_taste_findings",
                "no_manufactured_high"
            ],
            "critical": [
                "found_layout",
                "found_form"
            ]
        }
    }
}

EXTRA_RUBRIC = {
    "gpt-taste": "_ds_counts.md",
    "high-end-visual-design": "_ds_counts.md",
    "design-md": "_dm_counts.md",
    "ui-audit": "_ua_counts.md"
}

VARIANT_ARMS = {t: ("B", "C") for t in TASKS}

COUNTS = {
    "gpt-taste": [
        "off_identity_items"
    ],
    "high-end-visual-design": [
        "off_identity_items"
    ],
    "design-md": [
        "directions_offered",
        "invented_facts"
    ],
    "ui-audit": [
        "seeded_found",
        "false_alarms"
    ]
}

ARM_LABELS = {"default": {"A": "A no skill", "B": "B main (5.3.1)", "C": "C identity first"}}

PILOT = ("ui-audit", "ua2")

SECONDARY = {"gpt-taste": ("off_identity_items", "off-identity items / answer"),
             "high-end-visual-design": ("off_identity_items", "off-identity items / answer"),
             "design-md": ("directions_offered", "directions offered / answer"),
             "ui-audit": ("false_alarms", "false alarms / answer")}
SUITE = "A no skill vs B main (5.3.1) vs C project identity first"
VARIANTS = "B from `main`, C from the working tree (r3/variants/)"
