# 011 dark-rum — QA notes
Script: SC2 7.5 FAIL (US-only label rule stated as universal; s02 restated the hook; "Most of us") → v2 8.6 PASS.
Owner: hook H5 "Dark rum is a made-up category." + voice bf_isabella + script v2 APPROVED.
Assets (free web UI, Claymation): first batch had clay people ("Aardman style" in the prefix) incl. a bartender resembling a
famous existing character → both regenerated without "Aardman", with "no people, no characters" (look.md lesson).
Build v1 gates: delivery ALL PASS · P1 FAIL (5.5 s hold) → camera moves per beat → PASS (2.25 s, 40–44 %) · VA5 FAIL → hook
+2 st, reveal −2.5 st → PASS · AU/VA ALL PASS · T1 PASS (WER 0.023).
Finished-reel review 7.8 FAIL (caramel dripped onto a capped bottle then swapped assets; stamp floated; magnifier missed the
age; s06→s07 double exposure; logo on the cap; caps cropped) → v2 8.3 (cap removed, same bottle dyed; stamp on the label;
no beat overlap) → v3 **8.6 PASS** (smaller bottles keep nozzle + caps in frame; amber multiply tint at 85 % keeps glass
texture; rounded label clip; lens on AGED 3 YEARS; logo y 1400). Open nice-to-haves: dispenser body runs off the top edge;
faint "BUT…" fade; 0.3 s caption gap before "caramel"; slight cut-out halo on the tinted bottle; dark bottle is opaque clay.
Final gates: D1 D3 P0 D7 S1 (−14.0 LUFS) S2 (−1.7 dBTP) S5 · AU1–AU6 VA1 VA3–VA5 · P1 · T1 ALL PASS · 0 credits.

Owner 2026-10-27: "In the US" lost its S → cause: my pause trim cut the quietest 0.3 s window, which was the soft s fricative (0.99–1.13 s), not silence. Fixed with the untrimmed take (true silence after it is only 0.06 s). Transcript now WER 0.000 (was 0.023). Re-rendered 26.9 s; all gates pass.
