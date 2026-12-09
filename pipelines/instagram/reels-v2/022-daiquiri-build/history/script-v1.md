# 022 daiquiri-build: "Never make a Daiquiri in a blender." (v1, for owner approval)
Format: ASMR build WITH narration (matrix said no VO; overridden by the 006 rule — see brief) · draft read 24.1 s (speech 0.10–22.69 s)
· Voice Emma (bf_emma, Kokoro presets) · Goal: save.
**One plan:** the verdict (never blend) → what the real one is (3 ingredients) → build it step by step → serve it straight up → callback.
**One point:** "A real Daiquiri is rum, lime and sugar, shaken hard and strained — no blender."

## Read as one paragraph
Never make a Daiquiri in a blender. The real one is only rum, lime and sugar. Pour two ounces of white rum, then three quarters of fresh lime. Add three quarters of simple syrup, then fill the tin with ice. Now shake it hard, until the tin is ice cold. Strain it into a chilled glass, with no ice in it. Three ingredients, and the blender stays shut.

## Hooks (Kokoro bf_emma, speed 1.05, first word at 0.10 s; vo/hooks/timing.json)
| # | Spoken (*stress*) | Text | Family / library | Stress at | Ends | Score | Note |
|---|---|---|---|---|---|---|---|
| **H1 (recommended)** | Never make a Daiquiri in a *blender*. | NEVER BLEND IT | B correction · house "Never…" order (formulas H-order) | 1.39 s | 1.69 s | 88 | named drink + absolute order; the script pays it (the shaken build) and calls back |
| H2 | A real Daiquiri has *three* ingredients. | 3 INGREDIENTS | A information · T14 spec/number | 1.16 s | 2.00 s | 79 | at the 2.0 s limit; less tension (no verdict word) |
| H3 | Stop *freezing* your Daiquiri. | NOT A SLUSHIE | D viewer-centred · "Stop…" order | 0.35 s | 1.39 s | 84 | fastest; "freezing" is half-wrong (it IS ice cold) — weaker payoff fit |
| H4 | Why is a real Daiquiri never *frozen*? | WHY NEVER FROZEN? | A curiosity · owner short-question form (014) | 1.46 s | 1.80 s | 82 | the approved "why…?" form; this is a recipe reel, not a ritual reel |
| H5 | The Daiquiri was never a *slushie*. | NEVER A SLUSHIE | C story/time · T02 myth-bust | 1.29 s | 1.75 s | 80 | "slushie" is US slang for non-natives; whisper misheard "Daiquiri" in this take |
| H6 | Never put *ice* in a Daiquiri glass. | NO ICE. EVER. | E visual/sensory · order | 0.51 s | 1.89 s | 74 | true (straight up) but small; confuses with "fill the tin with ice" |
Scores (100, 04 §5), H1: speed 5/5 (20) · gap 4 (12) · alignment 5 (15) · contrast 5 (10) · specificity 4 (8) · relevance 5 (10) · payoff 4 (8) · clarity 5 (5) · send 0 → 88 (send power 0: a recipe saves, it rarely sends).
Gates: all pass (named drink in the first 3 words except H6 (word 6); no banned opener; ≤ 8 words; ends ≤ 2.0 s).
Pre-post tests (H1, H3): delete-first-second fails for both (good); muted 1 s: frame 0 blender vs coupe + NEVER BLEND IT reads; audio-only OK.

## Lines
| id | t (s) | Line (*stress*) | Show | Job | Claim |
|---|---|---|---|---|---|
| s01 | 0.10–1.83 | Never make a Daiquiri in a *blender*. | frame 0: a blender of pink-white slush jolts to a stop (still + push, blender-whir foley cut dead) beside a clear coupe; NEVER BLEND IT | hook | C2 |
| s02 | 2.18–4.45 | The real one is only rum, lime and *sugar*. | three-object flat-lay on a dark bar: white rum bottle, halved limes, sugar syrup; labels RUM · LIME · SUGAR | foreshadow / AND | C1 |
| s03 | 5.20–8.86 | Pour two ounces of white rum, then three quarters of fresh *lime*. | jigger pour into the tin (still pair, cut on pour sound); chips 2 OZ / 60 ML → ¾ OZ / 20 ML | THEREFORE step 1 | C3 |
| s04 | 9.51–12.96 | Add three quarters of simple syrup, then fill the tin with *ice*. | syrup pour still; ice tumbling into the tin (still + foley); chip ¾ OZ SYRUP | THEREFORE step 2 | C3 C4 |
| s05 | 13.71–16.14 | Now shake it *hard*, until the tin is ice cold. | **KLING K1**: hands shake a frosting tin, macro; chip SHAKE HARD | BUT/peak 1 (the work) | C4 |
| s06 | 16.94–19.75 | Strain it into a chilled glass, with no ice in *it*. | **KLING K2**: strain into a frosted coupe, pale cloudy-green drink, fine ice shards on top; STRAIGHT UP | reveal / peak 2 | C2 C4 |
| s07 | 20.25–22.69 | Three ingredients, and the blender stays *shut*. | finished coupe + lime wheel, the closed blender soft in the background (loop-back to frame 0); logo | button | C1 C2 |

## Waste and story audit
| id | job | viewer gains | kept because |
|---|---|---|---|
| s01 | hook | a verdict on a drink they know | names drink + order |
| s02 | foreshadow | the whole recipe in 3 words | sets the plan the build follows |
| s03 | step 1 | rum + lime amounts | save value |
| s04 | step 2 | syrup amount + ice | save value |
| s05 | the turn | the shake replaces the blender (how it gets cold) | pays "never blend" |
| s06 | reveal | serve straight up, no ice | the usable difference from frozen |
| s07 | button | callback to the hook | closes the loop |
waste_check.py: 0 flags (7 lines, 68 words). Sentences under 6 words: 0. Proper nouns: Daiquiri (1). Seam test: pass ("lime." → "Add"; "ice." → "Now").
"simple syrup" and "tin" are shown on screen (show-the-word test). No "and then": steps join with "then", the shake is the turn.
