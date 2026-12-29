---
name: aviation-retention
description: Structure, pace and check an episode of the aviation / Cold War machines channel so viewers keep watching. Use when outlining or writing an episode script, planning the scene list, choosing the opening and ending, timing narration, or reviewing a cut or a published episode's retention graph. Also use when the user asks how to make a video "cuốn hút", "giữ chân người xem", or why viewers leave.
---

# Aviation retention

**Sources**
- 5 competitor videos measured with `dissect` on 29/12/2026:
  - Mustard: MiG-25 (14.1M views) and Boeing 2707 (13.1M).
  - Airspeed: F-82 (1.07M) and Spirit of St. Louis (2.37M).
  - Found And Explained: CIA D-21 drone (297k, weak for that channel; used as contrast).
- YouTube Help.
- Evidence: `research/reports/17_giu_chan_nguoi_xem.md`. Sections 6–7 hold per-video notes; 7.1 holds the raw speech and sound numbers. Raw output is in `research/evidence/hang_khong/dissect/`.

**Project rules win over this skill:**
- `docs/QUY_TRINH.md`;
- `docs/LUAT_PHONG_CACH_HANG_KHONG.md` (called "style rule §N" below);
- `HANDOFF.md` section 2.

**What the tags mean:**
- **observed (n/5)**: seen in n of the 5 videos. This describes what competitors did, not proof that it holds viewers. Five videos from three channels is a small sample.
- **replay**: YouTube's "most replayed" graph. It shows where people watched a moment more than once, which can mean rewatching, seeking or skipping an ad. **It is not retention data.**
- **guide**: YouTube Help.
- **choice**: an editorial decision for this channel, not measured.

Use the patterns below as a menu, not a template. Real retention data from our own episodes (section 8) overrides every number here.

## 1. The episode question and the anti-template rule

Each episode is built around **the engineering problem that decided the machine's fate** (style rule §1).
- Write that problem as one plain question before outlining. Example: "Why did the F-82 need two cockpits?"
- The title and the opening must make that premise clear. Whether the narration asks it word for word is a choice (section 2).

**Templated content is the main monetisation risk.** This comes from YouTube's July 2026 clarification, report 17 §4.
- Vary these across the channel: how the story opens, what carries the explanation (film, animated drawings or document pages), where the answer lands, and how it ends. A new episode should not repeat the previous one on most of these.
- Changing the runtime alone does not count.
- Keep a one-line log per episode of these choices in the episode's outline file, and compare it with the previous episode before writing the script.
- Most screen time stays full-frame film (style rule §2). The rotation changes what *explains* the problem, not the film share.

## 2. Opening

| Pattern | Evidence |
|---|---|
| **Start on the story.** No logo intro, no "welcome back", no sponsor or merch line before the story starts | observed (3/4 non-weak videos start straight on the story; MiG-25 opens with a 14 s sponsor read). The weak D-21 had a sponsor line at 0:00, merch at 0:55 and a 50 s ad at 2:02. Its two largest replay peaks fall right after them (probably ad skipping; inferred). **choice** for this channel: nothing before the story |
| **Make the premise clear early** (working target: within about 30 s, a choice), for example by asking the question aloud, showing what was lost, or opening on a mystery | observed: Airspeed asks the title question aloud (Spirit 0:00, F-82 0:21). 2707 asks no question; it lists what the plane would have done and ends on "This would have been America's answer to Concorde." MiG-25 ends its opening on a mystery |
| **Make the oddity or the stakes concrete** with specific details or numbers, for example "Not a narrow slit, not a tiny windshield, but nothing directly ahead of the pilot at all" | observed (Airspeed both; 2707 uses numbers) |
| **End the opening before giving the answer.** A promise line, a title card or a held beat are options. Use one only when it serves the story | observed: Spirit promises at 1:05; 2707 holds 9.1 s on title and music; F-82 has no pause longer than 1.4 s |
| **Opening picture:** moving footage, ideally the very moment of the problem. Framing follows style rule §5 (resolution and 4:3 crop rules) | style rule §5. Competitors open on 3D renders (F-82, 2707), on landscape (MiG-25) or on a 3D plane over water (Spirit) |
| The channel name, if shown, comes after the premise and stays short | observed (F-82: about 2 s at 0:18). **choice** |

Opening lengths seen: F-82 28 s, MiG-25 about 51 s, Spirit about 70 s.

Opening types to rotate:
1. **Question first** (Airspeed).
2. **Dated scene first** (MiG-25: a 1971 interception that ends on a mystery).
3. **Lost promise** (2707: what it would have done).

