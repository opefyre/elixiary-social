# 025 pick-your-mood: master beat sheet v1 (script v1; times from the draft voice, vo/timeline.json)

Look (proposal, 07): **Cut-paper diorama** (07 §4.8, first use) — every beat is a lit paper shadow box: visible cut edges,
real cast shadows between layers, warm side light; paper cream, terracotta, deep red, olive and ochre, plus one night-blue
for the dark boxes. Type: Archivo 800 on cream paper tabs with a real shadow; motion `tab` (rotateX −85 → 0, back.out 1.8),
the box turns ±3°, a warm light sweep on each reveal. Captions: new **paper-tab rail** (verbatim, on the word stamps).
Music t3 (upbeat, 107.7 BPM). Voice af_heart + presets. 0 clips. ~36.3 s.
Every drink, bottle and prop is a free web-UI cut-paper still → `scripts/cutout.swift`; tabs and labels are type in code.
The ending uses a real capture of elixiary.com (mood box) inside a paper phone frame — no generated UI.

Arc: amusement (noon vs night) → curiosity (which is mine?) → recognition (sunny afternoon) → calm (slow evening) →
**peak 1: energy — big night out** → **peak 2: surprise — named after a cannon** → warmth (rainy night) → satisfaction
(your mood, made).

| # | t | Job | Line | Viewer learns | Emotion | Energy | Speed | Pitch | Gap before | Picture (focal element) | Camera / transition | Music | SFX | Peak / re-hook |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| s01 | 0.10–1.90 | hook | Spritz at noon, Negroni at *night*. | drinks belong to moments | amusement | 4 | 1.00 | +1 | — | frame 0: one shadow box: a paper sun slides down behind a paper skyline and flips into a moon; on the sill a Spritz swaps for a Negroni (slide-out/slide-in on "Negroni"); text EVERY MOOD HAS A DRINK; tabs SPRITZ / NEGRONI | slow push from frame 0 | OFF → ENTERS on "night" end (1.9 s) | **ice into the Spritz glass at 0.05 s**; paper slide on the swap | hook spike |
| s02 | 2.15–4.92 (+0.8 hold) | foreshadow + pick | Pick your mood, and I'll tell you which drink fits, and *why*. | the game: pick a mood | curiosity | 3 | 0.97 | +0.5 | 0.25 | pull back: five paper tabs pop up in a row (stagger 0.12 s), each over a glass covered by a paper napkin: SUNNY AFTERNOON · SLOW EVENING · BIG NIGHT OUT · GOOD NEWS · RAINY NIGHT, numbers 1–5; text PICK YOUR MOOD; **0.8 s hold** | pull back, then hold still (the hold is the pick) | SPARSE | five soft paper taps (one per tab, quiet) | re-hook 1 (2.2 s) |
| s03 | 5.72–9.91 | reveal 1 | A sunny afternoon calls for a Spritz: bitter orange, bubbles and *ice*. | Spritz = bubbles, bitter orange | recognition | 3 | 0.97 | 0 | 0.80 | tab 1 opens (rotateX) into a sunny terrace box; the napkin lifts off the Spritz in a wine glass; tabs pop at their words: BITTER ORANGE (orange slice + blank bottle), BUBBLES, ICE | push into box 1 (the tab carries the cut) | BED | fizz + ice clink (texture) | re-hook 2 (5.7 s) |
| s04 | 10.21–15.59 | reveal 2 | A slow evening is a Negroni: gin, vermouth and Campari, bitter enough to sip *slowly*. | Negroni = bitter, sipped slowly | calm | 2 | 0.95 | −1 | 0.30 | dusk window box (amber lamp); the Negroni in a rocks glass, orange half-slice; three blank bottles tab GIN · VERMOUTH · CAMPARI; on "slowly" a paper clock's hand slows | truck right to box 2 (paper sun sets in the window) | THIN (softer, filtered) | barspoon stir on ice (texture) | re-hook 3 (10.2 s) |
| s05 | 15.89–21.00 | reveal 3 | A big night out means an Espresso Martini: vodka, coffee liqueur and fresh *espresso*. | Espresso Martini = real espresso | energy | 4 | 0.98 | +1 | 0.30 | city-at-night box: paper skyline, lit windows, a paper disco-light; the Espresso Martini (three beans); tabs VODKA · COFFEE LIQUEUR · ESPRESSO (small cup) | whip-truck to box 3 + scale kick on "night out" | **LIFT** (new layer, full drums) | **shaker rattle** (accent) on "Martini" | **peak 1** (44–58 %) |
| s06 | 21.35–26.70 | reveal 4 | Good news gets a French 75: gin, lemon and Champagne, named after a *cannon*. | French 75 = Champagne; named after a WWI field gun | surprise | 5 (low, slower) | 0.90 | −0.5 | 0.35 | confetti box: paper bunting; the French 75 in a flute; tabs GIN · LEMON · CHAMPAGNE; on "cannon" a small paper field gun rolls in and fires a burst of paper confetti across the box; tab NAMED AFTER A WWI CANNON (held 2 s) | push on the flute, then the gun enters left | THIN on "good news" (anticipation) → FULL on "cannon" | **hero: cork pop + confetti burst** on "cannon" | **peak 2** (73 %) |
| s07 | 27.05–31.36 | reveal 5 | A rainy night is a Hot Toddy: whisky, honey and lemon in hot *water*. | Hot Toddy = hot water | warmth | 2 | 0.92 | −1 | 0.35 | rainy window box, paper rain strips falling; the Hot Toddy steaming in a glass mug, lemon wheel; tabs WHISKY · HONEY · LEMON; a paper kettle pours on "hot water" | truck to box 5 (rain carries the cut) | BED (warm, lower) | rain on glass + kettle pour (texture) | re-hook 4 (27 s) |
| s08 | 31.71–34.88 | button (app CTA) | Mood not on the list? Tell *Elixiary*, and it makes your drink. | any mood → Elixiary makes it | satisfaction | 3 | 0.95 | 0 | 0.35 | a paper-framed phone slides up: the REAL elixiary.com hero ("Describe a feeling. We craft the drink.") and mood box, a mood typing in ("rainy Sunday, good news"); logo; the box returns to the sun/moon frame-0 image | push into the phone, settle | FULL → HARD OUT | typing (light texture); **sonic logo** (logo-a-clink) after the last word | loop to frame 0 |

