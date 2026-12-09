# Script review (QA SC2, independent reviewer, fresh context, told to find waste)

## v1 (8 lines) — 2026-10-26 — FAIL
- b02 "Both start as the same plain spirit" restated the hook; b07 proves it again → a fact said three times. Cut.
- b04 "But by law, it must…": "But" contrasted with b02, not b03 (no contrast after the pine line); "it" ambiguous
  (gin / the rule / the spirit). → "By law, gin must taste mainly of juniper."
- Kept with reasons: "juniper" is the topic and explained; "mainly" matches the law ("predominantly"); "berries" twice in
  b05 is deliberate; "Gin or vodka tonight?" acceptable only as the end CTA (also a callback).
Applied → v2 (7 lines, 53 words). waste_check.py v2: 0 flags.

## v2 (7 lines) — FAIL
- b05 "full of the same scent as pine": wordy (5 words for "smells like") and overstates ("same scent") → "From an evergreen
  that smells like pine." (Accepted.)
- b06 "Take the juniper out, and you're back to vodka" re-stated b01+b03 outside the button; "and" filler → the callback
  moves into the button: "Lose the juniper, it's vodka." (Accepted.)
- b07 "Gin or vodka tonight?" called mood padding; proposed a bare "Ask Elixiary". Partly accepted: the question is gone, but
  a bare "Ask Elixiary" tells a stranger nothing → "Ask Elixiary what to mix." (states the use, no question).
Applied → v3 (7 breath lines, 43 words). waste_check.py v3: 0 flags.

## v3 — FAIL
- b05 "From an evergreen that smells like pine": circular to a one-time listener (pine is an evergreen) and a fragment
  hanging on b04 → b04 "Juniper berries aren't berries." + b05 "They're cones that smell like pine." (Accepted; "evergreen"
  dropped, no new facts.)
- b07 "Ask Elixiary what to mix": a stranger doesn't know Elixiary is an app; "mix" has no object → "Ask the Elixiary app
  what to mix with gin." (Accepted.)
- Passed: b01–b04 (v3 wording) and b06 (callback allowed); no hedges, filler or mid-reel asks; one proper noun.
Applied → v4.

## v4 — PASS (fresh reviewer, 2026-10-26)
Every line has one job; both loops (rule, pine) closed; no fluff, hedges, filler, padding or mid-reel asks; one proper noun;
only the allowed callback repeats. Noted risk (not a breach): "cones that smell like pine" could be heard as "pine cones" —
the picture (a juniper berry opening into scales beside a pine branch) must make the difference clear.
waste_check.py v4: 0 flags. SC2 (script stage): PASS. Re-run on the final-mix transcript at QA.

## v5 (rewritten as one story after the owner's 2/10, 2026-10-26) — story PASS, waste FAIL (minor) → fixed
Reviewer's point as heard: "Gin is vodka flavoured with a tree — juniper, which by law must be the strongest taste."
Story: one point ✔, lines follow each other and can't be shuffled ✔, one question hook → payoff ✔; rule (d) broken at the
end (four short sentences in a row) → b10 merged into one line ("So yes, gin is flavoured vodka: flavoured with a tree.").
Waste: "small" (b06) and "little" (b07) cut. Everything else clean; spirit/evergreen pass the show-the-word test.
waste_check.py: 0 flags. Re-run SC2/SC3 on the final-mix transcript at QA.