Verify every fact in the opening against original records (style rule §7); do not reuse a competitor's wording.

**Intro metric (guide):** YouTube Studio's Intro figure is the share still watching at 0:30. YouTube Help labels 50% or more "above typical". "Typical" compares with the channel's own recent similar-length videos, so it means little until we have several episodes. vidIQ suggests above 60% (secondary source). None of the 5 competitors' figures are public.

## 3. Narration

| Pattern | Evidence (report 17 §7.1) |
|---|---|
| **About 150 words per minute over the whole video** | observed (5/5: 148–159). **working target 145–160** |
| Short, plain sentences | observed: averages 13.4–22.6 words. The fastest-cut video (Spirit) has the shortest |
| Numbers carry the story, each with source, scope and US units first | observed: many number mentions (43–79). Rules: style rule §7. No quota |
| Few direct questions | observed (0–4 per video, including the opening) |
| Almost no "you" | observed ("you" 0–1.0 per 100 words). No filler and no "like and subscribe" in the body: **choice** |
| Music bed 8–13 dB under the voice | observed (5/5) |
| Narration loudness −18 to −14 LUFS integrated, true peak at or below −1 dBTP | project contract (`studio/CONTRACT.md`; `colab-voice` normalises to −16). Competitors' full mixes measured −15.6 to −20.5 |

## 4. Structure

There is no fixed arc. Let the events decide the order and length of chapters. Patterns seen:

- **Airspeed (both):** the answer to the title question is held for the final chapter and given in one quotable line ("While a forward window made flying easier, fuel made Paris possible."), then the video links to another episode. Spirit's chapters run: why no front window, the race across the Atlantic, inside the plane, the flight, what happened after, why the window was sacrificed.
- **Mustard (both):** the answer is revealed gradually across chapters. The MiG-25 builds to a twist (transcript in its `facts.md`): Western intelligence read it as an agile fighter, and the 1976 defection showed a heavy steel interceptor.

**Turn lines.** Some chapter breaks end on a line that turns the story, for example "just not in the way the Soviets were expecting" (MiG-25) and "And suddenly, its strange shape started to make more sense. But…" (F-82).
- The top replay window in 3 videos sits on or right next to such a line: MiG-25 4:44–4:52, F-82 6:37–6:44, Spirit 6:38–6:45. This is replay evidence, not retention evidence.
- Use a turn line where the story really turns. **Do not put one at every chapter break**; a device repeated at every break is the kind of sameness section 1 warns against (choice).
- A held beat of picture and music after a turn is optional. MiG-25 holds 3–7 s; F-82 never pauses longer than 1.4 s.

**Moments that drew replays**, worth looking at when deciding where to spend build time:
- how it worked: F-82 5:00 (two bodies moving as one aircraft), D-21 4:17 (launch from the mothership);
- crew layout: F-82 3:02, Spirit 3:16;
- a comparison chart: MiG-25 1:19 (bombers by year, speed and altitude).

Cover a mechanism with an animated drawing (scene type B). Comparisons go in a chart or spec card that builds (type D). Do not explain a mechanism over a static photo.

**Chapters (choice):** add YouTube chapters. 4 of 5 competitors had them; the 2707 did not. Titles can be questions or statements, for example Spirit's "Why the Window Was Sacrificed".

## 5. Ending

- **Make the answer to the title question unmistakable**, ideally in one clear line. It can come last (Airspeed) or earlier, followed by its consequences (Mustard), as the events suggest.
  - Do not undercut it with a shrug. The weak D-21 ends on "this whole drone technology never really even worked".
- **End by pointing somewhere**: usually a link to another episode of this channel with a new oddity, or a deliberate closing image. Not a request to subscribe.
  - observed: Airspeed chains its videos, F-82 → Spirit → Bell X-1.
  - Vary the wording and the kind of link between episodes.
- Sponsor or promo, if ever, goes after the story. **choice**. Competitors differ: MiG-25 has both an opening sponsor read and an end promo; 2707 has its ad only at the end.
- The final scene and next-episode line use at least two pictures (style rule §9).

## 6. Picture pacing