Checks (06 §2–3): hook spike + two peaks (peak 1 44–58 %, peak 2 73 %) + a small lift at the button ✔ · re-hooks every
≤ 5.5 s (each new box = picture + mood word + its own sound) ✔ · music state changes every 3–6 s, no STOP ✔ · THIN → FULL
swell into the reveal; the hero SFX on "cannon" ✔ · energies 4-3-3-2-4-5-2-3 (never the same three running) ✔ · no adjacent
beats with the same energy AND music state (s02 SPARSE / s03 BED) ✔ · presets only on hook, peaks and button ✔ · last image
echoes frame 0 ✔ · works muted (tabs + rail) ✔ · accents ≤ 3, all different (shaker, cork pop, logo) — the F05 "ting per
reveal" is replaced by a different real sound per box (anti-rule: no identical accent more than twice) ✔.
No coping moods; no health words; the cannon is a toy paper field gun firing confetti (playful, no weapon realism).
Assets (free web-UI cut-paper stills, "no text, no labels"; labels in code): 6 boxes (sun/moon skyline, sunny terrace, dusk
window, city night, confetti bunting, rainy window) · 5 drinks in their glasses (Spritz wine glass, Negroni rocks, Espresso
Martini coupe/martini, French 75 flute, Hot Toddy glass mug) · blank bottles ×6 (bitter orange aperitif, gin, vermouth,
red bitter, vodka, coffee liqueur), orange slice, ice, espresso cup, lemon, Champagne bottle, honey jar, kettle, paper field
gun, confetti, paper clock, paper phone frame. Real capture: elixiary.com hero at phone width (cookies declined).
Foley: library + ElevenLabs if missing (ice drop, fizz, stir, shaker, cork pop + confetti, rain on glass, kettle pour, typing).
