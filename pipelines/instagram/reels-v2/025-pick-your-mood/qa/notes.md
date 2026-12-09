# 025 pick-your-mood — QA notes
## Opening (first 6.6 s) — 2026-10-27
Built first for the new-format check. Fixed: frame 0 rendered blank (layers starting at 0 now carry visibility:visible);
the whole picture ran +0.18 s late (a caption at a negative time made GSAP shift the timeline; positions clamped ≥ 0);
box changes flashed the black root (outgoing box stays up under the incoming plate); a 2 s static pick → roulette bounce.
S2 −0.9 dBTP → mix.py --tp −2.0 (AAC adds ~0.6 dB) → −1.3/−1.9.
## Full reel v1 (34.8 s)
Gates: delivery ALL PASS · AU3/AU4/VA4 FAILED first (no dip before the reveal, loudest 3 s at 45 %, reveal not lower) →
reveal voiced as its own take s06b "named after a cannon." (same words, 0.42 s designed pause, −2.5 st, 0.84×), LIFT −17,
FULL held 0.9 s into s07, shaker −15 → AU1–AU6 + VA1/VA3–VA5 ALL PASS (dip 22.7 s, lift 2.5 LU, loudest 3 s at 70 %) ·
P1 FAILED (5.25 s hold on the dusk beat) → camera moves on four beats (push to the bottles named, glide to the drink) →
PASS (longest 2.75 s, 41 % changing) · T1 PASS (WER 0.01: "whisky" heard "whiskey").
Independent finished-reel review: **7.3 FAIL** — cannon reveal on screen 0.45 s; flute, bottles and cannon floating over the
roofs; confetti over the flute; broken whisky label; captions over the website in the phone; a stale caption into the
ending; HOT WATER past x 940; (nice) no contact shadows, top-down Espresso Martini, ICE on the lemon tree, heads at x 70,
grey-on-grey inactive caption words, tiny logo.
## v2 → 8.2 FAIL; v3 → **8.7 PASS**
v2: reveal holds ≥ 1.7 s (gap before s07 0.60 s, other gaps trimmed); paper ledge in front of the midnight town (free web
image, cropped to its top + trim); flute left, bottles right, confetti fired up-right away from the flute; new whisky and a
side-view Espresso Martini (free); display type "TELL ELIXIARY, / IT MAKES YOUR DRINK" over the phone so the rail hides;
contact shadows; heads x 90; inactive words 70 %; logo 210 px centred.
v3: captions clamp to the next spoken line's cut (the ending's captions are hidden, so the old clamp never fired); objects
wait until their box has slid in (phone flash); cannon wheels on the ledge; ledge to the frame bottom; ICE on the rim.
Final polish (reviewer nice-to-haves): the cannon rolls a shorter way behind the flute; the phone rises in 0.24 s.
Not changed: hook text NO NEGRONI BEFORE SUNSET (owner-approved frame 0); pick glasses ~200 px (five across the shelf);
no frame-0 echo at the end (it ends on the real app + logo).
Final gates: D1 D3 P0 D7 S1 (−14.1 LUFS) S2 (−1.8 dBTP) S5 ALL PASS · AU1–AU6 VA1 VA3–VA5 ALL PASS · P1 PASS (2.75 s,
41 %) · T1 PASS (WER 0.01) · 0 credits (27 free web-UI images, 4 ElevenLabs SFX).
L1: no human listen yet — the owner's ear decides ("Spritz", "Campari", "Elixiary").