| Pattern | Evidence |
|---|---|
| **A new picture about every 2.3–3.5 s on average**: 17–26 picture changes per minute, counting cuts, dissolves, a label or line appearing, a chart bar growing | observed (5/5: 17.1–25.7). **working target 18–26** |
| Hard-cut shot median about 4–5 s | observed (3 hard-cut videos: 4.2, 4.3, 4.4 s). Mustard uses dissolves, so its medians (2707: 7.1 s; MiG-25: not measurable) are unreliable |
| Static image no longer than about 7 s; spec card at most about 6 s | style rule §9 |
| Story text and numbers appear when the narration says them. Source labels match `rights.json` | style rules §6 and §9. Keeping the source label on screen for the whole shot: **choice** |
| Faster cutting for story and stakes, slower for explanations | **hypothesis**, not measured |

**Competitor visual types worth adapting**, built in Remotion from real material and following our style rules:
- framed archive film with a short caption;
- original documents and drawings on a surface, with hand annotations;
- maps with an animated route and the distance on them;
- a comparison chart of earlier machines;
- old newspaper headlines.

Do not copy their photoreal 3D (style rule §8).

## 7. Check a draft and a render

**Outline and script check.** Write the opening, each chapter's last line, the answer line and the closing link as plain text first. Then confirm:

1. Nothing comes before the story, and the premise is clear within about 30 s.
2. The opening does not give the full answer away.
3. Turn lines appear only where the story turns.
4. Each mechanism has its own moving scene.
5. The question is answered clearly by the end, in the last chapter or built up across chapters. The story is not undercut afterwards, and the ending points somewhere: another episode, or a deliberate closing image.
6. The outline differs in substance from the previous episode (section 1 log).
7. Every on-screen and spoken number comes from an original record, with scope and US units first (style rule §7; `fact-check-workflow`).
   - Words like "first", "fastest", "only" and "never" need the exact scope.
   - On the Spirit video, a comment pointing out that Alcock and Brown had already crossed non-stop in 1919 got 700 likes.

**Render check.** Run `dissect` on our own MP4 from the repo root, in Bash or PowerShell.

Example for episode `av01` (replace both names):

```bash
PATH="$PWD/tools/media/bin/tesseract:$PATH" uv run .claude/skills/dissect/scripts/dissect.py studio/out/av01.mp4 --out build/av01/dissect --threads 4
```

```powershell
$env:PATH = "$PWD\tools\media\bin\tesseract;$env:PATH"; uv run .claude/skills/dissect/scripts/dissect.py studio/out/av01.mp4 --out build/av01/dissect --threads 4
```

To measure one section only (for example a hard-cut stretch), cut it first with `ffmpeg -ss START -to END -i studio/out/av01.mp4 -c copy build/av01/part.mp4` and run the same command on that file.

Then read `facts.md` in the output folder:

| Line in `facts.md` | Section | Working target |
|---|---|---|
| `wpm overall` | Speech | 145–160 |
| `picture changes/min including cuts` | Pacing | 18–26. If the edit uses many dissolves, the cut count is unreliable; use this line |
| `Shot length: … median` | Pacing | about 4–5 s for hard-cut sections |
| `Loudness: … LUFS integrated` | Sound | full mix, for comparison with competitors (−15.6 to −20.5). The narration contract (−18 to −14 LUFS, true peak ≤ −1 dBTP, `studio/CONTRACT.md`) is checked on the narration WAVs by the studio's own checks, not here |
| `about N dB under the voice` | Sound | 8–13 |
| first story word | check `Transcript` by eye | the story starts at once, or after a deliberate film-only open |

These are working targets, not limits: anything outside a range is fine if it is intentional, with the reason written in the episode notes. Contract limits in `studio/CONTRACT.md` are not waivable.

## 8. After publishing

These intervals are proposals.
1. Check YouTube Studio's audience retention graph about 2 days and about 7 days after release.
2. Log the 30 s Intro figure, then each dip and spike with its timestamp and what was on screen.
3. Write down several possible reasons for each:
   - **A dip** can mean the opening missed the promise, but also a slow section, a confusing moment or a natural exit point.
   - **A spike** can mean rewatching, sharing, seeking or confusion.
4. Change the format only when the same pattern shows up again in later episodes.
5. Record the findings in report 17 and update the working targets in this skill.

## 9. What not to copy

- Competitors' footage, 3D renders, music, wording, titles and thumbnails. Learn rhythm and structure only (`HANDOFF.md` section 2).
- "Created entirely by humans" claims. This channel uses an AI voice.
  - Several highly liked F-82 comments praise human-made work, so the voice has to sound natural and the facts have to be exact.
  - Disclose AI use as YouTube's altered or synthetic content setting requires, following the project's publishing steps (`HANDOFF.md`, `docs/QUY_TRINH.md`).
