# 034 citrus-peel: master beat sheet v2 — APPROVED 2026-11-09 (H4, no clip)
Look: **Aperitivo poster** (look.md). Voice bm_george (Kokoro presets). Music t1. Mix: the music ride (narration on top, ≥ 12 LU under the voice; swells only in gaps).
Times from the draft read (vo/timeline.json).

| # | t | Job | Line | Learns | Emotion | Energy | Speed | Pitch | Gap before | Picture (focal, method) | Camera / transition | Music | SFX | Peak? | Re-hook? |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| s01 | 0.00–2.18 | hook (OWNER-CHOSEN H4) | A Negroni's orange peel isn't decoration. | the peel has a job | curiosity | 4 | 1.24 | +1 | — | frame 0: el_negroni on black, el_peel twisting above it (paste-in already moving), mist starting; NEGRONI / NOT DECORATION | push-in | OFF → ENTERS after the hook | peel snap at 0.0 (first sound) | hook spike | — |
| s02 | 2.60–4.54 | foreshadow | Its skin is full of fragrant oil. | the peel holds oil | intrigue | 3 | 1.00 | +0.5 | 0.30 | el_peel_macro: close-up of orange skin, oil glands glinting; tag ORANGE OIL | hard cut to macro, slow drift | BED | soft skin squeak (texture) | — | ✓ (new picture + word) |
| s03 | 4.89–8.90 | THEREFORE | Squeeze the peel, skin side down, and a fine mist hits the drink. | how to express | understanding | 3 | 1.02 | 0 | 0.35 | el_hands_peel (coloured side down over the glass) → el_mist spray overlay fans to the surface; tag SKIN SIDE DOWN | cut to over-glass framing; mist animates in (or optional clip K1) | BED | **hero**: spritz/peel-squeeze on "mist" | — | — |
| s04 | 9.35–12.65 | BUT | But the oil doesn't sink: it floats right under your nose. | oil stays on top | surprise | 4 | 0.98 | +1 | 0.45 | el_glass_side: Negroni in profile, a bright orange layer on top; el_face_profile's nose enters above it | cut + tilt up from surface to nose | LIFT | glass tick (accent) | **peak 1** | ✓ |
| s05 | 13.00–17.30 | reveal | So you smell orange before you sip, and smell does much of the tasting. | aroma shapes taste | satisfaction / awe | 2 (low, slow) | 0.93 | −1.5 | 0.35 | el_sipper: poster figure lifting the Negroni, eyes closed, el_aroma_swirl rising to the nose | slow push; THIN → FULL swell after "sip" (in the gap) | THIN → FULL | soft inhale-free air swirl (texture), no SFX on words | **peak 2 (biggest)** | — |
| s06 | 17.90–20.17 | usable tip | Keep the white side toward you: it's bitter. | hold it right | recognition | 3 | 0.97 | 0 | 0.60 | split: el_peel_right (white side to camera) ✓ / el_peel_wrong ✕; tag WHITE = BITTER | hard cut, two panels paste in | BED | card slap on ✕ (accent) | — | ✓ |
| s07 | 20.72–23.61 | button | One squeeze, and your Negroni tastes brighter. | the result | satisfaction | 2 | 0.90 | −2 | 0.55 | loop-back to frame 0: el_negroni, one squeeze, mist, the drink glows brighter; logo | push-out to frame-0 framing | FULL → HARD OUT | glass set-down → sonic logo | button lift | end |
Change rate: a new picture every 1.5–3 s (each line = one cut + one in-beat move). Energies 4-3-3-4-2-3-2 (never three equal). Devices only on hook, BUT, reveal, button.

## Assets — free Higgsfield web-UI stills → scripts/cutout.swift (0 credits). Each prompt = prefix + body + suffix.
Prefix: `1920s Italian aperitivo advertising poster in the style of Leonetto Cappiello, a bold flat brightly coloured figure against a solid deep black background, vivid red, orange and ochre yellow, painterly stone-lithograph texture:`
Suffix: `, no signature, no text, no letters, no brand labels, no lemon, no border or margin, no people unless described`
| id | for | body (after the prefix) |
|---|---|---|
| el_negroni | s01, s04, s07 | a single Negroni in a short heavy rocks glass, deep ruby-red drink with one large clear ice cube, perfectly clean smooth glass rim, centred, bold flat shapes |
| el_peel | s01, s07 | a wide strip of bright orange peel twisting in mid-air, coloured skin facing down, thin white pith visible on top, single object |
| el_peel_macro | s02 | extreme close-up of orange skin texture with tiny round oil glands glistening, painted as bold lithograph dots, fills the frame |
| el_hands_peel | s03 | two elegant hands holding an orange peel by its edges, coloured skin facing down, bending it over the top of a short rocks glass of ruby-red Negroni, perfectly clean smooth glass rim, only hands and forearms in a black sleeve |
| el_mist | s03, s07 | a fine fan-shaped spray of tiny glowing orange droplets, like a perfume mist, on solid black, single element |
| el_glass_side | s04 | side view of a short rocks glass of ruby-red Negroni with a thin bright glossy orange layer floating on the very top surface, perfectly clean smooth glass rim |
| el_face_profile | s04 | the profile of an elegant 1920s woman's face from the nose down, eyes closed, leaning in to smell, bold flat colour, facing right |
| el_sipper | s05 | a bold flat elegant 1920s figure in a red dress lifting a short rocks glass of ruby-red Negroni toward her face, eyes closed, perfectly clean smooth glass rim |
| el_aroma_swirl | s05 | a single painterly swirl of orange aroma rising like a ribbon of smoke, on solid black, single element |
| el_peel_right | s06 | a hand holding an orange peel strip with the white pith side facing the viewer and the bright orange skin facing away, single object |
| el_peel_wrong | s06 | a hand holding an orange peel strip with the bright orange skin facing the viewer and the white pith facing away, single object |
Type, tags (NEGRONI, NOT DECORATION, ORANGE OIL, SKIN SIDE DOWN, WHITE = BITTER), ✓/✕ marks and the clay-ribbon captions = code (allowed).
Check every still: no stray lemons, no labels, no generated text, rim clean, the peel's colours on the correct side.

## Optional clip — DECLINED by the owner 2026-11-09 (build with the animated still)
K1 · s03 the squeeze + oil mist (the one real motion moment) · MiniMax H3 Max 768p · **12.5 credits** · start frame = el_hands_peel plate ·
prompt: "the hands slowly bend the orange peel, a fine glowing mist of orange oil sprays down onto the surface of the drink, subtle motion only, camera still".
Without it: el_mist animated as a particle-free scale/opacity fan from the peel (still image, motion in code) — acceptable, less real.
