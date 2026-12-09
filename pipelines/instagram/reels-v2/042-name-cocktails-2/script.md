# 042 name-cocktails-2: "Only bartenders can name all four cocktails." (v2, APPROVED 2026-11-20, owner hook wording)

Series: Name the cocktail No. 2 (quiz, sequel to 017) · built 40.1 s (speech ends 38.67 s; four guessing pauses 2.5 s each, 3-2-1 at ~0.83 s per number with a clock tick (owner 2026-11-20); hook lands 2.22 s — owner hook, VA1 waived) · Voice: Kokoro am_adam ·
Look: Flat-vector explainer · Goal: views + follows. **One plan:** four famous cocktails, easy to hard; clue → 3-2-1 guessing
pause → answer stamp; the last one is a trap.

## Read as one paragraph
Only bartenders can name all four cocktails. Number one is bright orange in a wine glass, with an orange slice. It's an Aperol Spritz. Number two is dark coffee with three beans on top. That's an Espresso Martini. Number three is creamy white, with pineapple and a cherry. That's a Piña Colada. But number four is hard: rum and lime on crushed ice, with mint and a pineapple spear. It's a Mai Tai, and the real one has no pineapple juice. If you got all four, you could work behind a bar.

## Hooks (voiced am_adam, timed with word stamps, first word at 0.10 s; hook-matches-premise: each says it is a 4-cocktail quiz)
| # | Spoken | Stress | Ends | Score | Library | Note |
|---|---|---|---|---|---|---|
| **H1 (recommended)** | Only bartenders name all *four* cocktails. | 1.26 s | 1.94 s | 88 | H16 test challenge + status (017 winner shape) | 017's winning dare, now says "cocktails" out loud: the premise is named |
| H6 | Only bartenders get all *four* of these. | 1.29 s | 1.89 s | 84 | 017 hook verbatim | series identity; "these" leans on frame 0 (fails audio-only test) |
| H2 | Name these four cocktails by the *glass*. | 0.44 s | 1.84 s | 83 | T06 quiz order | states the rule of the game; less status pull |
| H3 | Bartenders get all four. Can *you*? | 1.55 s | 1.75 s | 80 | H16 dare question | two beats; "four" what? needs frame 0 |
| H4 | Most people miss the fourth *cocktail*. | 1.17 s | 1.63 s | 78 | curiosity gap on one item | rewrite-band; promises only #4 |
| H5 | Four famous cocktails. Name them *all*. | 1.69 s | 1.95 s | 72 | order, two beats | Kokoro reads "Four" as "For" (same as 017 H5): drop |
On screen (all): the four glasses in a row, "?" tags · text NAME ALL 4 COCKTAILS (≤ 6 words). Strategy note: no single drink name in
the hook — the reel is about four; the four drinks are visible at frame 0 (owner rule hook-matches-premise beats "name one drink").

## Lines
| id | t (s) | Line (*stress*) | Show | Claim |
|---|---|---|---|---|
| s01 | 0.10–2.22 | Only bartenders can name all *four* cocktails. | four flat-vector glasses on a navy bar, "?" tags; NAME ALL 4 COCKTAILS | — |
| s02 | 2.47–5.94 | Number one is bright orange in a wine glass, with an orange *slice*. | wine glass, orange Spritz on ice, bubbles, orange slice; big 1; pills WINE GLASS · ORANGE SLICE | C1 |
| s03 | 7.04–8.35 | It's an Aperol *Spritz*. | (1.1 s ring timer 3-2-1) → APEROL SPRITZ ✓ | C1 |
| s04 | 8.80–11.37 | Number two is dark coffee with three *beans* on top. | cocktail glass, dark coffee, cream foam, 3 beans; big 2; pill 3 BEANS | C2 |
| s05 | 12.47–14.05 | That's an Espresso *Martini*. | (pause) → ESPRESSO MARTINI ✓ | C2 |
| s06 | 14.50–17.41 | Number three is creamy white, with pineapple and a *cherry*. | hurricane glass, creamy white, pineapple wedge + cherry; big 3; PINEAPPLE · CHERRY | C3 |
| s07 | 18.51–19.86 | That's a Piña *Colada*. | (pause) → PIÑA COLADA ✓ | C3 |
| s08 | 20.36–25.07 | But number four is *hard*: rum and lime on crushed ice, with mint and a pineapple spear. | lights dim; double rocks glass, amber over crushed ice, mint sprig, pineapple spear, lime shell; big 4 + HARD | C4 |
| s09 | 26.37–29.67 | It's a Mai Tai, and the real one has no pineapple *juice*. | (1.3 s longest pause) → MOJITO? ✕ → MAI TAI ✓; PINEAPPLE JUICE ✕ | C5, C6 |
| s10 | 30.22–32.86 | If you got all four, you could work behind a *bar*. | all four in a row, named; 4/4 score pill; logo | C7 |

## Waste and story audit (waste_check.py: see below)
| id | job | viewer gains | cut test |
|---|---|---|---|
| s01 | hook (challenge) | a game to play | — |
| s02/s04/s06 | clue | the tell: wine glass + orange; three beans; pineapple + cherry | each tell is the only info that names the drink |
| s03/s05/s07 | answer | checks the guess | payoff of each pause (05 §6 justified, as 017) |
| s08 | BUT (the hard one) | stakes rise; a fair clue (the pineapple spear rules out the Mojito) | — |
| s09 | reveal | the answer + the trap fact they can repeat at a bar | — |
| s10 | button | their score means something | callback to "bartenders" |
Short sentences: s03/s05/s07 are quiz answers (3–4 words) separated by clue lines, never two in a row. Proper nouns: the four drink
names are the answers (topic); Aperol only otherwise. Pronunciation: Aperol via 036 phoneme markup /ˈɑːpəɹɒl/ (fixed "apparel"; transcript WER 0); Piña via /pˈinjə/. CTA "comment your score" in the caption only.

**waste_check (2026-11-20): 3 flags, all justified (same as approved 017):** (1) s08 16 words — the clue must list five tells for a
fair trap; colon splits it into two breaths. (2) proper nouns > 3 — the four drink names ARE the answers. (3) three short answer
sentences — the quiz payoffs, each after a clue line, never adjacent. **waste_check: PASS (justified).**
