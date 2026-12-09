# 022 daiquiri-build: master beat sheet v2 (hook OWNER-CHOSEN "Never put ice in a Daiquiri glass."; re-timed from vo/timeline.json)
Look: photoreal bar macro (look.md). Voice Emma (bf_emma). Music: whisper-thin t2 bed (vibraphone + brushed snare) or none — the FOLEY is the rhythm.
Mix: narration always on top (music ≥ 15 LU under the voice, AU7); foley ≥ 6 LU under the voice under words, up to voice level in the gaps.

| # | t | Job | Line | Emotion | Energy | Picture | Music | Foley (role) | Gap before | Peak |
|---|---|---|---|---|---|---|---|---|---|---|
| s01 | 0.10–2.01 | hook | Never put ice in a Daiquiri glass. | jolt | 4 | frame 0: a hand tips a coupe and the ice cubes clatter out onto the bar (moving from 0.0); text NO ICE by 0.3 s | OFF | ice clatter on wood at 0.00–0.6 (hook event, accent) | — | hook spike |
| s02 | 2.36–4.75 | foreshadow | The cold comes from the shaker, not the glass. | intrigue | 2 | the steel tin lands next to the empty coupe; chip THE SHAKER | ENTERS (thin) | tin set down hard on wood (texture) | 0.35 | re-hook |
| s03 | 5.50–9.16 | step 1 | Pour two ounces of white rum, then three quarters of fresh lime. | focus | 3 | jigger pour → lime pour; chips 2 OZ / ¾ OZ | BED | rum glug in the gap (4.8–5.5), lime squeeze under "lime" (texture) | 0.75 | — |
| s04 | 9.81–13.26 | step 2 | Add three quarters of simple syrup, then fill the tin with ice. | anticipation | 2 | syrup pour → ice tumbles into the TIN | THIN | ice cascade into the tin (accent, 12.8–13.9 s, rings into the gap) | 0.65 | re-hook (sound) |
| s05 | 14.01–16.44 | the turn | Now shake it hard, until the tin is ice cold. | energy | 5 | **KLING K1** shake, macro, tin frosting | LIFT | the shake: rhythmic ice rattle ×8, fills 13.9–17.2 (HERO texture, the ASMR moment) | 0.75 | **peak 1** |
| s06 | 17.24–20.41 | reveal | Then strain it, straight from the tin, into a chilled glass. | satisfaction | 3 low/slow | **KLING K2** strain into a frosted coupe; CHILLED GLASS | swell in the 0.8 s gap → FULL (thin under words) | tin crack-open + fine strain trickle (hero SFX ±1 s of "chilled glass") | 0.80 | **peak 2** |
| s07 | 20.91–23.35 | button | The ice stays in the tin, never in the glass. | amusement | 3 | the finished coupe, no ice, beside the tin of spent ice (loop-back to frame 0); logo | HARD OUT | spent ice rattled in the tin at 20.5; sonic logo after "glass" (23.45) | 0.50 | lift |
Checks: energies 4-2-3-2-5-3-3 (never 3 in a row); picture change every 1.2–3 s (each pour/step a cut); music state changes ~every 6 s; no music
before the first word; one hero foley (the shake), accents all different (ice clatter on wood, ice cascade into the tin, crack-open); voice gaps ≤ 0.8 s are foley-filled (designed, not dead air);
end 23.35 → logo → cut ≤ 24.75 s; the last image echoes frame 0 (the coupe, the ice).
Foley sources: ElevenLabs SFX (allowed) or free library recordings — real bar sounds only (no whooshes/pops/beeps).

## Assets (free web-UI stills, prefix from look.md; nothing generated yet)
| id | beat | prompt (after the prefix) |
|---|---|---|
| pl/frame0 | s01 | a hand tipping a frosted coupe so ice cubes spill out onto the bar, cubes frozen mid-fall (two states: tipping / emptied) |
| el/tin-coupe | s02 | a steel shaker tin standing next to an empty frosted coupe |
| el/pour-rum | s03 | a steel jigger pouring clear rum into an open steel shaker tin, splash frozen mid-air |
| el/pour-lime | s03 | fresh lime juice pouring from a jigger into the same tin |
| el/pour-syrup | s04 | clear syrup pouring from a jigger into the tin |
| el/ice | s04 | ice cubes tumbling into the open tin, frozen mid-fall |
| el/final | s07 | a frosted coupe of pale cloudy lime-green Daiquiri with no ice, beside an open steel tin of spent ice |
| **K1 start** | s05 | hands in a dark apron holding a sealed two-piece steel shaker at chest height, frost forming on the tin |
| **K2 start** | s06 | a fine strainer over a frosted coupe, a steel tin tilted above it, first stream of pale lime-green liquid |
Clips (NEED OWNER APPROVAL, 15 credits = 2 × kling3_0 pro 5 s silent, program cap log `research/experiment-credits.md`):
K1 "hands shake the tin hard in a steady rhythm, frost spreads across the steel, camera locked" · K2 "liquid streams through the strainer and fills the coupe, fine ice flecks settle on top, camera locked".
Fallback if not approved or stuck > 30 min: animated stills (shake = still + 8 Hz offset jitter synced to the rattle; strain = two-state stills + pour mask).
