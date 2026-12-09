# 002 gin-vs-vodka: look (subskills/07-look)

The picture must carry: two clear bottles; a clear spirit pouring; a handful of plants; a juniper sprig with blue berries; a
juniper tree in snow; a berry next to a pine cone; fingers crushing a berry; a pine forest; gin poured over ice; the app on a
phone. Emotions: curiosity (absurd hook), intrigue, surprise, satisfaction, warmth. Series: What's the difference? (one look
for every episode: bourbon vs scotch, margarita vs daiquiri… must also work).

## Shortlist and scores (07 §3, max 65)
| Look | Clarity ×3 | Elements ×3 | Emotion ×2 | Hook ×2 | Fresh ×1 | Cost ×1 | Brand ×1 | Total |
|---|---|---|---|---|---|---|---|---|
| **Soft 3D clay** | 5 | 5 | 4 | 5 | 5 | 5 | 5 | **63** |
| Botanical engraving | 4 | 4 | 4 | 3 | 5 | 5 | 4 | 53 |
| Flat-vector explainer | 5 | 4 | 3 | 3 | 4 | 5 | 3 | 52 |

**Chosen: 4.5 Soft 3D clay.** Every object reads as a clean, rounded "thing" at 360 px (bottles, sprig, cone, tree); the
absurd hook (a little clay juniper tree squeezed into a vodka bottle) is striking in clay and believable as a toy-world joke;
warm, premium, playful = Elixiary; works for every future "What's the difference?" episode. Botanical engraving fits juniper
but not the phone, the pour or the series; flat vector is the most common look in the niche.
Rotation: no Elixiary reels published in this look yet. Feasibility: all elements are opaque clay objects (cut-outs via
`cutout.swift`) except the glass/liquid beats (bottles and the gin pour) → generated as full scenes on the set, not cut out.

## Recipe (locked; every image prompt starts with the prefix)
- **Prefix:** `Soft 3D clay render in a Blender style, smooth matte plasticine materials with subtle fingerprints, rounded friendly shapes, soft studio light from the upper left, pastel blush pink background, gentle shadows:`
- **Tail (plates):** `calm empty space in the top third for headlines, 9:16 vertical, no text, no letters, no writing, no labels, no logos`
- **Tail (elements):** `isolated single object, centred, full object visible with margin, plain blush pink background, no text, no labels, no logo`
- **Negatives:** text, letters, labels on bottles, logos, brand marks, extra bottles, hands with extra fingers.
- **Palette:** blush #F2C9B8 (ground) · cream #FFF4EA (type, pills) · ink #3A2A26 (type) · juniper blue #3E5C8A (accent:
  the thing that matters) · pine green #2F6B4F (secondary, plants only).
  (Deviation from the card's red accent: the topic is juniper, so the accent is its blue; red stays out of this reel.)
- **Type:** Fredoka 600; headlines 110–140 px ink on blush; labels 40 px ink on cream pills with a soft clay shadow.
- **Motion:** `clay` entrances (squash 1.25/0.7 → 1), springy pops, gentle camera (sine.inOut); clips at full frame, scale ≤ 1.1.
- **Texture:** grain 2–3 %, one soft vignette; contact shadows tinted blush, never black.
- **Sound pairing:** soft real impacts, glass clinks, a cork, plant foley (sprig, crush); t1 explainer music.
