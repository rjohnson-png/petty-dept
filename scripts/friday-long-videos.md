# Friday long videos — Petty Reviews with OG

Set up Dec 11, 2026. Every Friday, 3 long videos, 5–8 min each, 1920x1080, burned-in captions, drafts only until approved.

| Video | Scheduled task | Runs (ET) | Goes public (ET) |
|---|---|---|---|
| GTA 6 fits of the week (Second Opinion) | "Friday Second Opinion long video" | 8:13 AM | 5 PM |
| NBA tunnel fits: top & worst of the week | "Friday NBA tunnel fits long video" | 7:21 AM | 6 PM |
| NFL tunnel fits: top & worst of the week (last Thu–Mon games) | "Friday NFL tunnel fits long video" | 12:37 PM | 7 PM |

Fridays also get only 2 daily Shorts (12 PM and 4 PM slots). The Tuesday tunnel tier list was dropped; it lives in the Friday sports videos now.

## Structure (sports videos)
1. Cold open, 15 s: the worst fit's score card flashes, "and that's not even the worst one…".
2. Top 5 countdown → #1, then Bottom 5 (STRAIGHT TO JAIL), then Fit of the Week.
3. Each fit: faceless avatar image wearing the recreated fit (vidiq_image_generate, 9:16 composited into 16:9 with the card beside it),
   then the v2 score card, piece-by-piece prices, petty deduction, roast.
4. Outro: "drop who had the best fit this week", subscribe, links to each real fit post in the description.

## Rules (same as scripts/tunnel-fits.md)
- No team/league/agency/social photos or clips. No AI images of real athletes: faceless mannequin only, no logos, no names or numbers on the clothes.
- Outfit pieces from public reporting only; note sources. Prices only from real retailer listings, else "price unconfirmed".
- Roast the fit, never the person. Credit sources in the description.
- Label the avatar as an illustration in the description (and tick YouTube's altered-content box if Studio asks).

## Budget (estimates, check before each run)
- ElevenLabs: ~3,000–3,500 credits per 8-min voiceover → up to ~10,000 on Fridays. If credits are short, make the videos shorter and say so.
- vidIQ: ~12 credits per avatar, ~10–12 fits per sports video → ~250 credits per Friday. vidIQ has 2,000 credits until Jan 9, 2027.

## Uploads
- Friday = 3 long + 2 Shorts = 5 uploads. vidIQ does 3 (the long videos); the 2 Shorts go to the user for Studio.
- After each vidIQ upload, re-set publishAt with vidiq_update_video (uploads lose their time).
