# Handoff: Petty Reviews with OG

Written Dec 9, 2026, before vidIQ is switched to the OGpettyreviews@gmail.com login.
A new session should read this first.

## Accounts

| Platform | Account | Notes |
|---|---|---|
| YouTube | Petty Reviews with OG, @pettyreviews-og, `UCsBLUhEgRItpFFeajY-UGkA` | Channel all the videos below are on |
| Instagram | @OGpettyreviews | **Not connected to vidIQ yet.** vidIQ plan allows 1 Instagram account |
| Instagram | @south_side_petty | Main brand; disconnected from vidIQ. Fit reviews and Twitch clips |
| Email | OGpettyreviews@gmail.com | Gmail connector is connected; fit submissions come in here |
| TikTok | @pettydept | |

## vidIQ login

Since Dec 9, vidIQ is signed in as **ogpettyreviews@gmail.com**.

- Petty Reviews with OG is linked and `canPublish` is true.
- Credits: 2,000, refilling Jan 9, 2027.
- No Instagram account is connected yet.
- Drafts made under the earlier vidIQ logins aren't visible from this one.

## First steps in the new session

1. Run `vidiq_user_channels`. If the YouTube channel isn't listed, link it with `vidiq_connect_youtube_channel`.
2. Run `vidiq_balance` to see the new account's credits.
3. Run `vidiq_user_videos` and compare against the schedule below.

## YouTube schedule (all times ET)

| Video | ID | Goes public | Captions |
|---|---|---|---|
| The 10 Most-Streamed GTA 6 Songs (long) | `Cthxg-zXqJg` | Public since Dec 8, 12 PM | SRT still needs uploading in Studio |
| The #1 Most-Streamed GTA 6 Song Is NOT Justice | `mphwHD7zm6c` | Public since Dec 8, 5 PM | SRT still needs uploading in Studio |
| A Daft Punk Member Is On The GTA 6 Soundtrack | `Lxx7je0AKH4` | Dec 9, 5 PM | Burned in. Tags added in Studio |
| Your GTA 6 Fit Is Trash. Prove Me Wrong. | `TujNkLUojoI` | Dec 10, 12 PM | Burned in |
| GTA 6's Soundtrack Just Made Billboard History | Uploaded by hand in Studio on Dec 9 (ID not recorded yet) | Dec 10, 5 PM | Burned in |
| OG Rates Jason & Lucia's GTA 6 Fits | `seGrnSS1wiU` | Fri Dec 11, 4 PM | Burned in |

**Old copies without captions:** deleted in Studio on Dec 9.

## Limits

- vidIQ: 3 YouTube uploads a day, resetting at midnight PT (3 AM ET). That limit was on the old login; check whether the new one has the same.
- Uploads in YouTube Studio don't count toward vidIQ's limit.
- Free in vidIQ: drafts, uploading and publishing. Costs credits: comment checks (5), watching a Reel (10), video edits (5).
- vidIQ can't post or reply to Instagram comments. It can reply to YouTube comments only.

## Rules (always apply)

- Don't post anything without the user approving the draft first.
- Flag uncertainty. Never invent sources, URLs, quotes or stats.
- Note when a topic may have changed since the latest data.
- Parody reviews are fine, but no Yelp name or branding.
- No copyrighted album audio. No AI-generated fake GTA footage.
- Viewer fits need permission (wording is in `scripts/og-rates-fits-plan.md`), and the gamertag must be credited.
- Don't bypass Cloudflare or bot protection.
- Every long video and Short gets burned-in captions (SRTs are in `captions/`).
- **Rockstar tag (from Dec 12):** any post with Rockstar footage credits it as `Footage: @RockstarGames, used for review.` Keep the "Not affiliated with Rockstar Games" line.
- **Lucia/Jason tags (from Dec 12):** any post where Lucia or Jason appears (official footage, or a player fit worn on either character) gets a description line for whichever character is in it: `Lucia: @mannilpreze on Instagram · Jason: @dylan_rourke on Instagram`. Write "on Instagram" because a bare @ on YouTube links to a YouTube channel with that name.

