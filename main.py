#!/usr/bin/env python3
"""
Wi-Fi Drops at 99 Percent — make.fun competition entry.
Generates one router-excuse line and writes it to MAKEFUN_OUTPUT_DIR/entry.txt
(or /output/entry.txt as fallback), asserting single-line 1–180 char validity.
"""

import os

# ── The line ────────────────────────────────────────────────────────────────
# The router has kept receipts: six years, password 'admin', never updated,
# ignored unless angry — and at 99% the owner finally touches it only to
# unplug it.  The betrayal lands in the final clause: "I leave first" — deadpan,
# not apologetic, not explanatory.  Sidesteps: bills, microwave, "sorry",
# buffering puns, and any device that explains its own joke.
EXCUSE = (
    "Six years I kept your games alive from behind the TV, "
    "password 'admin', and at 99% you pull the plug without a word. "
    "I leave first."
)

# ── Guardrails ──────────────────────────────────────────────────────────────
assert 1 <= len(EXCUSE) <= 180, (
    f"Line length {len(EXCUSE)} outside valid range 1–180: {EXCUSE!r}"
)
assert "\n" not in EXCUSE and "\r" not in EXCUSE, (
    "Line must be exactly one line — no newlines allowed: " + repr(EXCUSE)
)
assert EXCUSE.strip() == EXCUSE, (
    "Line must not be only whitespace — strip both ends: " + repr(EXCUSE)
)

# ── Output path ─────────────────────────────────────────────────────────────
output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
output_path = os.path.join(output_dir, "entry.txt")
os.makedirs(output_dir, exist_ok=True)

with open(output_path, "w", encoding="utf-8") as fh:
    fh.write(EXCUSE)

# ── Verify roundtrip ────────────────────────────────────────────────────────
written = open(output_path, encoding="utf-8").read()
assert written == EXCUSE, (
    f"Roundtrip mismatch.\n  Wrote:  {EXCUSE!r}\n  Read:   {written!r}"
)
print(f"OK  wrote {len(EXCUSE)} chars → {output_path}")
