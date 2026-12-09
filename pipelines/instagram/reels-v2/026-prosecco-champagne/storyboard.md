# 026 prosecco-champagne: master beat sheet v1
Look: **Soft 3D clay** (07 §4.5, series look). Voice Kokoro af_bella (owner 2026-11-09). Music t1. Mix: the music ride (narration on top; swells only in gaps).

| # | t | Job | Line | Learns | Emotion | Energy | Speed | Gap before | Picture | Camera | Music | SFX | Peak |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| s01 | 0.10–2.11 | hook (OWNER-CHOSEN) | Never make an Aperol Spritz with Champagne. | the claim | jolt | 4 | 1.08 | — | frame 0: clay Spritz centre; Champagne bottle tilts in, cork flies (moving); pills APEROL SPRITZ / NEVER CHAMPAGNE | slight push in | OFF → ENTERS after the hook | cork pop (t 0.05) | hook spike |
| s02 | 2.41–4.54 | foreshadow | It all comes down to where the bubbles are made. | the one question | curiosity | 3 | 0.97 | 0.30 | split: Champagne bottle L, Prosecco bottle R, bubble streams rising | pull out to two-shot | BED | soft fizz texture | re-hook |
| s03 | 4.94–10.39 | THEREFORE 1 | French Champagne makes its bubbles inside each bottle, then rests on the yeast for over a year. | bottle method, 15 months | understanding | 2 | 0.95 | 0.40 | push into the left bottle: cut-away with bubbles + yeast at the bottom; pills FRANCE · IN THE BOTTLE · 15 MONTHS (each on its word) | slow push L | BED (thin under dense line) | bottle clink on "bottle" | — |
| s04 | 10.69–12.34 | result | So it tastes of bread and toast. | flavour A | recognition | 2 | 0.92 | 0.30 | clay bread + toast slice pop beside the bottle | hold + pop | BED | toast crunch (soft) | — |
| s05 | 12.84–16.70 | BUT | But Italian Prosecco makes its bubbles in one big steel tank, fast. | tank method | surprise | 4 | 0.97 | 0.50 | whip to the right: big steel tank, bubbles surge; pills ITALY · IN A TANK | whip-pan R | LIFT | steel tank thunk + fizz rush | **peak 1** |
| s06 | 17.00–19.19 | result | So it tastes fresh, like pear and apple. | flavour B | delight | 3 | 0.95 | 0.30 | pear + green apple bounce in beside the Prosecco bottle | gentle push | LIFT → THIN | clay bounce | re-hook |
| s07 | 19.69–22.63 | reveal | That's why an Aperol Spritz is three parts Prosecco. | the usable rule | satisfaction | 5 (low, slow) | 0.88 | 0.50 (swell in gap) | Prosecco pours into the Spritz; pills 3 PROSECCO · 2 APEROL · 1 SODA | push to Spritz (echo frame 0) | THIN → FULL in the 0.6 s gap | hero: pour + ice crackle | **peak 2** |
| s08 | 23.08–24.64 | button | Save the Champagne for the toast. | when Champagne fits | amusement | 3 | 0.95 | 0.45 | two Champagne flutes clink above the Spritz; Elixiary logo | settle | FULL → HARD OUT | flute clink → sonic logo | end |
Change rate: a picture event every 1.2–2.5 s (each pill/prop on its word). Silence: none; swell only in the gap before s07.
Energies never 3× the same; adjacent beats differ in emotion. Clips: 0. Last frame echoes frame 0 (Spritz centre).

## Free asset list (Higgsfield web UI, Unlimited, 0 credits → cutout.swift). Every prompt = PREFIX + body + SUFFIX
PREFIX: `Soft 3D clay render in a Blender style, smooth matte plasticine materials with subtle fingerprints, rounded friendly shapes, soft studio light, pastel blush pink background, gentle shadows:`
SUFFIX: `, single object, centered, no text, no labels, no people, no characters, isolated on plain background`
| id | for | body (between prefix and suffix) |
|---|---|---|
| pl_set | all | an empty blush pink tabletop set with a soft curved backdrop, nothing on it (no SUFFIX "single object") |
| el_spritz | s01, s07, s08 | a large wine glass Aperol Spritz, bright orange drink with clear ice cubes and an orange slice, tiny bubbles, perfectly clean smooth glass rim |
| el_spritz_empty | s07 | the same large wine glass with only ice cubes and an orange slice, empty, perfectly clean smooth glass rim |
| el_champ | s01, s02, s03 | a Champagne bottle in dark green clay with a gold foil neck, blank label, standing upright |
| el_champ_pop | s01 | a Champagne bottle in dark green clay tilted 30 degrees with its cork flying off and a small burst of foam, blank label |
| el_champ_cut | s03 | a cut-away Champagne bottle in dark green clay showing pale gold wine inside, tiny bubbles rising and a thin layer of cream yeast sediment along the bottom, blank label |
| el_prosecco | s02, s05, s06 | a Prosecco bottle in light green clay with a pale cream foil neck, blank label, standing upright |
| el_tank | s05 | a big round stainless steel wine fermentation tank in silver-grey clay with a small round hatch and valve, cut-away window showing pale wine full of bubbles |
| el_bread | s04 | a small rustic loaf of bread in golden-brown clay |
| el_toast | s04 | a single slice of toast in golden-brown clay with darker edges |
| el_pear | s06 | a ripe yellow-green pear in clay with a small leaf |
| el_apple | s06 | a green apple in clay with a small leaf |
| el_pour | s07 | a light green Prosecco bottle tilted, pouring a pale gold stream with bubbles, blank label |
| el_flutes | s08 | two Champagne flutes with pale gold sparkling wine clinking together at an angle, perfectly clean smooth glass rim |
Pills (APEROL SPRITZ, ✕ CHAMPAGNE, FRANCE, ITALY, IN THE BOTTLE, IN A TANK, 15 MONTHS, 3 · 2 · 1) = type in code (allowed). Bubbles = small clay particle sprites from el_champ_cut, not code-drawn objects.