## Posting times (from research done Dec 9)

- Fit-review Shorts: **Fit Check Friday at 4–5 PM ET** is the main slot. Thursday 5 PM is second. Saturday or Sunday 7–9 PM is a test slot.
- Keep weekday 12 PM for long videos.
- These are general studies; switch to the channel's own Studio data once there are 10–15 Shorts.

## Weekly jobs

- **Fridays at 8:13 AM ET:** a scheduled task (`trig_012ewLfwSmkMGw9GXeS3U2Tx`) builds the "Second Opinion" long video from the week's @south_side_petty fit reviews, following `scripts/weekly-second-opinion.md`. It only makes a draft; the user approves before anything is posted.

## Open items

- Upload SRTs in Studio for `Cthxg-zXqJg` and `mphwHD7zm6c`.
- Connect @OGpettyreviews Instagram to vidIQ once the user is ready.
- Second-opinion score cards for 4 @south_side_petty review Reels are in `scorecards/` (see its README). The user posts the comments and cards by hand, because vidIQ can't post Instagram comments.
- Waiting on an answer: Shorts 2 and 3 show the @SouthSidePetty handle. Swap it to @pettyreviews-og on future Shorts?
- "OG Rates YOUR Fits #1" once 3–5 submissions arrive (sort email into Fits/To Rate, Fits/Needs Gamertag, Fits/Rated).
- Prices for the Signature menu in the tattoo-shop episode (`scripts/petty-reviews-tattoo-shops.md`).
- PR #2 on branch `claude/gta6-video-performance-jjdqrm`: merge only with the user's approval.

## Where things are

- `scripts/og-rates-fits-plan.md`: fit-review plan, submission methods, permission wording, score-card template.
- `captions/`: SRT files for every video above.
- `scripts/`: video scripts.
- `scorecards/`: Fit Check card template, generator and finished cards.

