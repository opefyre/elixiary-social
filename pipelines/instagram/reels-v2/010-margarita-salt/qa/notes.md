# 010 margarita-salt — QA notes
## v1 build (2026-10-27, 23.6 s)
Computed gates: delivery ALL PASS (−14.0 LUFS, −1.9 dBTP) · arc AU1–AU6 PASS after widening the pre-reveal gap to 0.55 s
(AU3 dip at 15.4 s, lift 4.9 LU) · VA3–VA5 PASS · VA1 FAIL by the owner's choice (H4 ends 2.53 s) · P1 PASS after taste-tint
grounds (longest hold 2.5 s, 25 % changing; first try 8.25 s / 12 %) · T1 PASS (WER 0.0).
SC2 on the final transcript: identical to the approved script v3 (WER 0) → the two script reviews stand (7.8 → 8.6 PASS).
Finished-reel review (SC1–SC3, E1, E2, AR1): **7.0/10 FAIL** — both peaks weak (no salt falls at "But salt…"; no grains, no
lid at the pinch), the reveal headline on screen 0.75 s, hand + shaker cut-outs cheap vs the isometric look, beach-like
tongue tile, safe-zone breaches (wide heads, caption rail y 1500–1610, shaker to y 1680, labels at x 40 / 976), shaker
cap behind the caption, SALT RIM label 0.6 s, static end card and hook, yellow→mint flicker, one empty caption frame.
→ v2: new free web-UI assets (clean tongue tile, shaker + separate cap on a tile, toy hand with cuff, salt stream, crystal
sprites); particle salt (hook bounce, stream onto the tongue, grains into the shaker, cap lands on the snap); heads sized to
x 90–940; caption rail at y 1360; one tint for sweet/sour; SALT RIM held, wipe after it; rim-wipe echo on "skip the rim".
## v2 (2026-10-27): re-review 6.5/10 FAIL — one build bug: the crystal sprites (fx items) were never copied into comp/assets,
so the browser's missing-image icon showed instead of every crystal (hook, tongue, pinch) — now build() copies them and
exits on any missing page asset. Also: heads 16–20 px past x 940, hand exit across the headline, labels far from objects,
tin soft on a 1.4 push.
## v3 (final, 23.5 s): re-review **8.6/10 PASS**. Applied its notes: pinch label inside x ≥ 90, right-edge labels moved in,
faster hand fade, the tin's teal reflection neutralised. Open (minor, not fixed): during the 0.35 s rim wipes the salted and
clean glasses differ slightly (lime edge doubles for a few frames); the tin is the softest asset.
Gates (final render): delivery ALL PASS (−14.0 LUFS, −1.9 dBTP) · AU1–AU6 PASS (dip 15.4 s, lift 4.9 LU, loudest 3 s at 67 %)
· VA3–VA5 PASS · VA1 2.53 s (owner's H4) · P1 PASS (longest hold 2.5 s, 25 % changing) · T1 PASS (WER 0.0) · 0 credits.
L1: no human listen yet — the owner's ear decides (new narrator af_bella approved on the script page).
