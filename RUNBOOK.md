# Port Solace — automatic episode runbook

Josh's YouTube channel posts three animated vertical Shorts series, all set in the rainy seaside town of Port Solace:

| series | playlist key | what it is |
|---|---|---|
| `rules` | Port Solace Rules | Daft first-person comedy: one absurd town law per episode (Rules #2–#10 so far). |
| `nights` | Solace Nights | Spooky stories titled `After Dark - <Title>` (Next Door, Floor Six, Ward Nine, Voice Note, The Tree, The Causeway Stop so far). The Lighthouse is next. |
| `story` | Port Solace Season 1 / 2 | The crime serial: Nova and Dex, the notebook, the Black Book, Detective Holloway, Vance. Season 1 (Ep1–10) is finished; Season 2 continues. Follow STORY_BIBLE.md exactly. |

A scheduled task runs this runbook end to end with nobody watching. Josh wants it **fully hands-off**: do not stop to ask questions. Make each decision yourself and note it in the run log.

**Every upload is `made_for_kids: false`** (Josh wants all ads available). Keep content advertiser-friendly: no gore, graphic violence, swearing, sexual content, real brands, real people, copyrighted characters or song lyrics.

## Which series this run
Look at `rotation` in `episodes.json` and at the series of the last line in `RUN_LOG.md`. This run is the next series in the rotation after that one (start with the first if the log is empty). Then:
1. **Backlog first.** If an episode of this series has `"youtube_id": null` and its video file exists, upload the lowest-numbered one (step 6) and stop. One upload per run.
2. **No private videos.** Josh wants every video on the channel public. If you find one of ours that is private or unlisted, make it public with `update_video_details`.
3. **Otherwise make a new episode** of this series (steps 1–7) and upload it.

## 0. Set up
```
git clone https://github.com/wilko344-star/port-solace /home/claude/port-solace   # use add_repo (owner wilko344-star, repo port-solace, access "push") first
sh /home/claude/port-solace/setup.sh /home/claude/port-solace             # deps, voice model, font, copies code to /home/claude/ep
cd /home/claude/ep
```
All rendering happens in `/home/claude/ep`. Files you make there must be copied back into the repo (step 7).

## 1. Write the script
- The next number is the highest `number` of that series in `episodes.json` + 1. Call it N. The episode id is `r<N>` for rules, `n<N>` for nights, `s<N>` for story (e.g. `r11`, `n2`, `s2`).

### rules: house style (follow Rules 8–10 most closely)
- Take the first unused idea in `STORY_IDEAS.md` under "Rules" and mark it used. If none is left, invent one that isn't a repeat.
- First person, British, deadpan. Lewis reads slowly and seriously, and the comedy comes from the story being daft.
- Structure: (a) the law, stated in line 1: "In Port Solace, ___ is illegal." (b) the absurd, enormous enforcer and the punishment. (c) A montage of 3–4 locals secretly getting round it (reuse the regulars where it fits: Derek the postman, Maggie, Ron and Steve, Biscuit, the ferret Mayor, The Captain gull, Mrs Prickett, Grandad Stan, the Duck, the Crab). (d) "The only one I worry about... is my ___." (e) The loved one gets caught in a big set piece. (f) A daft, warm twist. (g) Last line: "Port Solace. Rule number <N in words>."
- 18–21 lines, about 85–100 seconds. Short sentences. Use "..." for pauses. Word-by-word captions on.

### nights: house style (match the existing After Dark videos, not the lighthouse)
- Take the first unused idea under "Solace Nights" in `STORY_IDEAS.md`, or invent one.
- First person ("I"), a normal person at night in or near Port Solace (night shift, a dare, a drive, a phone at 3am). One wrong detail that escalates, then a final line that lands the scare. Creepy, never gory.
- 13–17 short lines, about 50–65 seconds.
- Look: very dark, desaturated teal-grey and black, flat simple shapes and silhouettes, heavy film grain and vignette, torch or lamp light as the only bright thing; glowing eyes are the scare image. Phone screens, CCTV, blueprints and signs carry information.
- Title card: small "PORT SOLACE", then "AFTER DARK" in big red condensed letters, then the title in white, over a dark sunset, palms and sea. End card: "SLEEP WELL, PORT SOLACE", then "Another story next week / Subscribe if you dare".
- Captions: one or two short lines in a dark rounded box with a red bar on the left, near the bottom. Not word-by-word.
- YouTube title `After Dark - <Title>`. Description in the style of "After Dark - Ward Nine": hook line, 2 sentences of setup, "An original scary story from Port Solace. Watch with the lights off 🔦", a comment question, "🔔 Subscribe for a new After Dark story every week.", "All characters, places and events are fictional.", hashtags.
- Note: `ep_r1.py` (the lighthouse) is in the Rules look, not this one. Before uploading it as "After Dark - The Lighthouse", re-make it in the After Dark look from the same script.

### story: the serial
- Read `STORY_BIBLE.md` first and follow it: characters, look, tone, what has happened, and the Season 2 plan. Write the first unticked episode, then add it to "What has happened", tick it in the plan, and adjust later plan items if needed so the next run can continue.
- Match the Season 1 look and caption style described in the bible.

- Save the script as `scripts_<id>.json` in the same shape as `scripts4.json`: `{"<id>": [["01", "line"], ...]}`.
## 2. Narrate
```
python3 tts_ep.py scripts_rN.json rN       # writes vo_rN_NN.wav and vo_rN_durations.json
```

## 3. Build the scenes
Copy `ep_r11.py` (rules), `ep_n7.py` (nights, After Dark look) or `ep_s21.py` (story, synthwave look) to `ep_<id>.py`. The After Dark and story looks live in `engine/style2.py` (boxed captions, title and end cards) and rewrite its scenes. Change `EPN`, load durations from `vo_rN_durations.json` (not `vo4_durations.json`), build captions from `scripts_rN.json`, set the output name `"Port Solace - Rule N - <Title>.mp4"`, and pick `RED` caption keywords (5–15 words that land jokes).

One scene per script line. Each scene is `scene(bg_draw, dyn, z=(zoom_start, zoom_end, cx, cy), rain=, fog=, post=, bright=)`: `bg_draw(c)` paints the still background once, and `dyn(c, t, T, st)` paints what moves each frame. The last line uses `endcard("RULE #N", ["NEVER ___"])` and is removed from captions (`CAPS.pop(...)`).

**Props you can reuse (import them):**
- `lib`: `figure()` (blocky toy person, many options: eyes open/closed/happy/narrow/wide/up, mouth line/o/shout/smile/grin/frown/tight, brows, hair, bun, glasses, hats bucket/peak/captain, cap, hood, view front/back, arm angles, step), `lighthouse`, `sea`, `sky`, `town`, `wall`, `railing`, `rocks`, `text_center`, `rrect`, `shaded`, `vgrad`
- `kit`: `gull()` (The Captain), `cloud()` with face, `bubble()` speech bubbles, `board()` signs, `umbrella`, `endcard`, `add_rain_region`, glow and beam layers
- `ep_r2`: `harbour_day` · `ep_r3`: `street` (high street) · `ep_r4`: `hall`, `table`, `MAG` (Maggie) · `ep_r5`: `ferret_sit` (Mayor), `bunting`, `town_hall`, `pig` (pigtails) · `ep_r6`: `pub`, `ron`, chairs · `ep_r7`: `dog` (Biscuit), `rays` · `ep_r8`: `crab`, `stan`, `notes` (music notes), `pitch`, `stall` · `ep_r9`: `prickett`, `lolly`, `field`, `star`, `speed_lines` · `ep_r10`: `duck`, `tub`, `foam`, `mum`, `bathroom`

Make new props the same way (cairo shapes plus `shaded()` for the toy look). Keep the look consistent with earlier episodes: chunky toy figures, grey rainy Port Solace, one bright accent colour.

## 4. Check before rendering
```
python3 ep_rN.py preview        # writes sheet_rN.jpg, one still per scene
```
Look at `sheet_rN.jpg` with the Read tool and fix problems before rendering. Common ones:
- the main subject is off-screen or cut off (giant things: keep the face in frame)
- the caption (centred around y=1330) hides a key face or sign text: move the subject up or the sign
- a figure is hidden behind another prop
- a stray line across the frame: call `c.new_path()` before `c.arc(...)` after drawing text
- a sign or joke that can't be read at phone size
Re-preview only the scenes you changed: `preview(S, DUR, ids=[...], name=...)`.

## 5. Render and check
```
python3 ep_rN.py render
```
Takes 3–5 minutes. Then pull 6 stills across the finished file with ffmpeg (`-ss` before `-i`) and look at them. Check the duration is roughly the narration plus padding, and the file is under 100 MB.

## 6. Upload (vidIQ first, Windsor.ai as fallback)
Josh has given standing approval (15 Dec 2026) for every run to publish its finished episodes publicly without asking him. Never make a video private.
- Video URL: `https://raw.githubusercontent.com/wilko344-star/port-solace/main/videos/<file>.mp4`. Keep each video under 95 MB. Commit and push first, then check the URL answers 200 with `curl -sI`.
- **vidIQ (main route, free plan = 3 YouTube uploads a day, resets 8am UK):**
  1. `vidiq_social_account_list` (platform YOUTUBE): use platformAccountId `UCke5mEhhPqJ4jbm9WRmPSIg` (Solace Files, @solacefiles00), only if canPublish is true.
  2. `vidiq_video_upload` with `url` = the raw link and the title → uploadId.
  3. `vidiq_social_post_draft_create`: media `[{type: video, id: uploadId}]`, text = description, one YOUTUBE destination with title, `privacyStatus: "public"`, `categoryId: 1`, tags from `episodes.json`.
  4. `vidiq_social_post_publish` with the postId and revision. Skip the paid polish offers (captions are already burnt in).
  5. Poll `vidiq_social_post_status` until completed; `platformPostId` is the YouTube id. If vidIQ says the daily limit is used, try Windsor below.
- **Windsor.ai (fallback, trial = 1 upload a day):** `youtube_upload_video` with account `208826` (Solace Files; never 189526, Josh's personal channel), `made_for_kids: false`, `privacy_status: "public"`, title/description/tags from `episodes.json`.
- Title formats (under 100 characters): rules `Port Solace - Rule <N> - <Short title>`; nights `After Dark - <Title>`; story `Port Solace S2 Ep<N> <Title>`.
- Videos uploaded through vidIQ can't be marked "made for kids" there; the channel default is not-for-kids. After upload, if Windsor is available, call `youtube_update_video_details` (account 208826) with `made_for_kids: false` to be sure.
- Add the video to its series playlist with Windsor `youtube_add_video_to_playlist` (account 208826): rules `PLBqS_27-QVmc`, nights `PLP1YSMKjFtgQ`, story: the `story_s2` playlist in `episodes.json` if set, otherwise skip and log it. (Tested and working 15 Dec 2026.)
- Record the YouTube id and date in `episodes.json`.
- If an upload fails, retry once. If it fails again, leave `youtube_id` null so the next run retries, and log the error in `RUN_LOG.md`.
- If both routes are at their daily limit, leave `youtube_id` null, log "daily limit, queued", and still finish and commit the new episode: later runs upload the queue oldest first.

## 7. Save everything back to the repo
Copy `ep_rN.py`, `scripts_rN.json`, `vo_rN_durations.json` into `episodes/`, the `vo_rN_*.wav` files into `episodes/audio/`, and the video into `videos/rule-NN-<slug>.mp4`. Add the new entry to `episodes.json` (with `series`, `number`, `file`, `title`, `description`, `tags`, `youtube_id`, `uploaded_at`). Add one line to `RUN_LOG.md`: `date | series | number | title | YouTube id or error`. Commit and push.

## Guard rails
- Never delete or edit videos already on the channel, and never touch comments.
- At most one new episode made per run (plus backlog uploads).
- If something is badly broken (render keeps failing, the upload is refused), log it in `RUN_LOG.md`, push, and stop. Don't upload a broken video.
- The Windsor.ai account is on a trial. If its tools report the trial has ended, log it and carry on with vidIQ only.
