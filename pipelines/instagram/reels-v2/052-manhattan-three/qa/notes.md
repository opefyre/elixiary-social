# 052 QA notes (2026-11-29)
All computed gates pass on delivery/final.mp4 (27.53 s) except VA1:
- D1/D3/P0/D7/S1/S2/S5 PASS. P1 change 37 %, longest still 2.25 s PASS. X1 0 / X2 0 PASS. A1–A3 PASS. T1 WER 0.0 % PASS.
- V2–V5 PASS; V6 warns (ElevenLabs pace up to 3.58 w/s). AU1–AU6 PASS; AU7 PASS. VA3, VA5 PASS.
- VA1 FAIL (waiver needed): the hook "A Manhattan is only three ingredients:" ends at 2.47 s in the ElevenLabs take (limit 2.0 s); ONLY 3 INGREDIENTS is on screen from frame 0.
- Known flaws: the generated cocktail already has its cherry, so the dropped cherry fades into it; the mixing glass cut-out keeps a faint window reflection; the "shaken" glass is a wider coupe than the Manhattan glass.
- SC2 independent waste review: not run. L1: not listened.
