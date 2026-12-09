# 050 QA notes (2026-11-29)
Runtime 41.4 s. Computed gates (qa/*.json): D1 D3 P0 D7 S1 (-14.1 LUFS) S2 (-1.8 dBTP) S5 PASS · P1 PASS (longest 2.5 s, changing 39.6%) ·
X1 0 / X2 0 (166 times) · A1–A3 PASS · AU7 PASS (music p95 -12.6 dB under speech; owner 2026-11-29: music 12–13 dB under) ·
AU1–AU6, VA3–VA5 PASS · VA1 2.32 s = owner's approved hook wording (waived, as 042) · V1–V6 10/10 lines ok ·
T1 WER 0.0 with whisper `small` and `base.en`; the default `small.en` drops whole clue lines when music is under them (decoding quirk:
the same mix hears 0 errors on the two other models; voice stem alone 0.0 on small.en).
Tooling note: the vrolen venv named in the skill is gone; gates ran from a scratch venv (faster-whisper, pyloudnorm, torch) with copies
of the skill scripts pointing at it. reel.py calls the skill's mix.py (needs that venv back to rebuild).
Not done: SC2 independent waste reviewer, L1 real listen (not listened). E2: no generated text seen at 1 fps; hot-sauce bottle has a blank diamond label.
