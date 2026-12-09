# 036 Look (subskills/07-look) — v2: **Riso** (owner changed the look 2026-11-09; was Flat-vector)
Beat needs: four glass shapes that must read instantly at 360 px (coupe, rocks, highball, wine glass), four drinks with true colours
(coffee-brown Espresso Martini with cream foam, Negroni red, clear fizzy G&T, Spritz orange), ice vs no ice, a hand on a stem.
Feeling: a crisp "cheat sheet" zine page — a rule and four proofs. Comparison + objects (matrix rows "Rankings, lists" → Riso first).
| Criterion | Weight | Flat-vector | **Riso (3-ink, owner pick)** | Papercraft |
|---|---|---|---|---|
| Clarity (four silhouettes, ice, drink colours at 360 px) | 3 | 5 | 4 (three inks chosen FOR the drinks — see below; fixes the 011 two-ink lesson) | 3 |
| Element feasibility (Seedream glass, ice, foam, bubbles) | 3 | 5 | 4 (018 proved Seedream riso cut-outs) | 2 |
| Emotional fit (crisp cheat sheet) | 2 | 5 | 5 (zine = list energy) | 4 |
| Hook power (four inky glasses snapping into register) | 2 | 4 | 5 | 3 |
| Freshness (last riso: 018) | 1 | 4 | 5 | 4 |
| Cost/time (10 paid stills, 0 clips) | 1 | 4 | 4 | 4 |
| Brand fit | 1 | 4 | 3 | 4 |
| **Total /65** | | 60 | **57** | 40 |
Chosen: **Risograph zine, three spot inks** (owner decision 2026-11-09). Risk: 018's pink + teal can't make coffee brown, Negroni red or
Spritz orange → the inks are re-picked for the drinks.

## Ink recipe (three spot inks + overprint)
| ink | hex | carries |
|---|---|---|
| bright red | #E8412C | Negroni, the "rule" tags, stressed caption word |
| warm orange | #FF8A1E | Aperol Spritz, orange peel/slice; red + orange overprint = deep Negroni red |
| medium blue | #2F5DA8 | glass outlines, ice, tonic, the stems; red + blue overprint = **deep coffee brown #4A2A26** (the Espresso Martini) |
| paper | #F4ECDB | off-white uncoated ground; cream foam = bare paper with a thin orange halftone |
Overprint (multiply): red × orange = #D8381F (Negroni), red × blue = #4A2A26 (coffee), orange × blue = olive (avoid: no lime-green confusion).

## Recipe (07 §4.10 / visual-worlds §6.6)
- Prompt prefix (verbatim): `Risograph print zine illustration, three spot inks bright red, warm orange and medium blue on off-white uncoated paper, overprint where red and blue overlap makes a deep coffee brown, visible misregistration, riso grain and halftone dots, bold simple shapes:`
- Cut-out props: body says "a single isolated object centred on plain off-white paper" (cut out with scripts/cutout.swift).
- Suffix on every prompt: `, no text, no labels, no letters, no lettering, no brand names, no logos, no borders, no people`. Every glass: `perfectly clean smooth glass rim, no salt, no sugar rim`.
- Type: Bricolage Grotesque 800, stretch 78 %, uppercase; tags single-ink (red / blue / orange blocks, multiply); headline two-ink wrap (blue + red offset shadow).
- Motion: `misreg` (layers start 16 px out of register and snap in on steps(3)), stamp tags, paper-feed jolt on beat cuts; grain boils at 12 fps.
- Captions: the riso ribbon (018): off-white pill, blue offset shadow, red active word.
- Sound: t1 + paper/stamp/glass foley; glass set-downs, ice drop, tonic fizz, wine-glass ring; sonic logo.
- Bitrate: riso grain → capped encode (crf 16, maxrate 20M).
- Risks: stray "9:16"/UI labels, letterbox bars, generated text (blank or regenerate), two inks only → Spritz/Negroni lose colour (check each still).

## Review fixes (independent review 8.1, 2026-11-09)
- Re-ink in code (no credits): the G&T lime (green, off-palette) recoloured to orange ink in img/el/highball-gt.png; the hand-stem coupe's red/orange rim
  recoloured to blue ink in img/el/hand-stem.png (the bowl stays "cool" while the voice says hands can't warm it). img/raw keeps the originals.
- Colour washes are blue ink only (no peach), eased sine.inOut 0.45–0.5 s, tied to beats: "no ice" → stem, Negroni on ice, the G&T line, the reveal.
- Floating bubble sprites dropped (read as a smudge). End card = logo only, as 029/030 (house rule; no wordmark).
