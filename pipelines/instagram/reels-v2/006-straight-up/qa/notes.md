# 006 straight-up — QA notes (final render 32.4 s, 2026-10-26; no narration)
Computed gates all PASS: delivery (format, decode, length, dark frames, −14.1 LUFS, −3.1 dBTP, silences) · arc (AU1–AU6;
VA/transcript gates n/a — no voice) · P1 longest hold 2.5 s · waste_check 0 flags (cards).
Engine/pipeline fixes found here: mix.py had no length anchor without a voice bus (mix ended at 4.64 s) → silent voice
bus; single-pass loudnorm missed (−12.2) → second-pass correction; music for text-only reels enters at 0 (S5 dead air).
SC2 script: v1 FAIL 6/10 → v2 8/10 → v3 (reviewer's fixes); owner chose hook B ("hooks may exaggerate" → 04 rule).
SC2/SC3 finished reel: FAIL 6/10 → fixed: salted-looking coupe + floating snowflakes (regenerated clean misted coupe and
three-glasses row), the "up" stir shot looked like on-the-rocks (tall mixing glass; a generated lemon painted out), tags
read "UP ON THE ROCKS" (separated), line breaks, card order, two quiet stretches (split screen, animated strike).
Final re-review: PASS 8.5/10; its three touch-ups applied (lemon paint-out redone with mirrored facets, UP tag dot on the bowl, final row shifted off the edge).
v2 (narrated, owner 2026-10-26): Emma reads the cards verbatim; cards, tags and punch-ins on her word stamps; 26.1 s.
Gates all PASS (delivery, arc incl. VA, P1 2.75 s, T1 0 %). Reviewer on the narrated cut: 7.5/10 → applied: designed
pauses in "neat, up or on the rocks" (+0.35 s after neat and up) and after "bars," (insert_pauses.py, never tightened);
STIRRED WITH ICE shown from the line start; logo moved off the coupe to the mat; the final row kept wide (1.04 pulses).
vo_check V2 on c07 ("2 pauses for 1 clause break") = the designed list pauses — kept.
Reviewer re-check on the narrated cut: PASS 9/10 (one optional: UP tag 0.35 s early — Whisper stamps miss inserted pauses).
Applied: c07 times from the real audio onsets (vo/c07_onsets.json); "neat, up or on the rocks" now cuts to each glass
full-frame on its name (tumbler · coupe · rocks), then the labelled row returns with all three tags for the save card.
Final: 26.1 s; all gates PASS (P1 2.75 s, T1 0 %).
