# 055 QA notes (2026-11-29)
All computed gates pass on delivery/final.mp4 (26.34 s) except VA1:
- D1/D3/P0/D7 PASS; S1 −13.8 LUFS, S2 −1.8 dBTP; S5 PASS with the designed music stop 20.70–21.11 s before the payoff (--breaths).
- P1 change 36 %, longest still 2.5 s PASS. X1 0 / X2 0 PASS. A1–A3 PASS. T1 WER 2.9 % PASS (only "Piña" heard as "pina": accent only).
- V2–V5 PASS; V6 warn s07 3.56 w/s. AU1–AU6 PASS; AU7 music p95 −17.9 dB under voice PASS. VA3, VA5 PASS.
- VA1 FAIL (waiver needed): the hook "A Piña Colada is only three ingredients:" ends at 2.73 s in the ElevenLabs take (limit 2.0 s); ONLY 3 INGREDIENTS is on screen from frame 0.
- Known flaws: the generated "blender" reads as a stand mixer with a jug; the rum bottle's blank label is cream card.
- SC2 independent waste review: not run. L1: not listened.