## Dec 10 change: response content lives on Petty Reviews with OG
- Second Opinion / response Shorts and score cards about @south_side_petty reviews now post to **@pettyreviews-og**, not South Side Petty.
- The Friday task (`trig_012ewLfwSmkMGw9GXeS3U2Tx`) now drafts for Petty Reviews with OG.
- Second Opinion v2 Short: YouTube `h3sAlVO3yLg`, uploaded private, goes public Fri Dec 11 4 PM ET (21:00Z).
- Community posts with the card images: the user posts them in Studio (vidIQ can't).

## Daily 4 Shorts (from Sat Dec 12)
- Scheduled task "Daily 4 Shorts" (`trig_01Khii6uEwBJNF1MUYvVYJgR`), every day 8:48 AM ET. Spec: `scripts/daily-4-shorts.md`.
- Slots 12 PM / 4 PM / 7 PM / 9 PM ET on @pettyreviews-og. Drafts only until the user approves.
- 3 upload via vidIQ (daily limit, unconfirmed on this login); the 4th goes to the user for Studio.

## NBA/NFL tunnel-fit test (Dec 12–26)
- Daily: 3 GTA + 1 tunnel-fit Short on @pettyreviews-og. Weekly tunnel tier list on Tuesdays. Spec: `scripts/tunnel-fits.md`.
- Card-only (no team/league photos, no AI athletes). Prices only from real listings.
- Dec 26: compare results and decide whether sports gets its own channel.

## Friday long videos (from Dec 11)
- 3 long videos every Friday on @pettyreviews-og: GTA 6 fits, NBA tunnel fits, NFL tunnel fits (5–8 min each). Spec: `scripts/friday-long-videos.md`.
- Tuesday tunnel tier list dropped. Fridays get 2 Shorts instead of 4.

## Dec 11: Friday GTA long video (Second Opinion, week of Dec 11)
- Built 7:36, 1920x1080, with burned-in captions (voiceover and reel audio). Build script: `scripts/longvideo/build_second_opinion.py`; timings live in `scripts/longvideo/*-2026-12-11.*`.
- Captions SRT: `captions/ssp-second-opinion-week-2026-12-11.srt`.
- vidIQ uploadId `057be814-53d3-4311-ad91-228cd4287f65`. Draft postId `1d6b2421-a8a5-45c3-81fd-4b51325384a5` (rev 6b4c9f5f): private, planned 5 PM ET Dec 11 on Petty Reviews with OG. **Not published; waiting on the user's approval.** After publishing, re-set publishAt with update_video.
- Credits: ElevenLabs 1,024 (about 12.9k left until about Jan 2). vidIQ about 48.

## Dec 12 daily Shorts (posted after approval, late, so the slots moved)
- Free NPC drip: `fHUhvd3ubic`. Public since Dec 12, 7:30 PM ET.
- 3 stores: `FlT6evDHTj0`. Private, goes public Dec 12, 10:30 PM ET (03:30Z Dec 13).
- $385 shorts: `RRCwbc0WZfc`. Private, goes public Dec 13, 10:00 AM ET.
- $240 shades: file sent for the user to upload in Studio (not uploaded by me).
- Publishing dropped the publish time again; it was re-set with update_video (15 vidIQ credits).
- No tunnel-fit Short: news sites are blocked in this environment.

### Dec 11 GTA long video — posted
- YouTube `_Q-TLnX1wSw` on Petty Reviews with OG (https://www.youtube.com/watch?v=_Q-TLnX1wSw)
- Private, scheduled public Sun Dec 13 2026 5:00 PM ET (2026-12-13T22:00:00Z), re-set via update_video after publish dropped the time.

### Dec 12: Lucia/Jason tags added to existing videos (25 vidIQ credits)
- Both: `seGrnSS1wiU`, `h3sAlVO3yLg`, `_Q-TLnX1wSw`.
- Lucia only: `RRCwbc0WZfc` ($385 shorts), `FlT6evDHTj0` (stores; hook shows a woman in a gold dress, likely Lucia).
- Not tagged (neither character on screen): songs videos, Daft Punk, Billboard, fit callout `TujNkLUojoI`, free NPC drip `fHUhvd3ubic`.
- $240 shades (Studio upload by the user) shows Jason: add `Jason: @dylan_rourke on Instagram` in Studio.

### Dec 12: @RockstarGames tag added (25 vidIQ credits)
- `seGrnSS1wiU`, `_Q-TLnX1wSw`, `RRCwbc0WZfc`, `FlT6evDHTj0`, `fHUhvd3ubic`: "Footage: Rockstar Games" changed to "Footage: @RockstarGames".
- Not changed (no Rockstar footage): songs videos, Daft Punk, Billboard, fit callout, card-only Second Opinion `h3sAlVO3yLg`.
- $240 shades (user's Studio upload): use "Footage: @RockstarGames".

### Dec 13 daily Shorts — posted (approved 12:09 PM ET, so slot 1 moved from 12 to 2 PM)
- ears805 (@gemothy, 7.4): `iCXGP4uJxSI`. Private, goes public 2:00 PM ET (19:00Z).
- chain6712 (@notrllysage, 6.9): `eodi97GsH3E`. Private, goes public 4:00 PM ET (21:00Z).
- legends (@Mariano4573/@Kratos476fame/@kvviks, 7.2): `WKnwSS5IcKU`. Private, goes public 7:00 PM ET (00:00Z Dec 14).
- Publishing dropped the times again; all 3 re-set with update_video (15 vidIQ credits).
- No 9 PM slot: top-fits Short skipped (creator gamertags incomplete), no tunnel fit (news sites blocked).
- Running low on unreviewed fits for the next daily run.

## Dec 15 daily Shorts (approved, first slot moved to 12:30 PM)
| Short | ID | Goes public (ET) |
|---|---|---|
| Leggings Under Basketball Shorts (crx Jason fit, 7.1) | `fsTRb8-NyEc` | Dec 15, 12:30 PM |
| Glasses you can't buy / $759 aviators (6.5) | `sWb7KZGfWz8` | Dec 15, 4 PM |
| $725 tennis shoe sneaker check (6.8) | `CemqQ8KMu3w` | Dec 15, 7 PM |

## Dec 14 Shorts: approved for Wed Dec 16, 12 / 4 / 7 PM ET
Not uploaded yet (vidIQ allows about 3 uploads a day). Files: `d14-review/short-2026-12-14-{chain2100,brands,vsog}.mp4`; metadata in `scorecards/out/d14/SHORTS.md`. Upload, publish, then re-set publishAt with update_video.

**Posted Dec 16** (12 PM slot had passed, so the chain Short moved to 9 PM):
| Short | ID | Goes public (ET) |
|---|---|---|
| GTA 6's renamed brands (6.9) | `eUdvOKAMGJA` | Dec 16, 4 PM |
| Me vs OG (same 5 fits) | `a91mP0oTd7s` | Dec 16, 7 PM |
| $2,100 chain (6.7) | `bCz_F6Ds44I` | Dec 16, 9 PM |
No new Shorts built on Dec 16 (today's slots went to the Dec 14 backlog).

## Dec 17 daily Shorts (built Dec 16, approved and scheduled Dec 16)
Prices are as shown in South Side Petty's Reels, not re-checked: gtafits.com returned Cloudflare 403 to this container on Dec 16 (user chose "use the Reels' prices, flagged"). No tunnel fit (sports sites blocked).
| Short | ID | Goes public (ET) |
|---|---|---|
| @Loutfik_'s $1,720-boots Lucia fit (6.9) | `o4O3uPkBsmw` | Dec 17, 12 PM |
| 4 movie cosplays: Tony, Punisher, Tommy, Tyler (7.1) | `MM9XQNnOfGk` | Dec 17, 4 PM |
| Best GTA 6 store for every vibe (6.7) | `CQyDSx4sbKU` | Dec 17, 7 PM |
| Weekly tier list: Certified Drip vs Straight to Jail (7.0) | `PaFzzUbHwEc` | Dec 17, 9 PM |
Note: the scratch build tools were lost in a container change on Dec 16. The builder (`scripts/shorts/build_second_opinion_short.py`, now with `hook_y`) and `scripts/shorts/mkwords.py` are in the repo; copy them next to shorts.json to build.

## Dec 18 (Fri) daily Shorts (built and scheduled Dec 17)
2 Shorts (Friday). Single-fit splits from the cosplay Reel DhBJdpNS09Q, with OG's ratings from the Reel; prices from the Reel, not re-checked (gtafits.com 403). No tunnel fit (sports sites blocked). vidIQ's publish queue took ~40 min to process these.
| Short | ID | Goes public (ET) |
|---|---|---|
| Tommy Vercetti cosplay by @Kratos476tame, $214 (7.6, OG 8) | `o5d9ebpJ2d4` | Dec 18, 12 PM |
| Tyler Durden cosplay by @Redhood, $450 (7.9, OG 9) | `9b6Vi0q0Q2U` | Dec 18, 4 PM |


## Dec 18 (Fri) long videos
- GTA "Second Opinion: Week of Dec 18" (6:48) on Petty Reviews with OG: `VfIohfoKzP0`, private, goes public 5 PM ET Dec 18
  (approved; time re-set with update_video after upload, 5 vidIQ credits). Credits: ElevenLabs 1,109 (VO), vidIQ 12 + 5.
  Builder: scripts/longvideo/build_second_opinion-2026-12-18.py. Captions: captions/ssp-second-opinion-week-2026-12-18.srt.
- NBA and NFL tunnel-fit videos: skipped this week at the user's request (Dec 18). Both scheduled tasks stay on for next Friday.
- Dec 18 7 PM / 9 PM Shorts (@brown1__, @giobiwanx) built as drafts, awaiting approval (scorecards/out/d18/SHORTS.md).

## Dec 19 (Sat) Shorts — scheduled (private until publish time, set via update_video)
- 4 PM ET giobiwanx AIdaA5cueQE · 5:30 PM ET brown1 Stn1GNieifE (moved from missed 12 PM slot, user approved) · 7 PM ET grillz zvBtQEjCbB0 · 9 PM ET couples Wby_o8TTZo8
- Credits: ElevenLabs ~413, vidIQ 5 (Reels list) + 20 (4 × update_video)

## Dec 20 (Sun) Shorts — BUILT Dec 19, awaiting approval (do not rebuild in the 8:48 AM run)
- 3 Shorts in `d20-review/` (tony 12 PM, punisher 4 PM, watches 7 PM); metadata `scorecards/out/d20/SHORTS.md`. No tunnel fit (sites blocked).
- Credits: ElevenLabs ~643 (191 + 211.5 + 240.5), vidIQ 5 (Reels list; watches Reel import free).

## Dec 20 Shorts — posted
- Punisher `jOeju7pwMTA` public Dec 20 4 PM ET; watches `45DfJbeaq0g` public Dec 20 7 PM ET (~1,060–1,080 views by Dec 21 12:30 PM ET).
- Tony Montana (vidIQ uploadId 6f3d0aec-ce72-4704-aa05-ea9941c22109) not posted yet: approvals came after 12 PM both days.
- Finding: YouTube KEPT the publishAt from the vidIQ draft even though vidiq_social_post_status showed scheduledFor null. Verify with vidiq_get_videos_by_ids before paying for update_video.
- Dec 21: no new @south_side_petty Reels; nothing new built.

## Dec 22 Shorts built (Dec 21), awaiting approval
- 2 Shorts: weekly tier list (12 PM ET) + Me vs OG (4 PM ET). Files: `d22-review/`, spec `scorecards/out/d22/SHORTS.md`, cards `scorecards/day-2026-12-22.py`.
- Why only 2: no new @south_side_petty Reels since Dec 19; all Reel fits already split; tunnel fits blocked.
- **Dec 22 8:48 AM daily run: don't rebuild these.** Only re-check Reels; if new Reels exist, build extras for 7/9 PM.
- Not uploaded. Nothing posted.

## Tony Montana Short uploaded (checked Dec 21 19:30Z)
- YouTube ID `vpjOkOAahHw` — https://www.youtube.com/watch?v=vpjOkOAahHw
- Status completed; private until publishAt Dec 21 4 PM ET (21:00Z). No update_video, no re-publish.

## Dec 22 Shorts approved + scheduled (Dec 21 ~4:35 PM ET)
- Tier list: `11TmP7SZubs` (postId 61b1836d-…), private → public Dec 22 12 PM ET.
- Me vs OG: `VNN3VBu9W4M` (postId b00ee5d2-…), private → public Dec 22 4 PM ET.
- Status shows scheduledFor null as usual; YouTube keeps publishAt. Don't update_video or re-publish.

## Dec 22 extra Shorts built (daily run, 8:48 AM ET), awaiting approval
- New SSP Reels: DhOcuggh5y7 (Lucia $2,005, @HxA_RSHA31), DhOIKKziPH6 (Jason leopard $775, @igotaurabro), DhO4FfnB33Y (rank 5 fits — HELD for Dec 23).
- Built: lucia (7 PM, 6.9) + jason (9 PM, 6.4). Files `d22-review/{lucia,jason}.mp4`, spec `scorecards/out/d22x/SHORTS.md`, cards `scorecards/day-2026-12-22x.py`.
- Not uploaded. Source: GTA6Help.com prices as shown in the Reels.

## Dec 23 Shorts built (daily run), awaiting approval
- Dec 22 lucia/jason extras were never approved or posted → reoffered for Dec 23 12 PM / 4 PM.
- New: items (7 PM, 7.5, Reel DhQjVIRuK7s) + rank (9 PM, avg 7.0, Reel DhO4FfnB33Y). Files `d23-review/`, spec `scorecards/out/d23/SHORTS.md`.
- Other new SSP Reels (DhRZ1ErhMX7 Gold Bars leak, DhRW8jNqG9I tank glitch, DhQ6oMgI_Wl 89% story) are news, not fit reviews: skipped.

## Dec 24 Shorts (daily run), awaiting approval
- No approvals received since Dec 21. Backlog unposted: lucia, jason (Dec 22), items, rank (Dec 23).
- Built 1 new: racers (Reel DhUS-TGBrvs, @bek103745, 7.1 vs OG 15.9/20). Offered: racers 12 PM, items 4 PM, lucia 7 PM, rank 9 PM; jason held.
- Rank Short open question: fit 5 (winter parka) image shows snow / possible Tim Hortons — may not be GTA 6 footage. Asked user.
- If still no approval, next runs should reuse backlog rather than build more.

## Dec 24 Shorts scheduled (approved)
| Slot ET | Short | YouTube | postId | uploadId |
|---|---|---|---|---|
| 12 PM | racers | D9b4_FSIlgg | e5f790e2-407e-4e0c-a150-ed4a1195e62c | af1a2c02-10d5-4bc5-be6e-f7320ee0f83a |
| 4 PM | items | FLK9n_POiLM | 1c03acb5-a3cb-4185-b89d-558c34240c00 | 6391581a-6a6b-4433-819e-d5a89ede7f0d |
| 7 PM | lucia | N1XJWc8w5dI | 86ead10d-8698-4372-91f3-e077aad3aaae | bfa95ed2-1c8d-4f2f-a683-aae5bcc1bd0d |
| 9 PM | rank | -1V3JtvBmEI | 5418d3f1-4c2b-48e1-bd75-ed93e355311b | 4920bab4-019e-429e-b2d0-13e11219c983 |
- Still unposted backlog: jason (d22-review/jason.mp4). Use it in the next run before building new.

## Dec 25 Shorts (built Dec 24 on request)
- 12 PM jason SCHEDULED (S7mSZytnzj4). 4 PM free-fits draft 64eed30b… awaiting approval (see scorecards/out/d25/SHORTS.md).
- Backlog now empty. The Dec 25 daily trigger run should not rebuild these; just publish the free-fits draft once approved.

### Dec 25 GTA Second Opinion (long video)
- 7:24, 8 reviews (couples, watches, lucia, jason, rank, items, racers, free). −14.1 LUFS, −1.2 dBTP.
- vidIQ draft 2baf7f96-e2fb-4c89-958d-d935b07a1e42 (rev 11591b06), private, planned 5 PM ET Dec 25. NOT published; awaiting approval.
- Builder: `scripts/longvideo/build_second_opinion-2026-12-25.py`. Captions: `captions/ssp-second-opinion-week-2026-12-25.srt`.
- Credits: ElevenLabs 1,041.5 (VO). vidIQ 2 (two transcriptions).
- Dec 25 4 PM free-fits Short approved and scheduled: YouTube bhW0rPtvTYY (post 64eed30b).

### Dec 27 (Sun)
- No new SSP fit-review Reels (new ones are SixM/ZexM news, weapons, vignetting, a gloves glitch). Nothing built. Dec 26 Shorts (date, shades) still unapproved: offered for today's 12 PM / 4 PM. vidIQ 5 (Reels list).

## Dec 28 (Mon) Shorts
- Uploaded and scheduled after user OK: date 4 PM ET (52TmCWYJetA), free3 7 PM ET (rkYifFju3kM), shades 9 PM ET (AFGUBUZ7zBg). Private until publishAt.
- tattoo: 12 PM slot passed before upload finished; draft 6f3bf8da-ead9-41b0-adca-ace87fabb9cd (uploadId 31d9d69b-f832-480c-aaea-df15c530e242) awaiting a new time.

## Dec 29 (Tue) Shorts
- User approved "Upload all 4" at 10:20 PM ET, after every Dec 29 slot had passed. Files are uploaded to vidIQ but NOT scheduled; waiting on new times.
- uploadIds: nola 7621b4b6-904b-4f4d-8414-f34263f23f0a · hell 3338ef0c-0e8d-4365-a353-b10c89eb9318 · hats 20f9b6ab-9c22-49e9-9cbc-cd715d01ccf9. Tattoo: existing draft 6f3bf8da (needs a new publishAt via draft_update). Copy: scorecards/out/d29/SHORTS.md, d28/SHORTS.md.
- If these take the Dec 30 slots, the Dec 30 daily run should not build 4 more.
