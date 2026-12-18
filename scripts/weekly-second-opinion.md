# Weekly "Second Opinion" long video (every Friday)

Each Friday, collect the week's **fit-review Reels** from Instagram @south_side_petty. Build one long YouTube video that plays each Reel, then shows a **second-opinion score card** with a voiceover. **Nothing is posted until the user approves the draft.**

Read `HANDOFF.md` first. Its standing rules all apply.

## 1. Collect the week's reviews

- Run `vidiq_ig_profile_reels` on `south_side_petty`. Page back with `until` until you reach reels older than the previous Friday.
- Keep only **fit reviews**: reels that rate, score or price a GTA 6 outfit. Their captions say things like "fit", "rating", "rated", "/10" or "worth it or waste", and they carry `#gta6outfits` / `#gta6fits`.
- Skip Twitch clips, Easter eggs, glitches and news.
- If there are no reviews that week, stop and tell the user.
- Check `scorecards/README.md` first. Reels that already have a card don't need a new one, and you don't need to watch them again.

## 2. Score each new review

- Run `vidiq_watch_shortform_content` on each new Reel (10 credits each). Use this prompt: describe each outfit piece, its price, any scores shown, the credited creator, and all on-screen text verbatim.
- Write a second opinion in the "Petty Reviews with OG" voice:
  - **Single fit:** star rows (1–5) for the pieces shown. Use Top, Bottoms, Shoes, Extras, or Hair + Makeup when that's what's shown. Add an overall X/10 and a one-line roast.
  - **Multi-fit:** one row per fit with my /10. Put OG's score as a grey "OG: n" tag when the Reel showed one. Overall becomes AVERAGE.
- Only rate what's shown. Don't invent prices or pieces.
- Credit every creator exactly as shown on screen.
- Render the cards with `scorecards/mkcard_v2.py` (card v2: Price-to-Flex, Petty deduction, rank badge). For multi-fit Reels, make one v2 card per fit. Add the new entries to `scorecards/README.md`.

## 3. Build the long video (1920×1080)

- **Reel footage:** import each Reel with `vidiq_video_upload` (an Instagram import). If that isn't available on the account, ask the user for the original files. Never scrape Instagram and never get around bot protection.
- **Order:** intro (about 10s) → for each review: the Reel, then its card for about 12–15s with voiceover → outro with the call to action.
- **Layout:**
  - The 9:16 Reel sits centered over a blurred, darkened copy of itself.
  - The card segment uses the brand gradient with the card at full height.
  - The header reads "SECOND OPINION 🧾".
- **Voiceover:**
  - ElevenLabs flow `gZeWLBnjlMxOOSsE5jCo`, voice Drag Jackson `SHiZvifpX6NOyojATxRy`, model `eleven_v4`, `generations_count` 1.
  - Use one take for the whole script. Say the scores and roasts, and say prices as "$20 jeans", not raw numbers.
  - The word timings come back with the generation.
- **Captions:** burned in. Inter Black, 3-word chunks, uppercase, numbers in yellow (`&H3FD2FF&`), placed in the lower third. Save the SRT to `captions/ssp-second-opinion-week-YYYY-MM-DD.srt`.
- **Audio:** each Reel's own audio, then the voiceover. No copyrighted music and no AI-generated GTA footage.
- **Chapters** in the description: one per review, plus the intro and outro.

## 4. Draft and hand off for approval

- **Length (changed Dec 11):** 5–8 minutes. See scripts/friday-long-videos.md.
- **Destination (changed Dec 10):** Petty Reviews with OG YouTube (@pettyreviews-og, `UCsBLUhEgRItpFFeajY-UGkA`), already linked to vidIQ. Response videos and score cards about @south_side_petty reviews post here, not on South Side Petty.
  - If it isn't linked, send the link from `vidiq_connect_youtube_channel` and stop at the draft.
- **Title pattern:** `I Rated OG's GTA 6 Fit Ratings: Week of <Mon D> 🧾`
- **Description:**
  - Chapters.
  - Fit credits (creator @handle and gtafits.com).
  - "Footage: Rockstar Games, used for commentary and review. Not affiliated with Rockstar Games."
  - Call to action: DM @OGpettyreviews on Instagram / @pettyreviews-og on YouTube.
- **Suggested time:** **Saturday 12 PM ET**. The user picks the final time.
- Upload with `vidiq_video_upload`, then create the draft with `vidiq_social_post_draft_create` as **private**.
- Send the user:
  - the video file
  - the draft (title, description, time)
  - credits spent (vidIQ and ElevenLabs)
- **Wait for the user's "yes"** before calling `vidiq_social_post_publish`.
- Commit the cards, captions and script notes to the repo branch.
