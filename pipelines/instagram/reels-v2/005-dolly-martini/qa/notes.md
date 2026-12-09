# 005 dolly-martini — QA notes (final render 48.0 s, 2026-10-26)
Computed gates all PASS: delivery (format, decode, length, dark frames, −13.7 LUFS, −1.4 dBTP, silences) · arc 11/11 (t1's
strongest hit aligned to "fresh ice"; AU2 needed two extra music states; VA5 needed wider pitch on the marked beats) ·
voice check 0 failures (af_heart reads fast: speeds 0.74–0.92; b08 rejoined with a comma instead of a split) · P1 longest
hold 3.0 s (b02 staged as punch-ins on vodka / vermouth / olive jar; stir kicks) · T1 WER 0.0 % · waste_check 0 flags.
Engine fixes: text layers always above plates (a clip-path plate slice hid the b02 title); American G2P for af_/am_ voices.
SC2/SC3 independent review of the final: FAIL 7/10 → PASS 8.5/10 after: lemons removed (drink, tea jug, strain and the
stir plate all regenerated lemon-free; the jar reframed past its lemon), hook tags 66 px on their objects, the "bitter"
glass graded to amber tea, OLIVE BRINE tag on the jar, b06 restaged (STILL A DIRTY MARTINI · SOUR + SPICY · red flash), the
button cuts back to the opening pour (loop to frame 0), "+ PICKLED VEG" instead of "+ PICKLES". Generated text ("GIARNIA")
and decorative colour bands painted out with a feathered matched fill (no seam).
Owner (delivery v1): "at 0:14 it pronounces TEA wrong, 'Tiey'" → b04 back to speed 0.88 (F1 measured: 0.80 opened 446→838 Hz; 0.88 stays closed 387→492 Hz like the hook). Re-rendered; all gates pass; b04 pace warn 3.49 w/s accepted.
vo/: FROZEN — lines = the v2 takes the owner approved (run without the b04 tts field) + b04 = owner-picked take G (vo/teafix/G_clear_t_long.wav). Do not re-run kokoro_reel for 005: per-line seeding (added after) would change every line.
V2 on b04: one 0.26 s internal pause (limit 0.25) inside take G — kept: the owner approved this take by ear; tightening would change it.
