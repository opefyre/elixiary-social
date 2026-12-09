# 003 shake-or-stir — QA notes (final render 33.2 s, 2026-10-26)
Computed gates all PASS: delivery (format, decode, length, no dark frames, loudness, true peak, silences) · arc 11/11
(AU3 lift +3.7 LU into the rule) · balance A1–A3 · P1 changing 61.8 %, longest hold 2.75 s · T1 WER 1.1 % (transcriber
adds "to" before "The rule?") · waste_check 0 flags.
SC2/SC3 independent review of the final audio: v1 FAIL ("That's why Bond's martini comes out cloudy" didn't follow from the
rule) → b11 rewritten "Bond shakes a clear drink, so his martini comes out cloudy."; the "5 short lines" note rejected
(b08 has 7 words: only two short lines in a row). Show-the-word PASS. Seams PASS.
Fixed during the build: the hook ended at 2.26 s → "Bond's shaken martini is wrong." (1.9 s); face visible in frame-0 option
A → option B (from behind); "daiquiri" plates came out as margarita glasses with rims twice → coupe, clean rim; the clear
martini looked empty → a full one with an olive; the split-screen rule cropped badly → three clean beats; doubled captions
now hide automatically when a headline shows the same words; caption aligner handles transcriber extra/missing words.
Costs: 1 Kling clip (7.5, program ledger) · 2 ElevenLabs SFX (approved) · 13 free web-UI plates.
