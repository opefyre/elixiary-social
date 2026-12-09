# 022 daiquiri-build: "Never put ice in a Daiquiri glass." (v2, hook OWNER-CHOSEN 2026-11-02; script for approval)
Format: ASMR build WITH narration (matrix said no VO; overridden by the 006 rule — see brief) · draft read 24.75 s (speech 0.10–23.35 s)
· Voice Emma (bf_emma, Kokoro presets) · Goal: save.
**One plan:** the verdict (no ice in the glass) → where the cold comes from (the shaker) → build it → shake → strain into a chilled glass → callback.
**One point:** "A Daiquiri gets its cold from the shaker, so the ice stays in the tin and never goes in the glass."
v1 → v2: the owner chose H6 as the hook; the blender lines (s01, s02, s07) no longer fitted. s02 now sets up the payoff (the cold comes from the shaker), s06 no longer repeats the hook, and s07 calls back to it. The build steps s03–s05 are unchanged.

## Read as one paragraph
Never put ice in a Daiquiri glass. The cold comes from the shaker, not the glass. Pour two ounces of white rum, then three quarters of fresh lime. Add three quarters of simple syrup, then fill the tin with ice. Now shake it hard, until the tin is ice cold. Then strain it, straight from the tin, into a chilled glass. The ice stays in the tin, never in the glass.

## Hooks (Kokoro bf_emma, speed 1.05, first word at 0.10 s; vo/hooks/timing.json)
| # | Spoken (*stress*) | Text | Family / library | Stress at | Ends | Score | Note |
|---|---|---|---|---|---|---|---|
| H1 (was recommended) | Never make a Daiquiri in a *blender*. | NEVER BLEND IT | B correction · house "Never…" order (formulas H-order) | 1.39 s | 1.69 s | 88 | named drink + absolute order; the script pays it (the shaken build) and calls back |
| H2 | A real Daiquiri has *three* ingredients. | 3 INGREDIENTS | A information · T14 spec/number | 1.16 s | 2.00 s | 79 | at the 2.0 s limit; less tension (no verdict word) |
| H3 | Stop *freezing* your Daiquiri. | NOT A SLUSHIE | D viewer-centred · "Stop…" order | 0.35 s | 1.39 s | 84 | fastest; "freezing" is half-wrong (it IS ice cold) — weaker payoff fit |
| H4 | Why is a real Daiquiri never *frozen*? | WHY NEVER FROZEN? | A curiosity · owner short-question form (014) | 1.46 s | 1.80 s | 82 | the approved "why…?" form; this is a recipe reel, not a ritual reel |
| H5 | The Daiquiri was never a *slushie*. | NEVER A SLUSHIE | C story/time · T02 myth-bust | 1.29 s | 1.75 s | 80 | "slushie" is US slang for non-natives; whisper misheard "Daiquiri" in this take |
| **H6 — OWNER-CHOSEN (2026-11-02)** | Never put *ice* in a Daiquiri glass. | NO ICE | E visual/sensory · order | 0.54 s | 1.90 s (word stamp; voiced-span end 2.01 s) | 74 → owner pick | the script is rewritten so it pays this hook; the tin-vs-glass contrast is now the point (s02, s07) |
Scores (100, 04 §5), H1: speed 5/5 (20) · gap 4 (12) · alignment 5 (15) · contrast 5 (10) · specificity 4 (8) · relevance 5 (10) · payoff 4 (8) · clarity 5 (5) · send 0 → 88 (send power 0: a recipe saves, it rarely sends).
Gates: all pass (named drink in the first 3 words except H6 (word 6); no banned opener; ≤ 8 words; ends ≤ 2.0 s).
Pre-post tests (H1, H3): delete-first-second fails for both (good); muted 1 s: frame 0 blender vs coupe + NEVER BLEND IT reads; audio-only OK.

VA1 note: the s01 take's last word ends at 1.90 s (whisper) and its voiced span ends at 2.01 s (−40 dB energy, release tail). 0.01 s over the 2.0 s limit: a VA1 exception by the owner's hook, as for 009, 010 and 019.

## Lines
| id | t (s) | Line (*stress*) | Show | Job | Claim |
|---|---|---|---|---|---|
| s01 | 0.10–2.01 | Never put *ice* in a Daiquiri glass. | frame 0: a hand tips a coupe and ice cubes clatter out onto the bar (moving); NO ICE | hook (OWNER-CHOSEN) | C2 |
| s02 | 2.36–4.75 | The cold comes from the *shaker*, not the glass. | the steel shaker tin set down hard next to the empty coupe; chip THE SHAKER | foreshadow | C2 C4 |
| s03 | 5.50–9.16 | Pour two ounces of white rum, then three quarters of fresh *lime*. | jigger pour into the tin (still pair, cut on pour sound); chips 2 OZ / 60 ML → ¾ OZ / 20 ML | THEREFORE step 1 | C3 |
| s04 | 9.81–13.26 | Add three quarters of simple syrup, then fill the tin with *ice*. | syrup pour still; ice tumbling into the TIN (not the glass); chip ¾ OZ SYRUP | THEREFORE step 2 | C3 C4 |
| s05 | 14.01–16.44 | Now shake it *hard*, until the tin is ice cold. | **KLING K1**: hands shake a frosting tin, macro; chip SHAKE HARD | the turn / peak 1 | C4 |
| s06 | 17.24–20.41 | Then strain it, straight from the tin, into a chilled *glass*. | **KLING K2**: strain into a frosted coupe, pale cloudy-green drink; CHILLED GLASS | reveal / peak 2 | C2 C4 |
| s07 | 20.91–23.35 | The ice stays in the tin, *never* in the glass. | the finished coupe, no ice, beside the tin of spent ice (loop-back to frame 0); logo | button (callback) | C2 C4 |

## Waste and story audit
| id | job | viewer gains | kept because |
|---|---|---|---|
| s01 | hook | an order about a drink they know | the owner's hook |
| s02 | foreshadow | where the cold comes from (the shaker) | sets up the build and the payoff |
| s03 | step 1 | rum + lime amounts | save value |
| s04 | step 2 | syrup amount + ice in the tin | save value; the ice goes in the tin |
| s05 | the turn | the shake is what makes it cold | pays "the cold comes from the shaker" |
| s06 | reveal | serve it from the tin into a chilled glass | the usable payoff of the hook |
| s07 | button | callback: ice in the tin, never the glass | closes the loop |
waste_check.py (v2): 0 flags (7 lines, 71 words). Sentences under 6 words: 0. Proper nouns: Daiquiri (1). Seam test: pass ("glass." → "The"; "lime." → "Add"; "ice." → "Now"; "glass." → "The").
s07 repeats the hook's idea on purpose: it's the callback the button allows (05 §6). "Glass" is said 4 times, but each line uses it in a different role (hook, the contrast, the payoff, the callback). "Simple syrup", "tin" and "shaker" are shown on screen.
