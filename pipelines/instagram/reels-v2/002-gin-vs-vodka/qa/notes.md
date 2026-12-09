# 002 gin-vs-vodka — QA notes (15-qa), final render out/final.mp4 (33.98 s), 2026-10-26

## Computed gates — all PASS
- Delivery (gates.py): D1 format (1080×1920, 30 fps, H.264 High, BT.709, 11 Mbps, AAC 48 kHz) · D3 decode · P0 length · D7
  no dark frames · S1 −13.9 LUFS · S2 −1.4 dBTP · S5 silences (only the designed 0.6 s STOP before the reveal).
- Picture (change_rate.py): P1 changing 32.1 %, longest hold 2.5 s (fixed: 4.25 s hold on the rule beat → split + zoom kicks).
- Sound arc (arc_check.py): AU1 hook onset 0.06 s · AU2 music states (2.1, 12.4, 17.1, STOP 22.0–22.6, 28.6, out 32.6) ·
  AU3 dip before the reveal (fixed: STOP widened 0.35 → 0.6 s) · AU4 loudest 3 s at 67 % · AU5 no SFX > 2× · AU6 hard end.
- Voice: VA1 hook ends 1.9 s (stress "tree" 1.38 s) · VA2 speed spread · VA3 pitch movement · VA4 reveal lower · VA5 line
  contrast (fixed with beat-energy pitch levels) · V2–V6 no failing line · A1–A3 balance PASS.
- T1 transcript WER 4.2 % (flavored/flavoured, blueberries/blue berries — spelling only).

## Manual gates
- H1 hook: stressed word 1.38 s, hook ends 1.9 s; frame 0 moving and on-topic; text fully on by 0.3 s; no banned opener.
- SC1 explainer: one process story, topic + tension in line 1, payoff at ~70 %, one proper noun (Elixiary).
- SC2 zero waste: waste_check.py 0 flags on script.md and on the final-mix transcript; independent reviewer: see below.
- SC3 story line + shown words: tree, spirit, vodka, juniper, evergreen, berry/cone, pine, app — each on screen as a picture
  + label while spoken (contact sheet qa/contact-2fps.jpg).
- E1 elements: no code-drawn objects (code = type, labels, leader lines, bottle tags, grain/vignette only).
- E2 generated text: none on screen. Fixed: the gin-pour plate's generated bottle label ("GORX") framed out (scale 1.25,
  dy −420); the vodka/gin bottle labels' faint clay marks sit under the code-set tags.
- AR1 arc realised: the STOP before "That's the taste of every gin" and the full return with the ice hero are audible.
- Real product: the phone shows the real elixiary.com mobile page (Puppeteer, iPhone emulation, logged out, cookies rejected).

## Self-review sheet
1. Muted at 2 s: a tree going into a vodka bottle + GIN = VODKA + A TREE — yes. 2. Swipe risk: 8–12 s (process steps);
   mitigated by the GIN tag write-on and the plants punch-in. 3. No 2 s stretch without change (P1 2.5 s max incl. holds on
   text). 4. Peaks: the "by law" lift, the music stop + ice on "gin". 5. Cheap-looking: the crush clip and the tree-into-bottle
   clip are a bit soft physically (owner noted; 09 §5 rule added). 6. Reveal worth the hook: yes ("flavoured with a tree").
   7. Send to: the friend who says gin is just flavoured vodka. 8. Owner's likely first objection: clip realism; screen text
   on the phone is small (real page).

## Costs
Clips: 2 × Kling 3.0 pro 5 s = 15 credits (cap 15). Images: 0 (web UI Unlimited). Balance 827.25 (842.25 − 15).

## SC2/SC3 independent review of the final-mix transcript (fresh reviewer) — PASS
Point as heard: "Gin is vodka flavoured with a tree (juniper), and that pine taste is what every gin tastes like."
Story PASS (lines can't be shuffled; one question carried) · seam PASS · show-the-word PASS · waste: no breaches.
Timing check it asked for: "juniper" spoken at 14.72 s; the JUNIPER shot holds until 15.50 s → on its picture. ✔
Notes (not failures): "It's… / Its…" sound alike at a seam; the phone shows elixiary.com (the web app) while the VO says "app".

## v2 (owner, 2026-10-26: "at 0:21–0:22 there is like a cut-off on all sounds")
The STOP before the reveal was digital silence on every bus (−81 dB for 0.6 s). Now: the THIN music rings out (fade 0.6 s)
into a real needle-rustle bed (crinkle, −27 dB); music gap 0.22 s, deepest point −52 dB for ~0.1 s. Gates re-run: delivery
ALL PASS · arc 11/11 (AU2 stop 0.22 s, AU3 dip at 22.3 s) · balance PASS.

## v3 (owner: "it still sounds the same… a quick pause/break in the sounds")
Two causes: (1) any designed stop before the reveal reads as a break to the owner; (2) every music state change was two
segments with 30 ms fade-out/fade-in → small dips at 12.4, 17.1, 22.6, 28.6 s. Fix: no STOP; music continuous (THIN −24 under
b07–b08 → FULL −5 swell on b09 + ice hero); level changes are 80 ms crossfades of the same track time (measured on the music
bus alone: no dip; the short dip at 28.3 s is a rest in the track itself, present in a straight render); b09 gap 0.65 → 0.35 s.
arc_check updated per the owner: STOP optional (0–1); AU3 = dip OR a lift ≥ 3 LU into the reveal (provisional; this reel
+3.7 LU). Gates: delivery ALL PASS · arc 11/11 · balance PASS · P1 33.3 %, longest 2.5 s · T1 WER 2.1 %.

## v4 — kinetic captions ("clay ribbon"), owner 2026-10-26
Verbatim script text on Emma's word stamps (b07 "blue berries" split from the transcriber's "blueberries"); phrases split on
punctuation then balanced to ≤ 28 chars, one line at y 1410 (top y 300 on the app beat); faded read-ahead (30 %), word lands
in ink with a squash, current word blue, stressed word stays blue; hidden on b01, b10 and "Love it or hate it?" (display type
shows the same words, 13 §6); clears before the logo. Gates: delivery ALL PASS · P1 34.1 %, longest 2.5 s · arc 11/11 ·
balance PASS. Overlap check by contact sheet (2 fps) + crop at 10.5 s: no text-on-text overlap.
