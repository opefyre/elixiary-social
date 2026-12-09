# 004 freezer-ice — QA notes (final render ~33.2 s, 2026-10-26)
Computed gates all PASS: delivery (format, decode, length, dark frames, −13.2 LUFS, −1.3 dBTP, silences) · arc 11/11 (AU3 lift
+3.9 LU into "This time"; VA4 reveal lower; VA5 line contrast after per-line pitch levels) · voice check 0 failures (pace
slowed to 0.76–0.88 for non-native listeners; unplanned Kokoro mid-phrase pauses tightened to 0.15 s in build_vo.py) · P1
longest hold 2.25 s · T1 WER 1.1 % (the transcriber hears the three-note glass sonic logo as "and"/"beep beep beep" — not
narration) · waste_check 0 flags (sentence-level fragmentation check added after the v2 rejection).
Fixes found by gates: AU3 2.4→3.9 LU (thinner bed before the reveal, bubble fizz accent, FULL +2 dB); VA4 (reveal preset
surprised→satisfied, −2.5 st); P1 4.75 s hold in the cutaway → wall/sides kicks; frame-0 headline engine bug (unstarted lines
showed) fixed; frame 0 re-generated (first block looked frosty, contradicting "clear").
SC2/SC3 independent review of the final (transcript + 1 fps sheet): PASS 8/10. Applied: one seamless block in the reveal
cutaway (was a 2×2 of cubes), bigger in-frame "cold blocked" arrows, wider iris start, red plate border cropped. Not applied
(judgement): navy seen through the hook block reads as "clear" at phone size; ice thickening is carried by the arrow + kick
(no code-drawn objects); the payoff glow is the intended warm light through clear ice.
