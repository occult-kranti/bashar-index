# f4-Q10, step 2: part 1, the filter rule (fourth panel)

Run on 2026-11-27 (UTC, every time from `date -u`) by the step-2 analysis agent, a model agent working for the project
lead (not a person), under deposit 5's registration (section 4.10), the programme's f4-Q10 card (part 1, "now") and the
lead's step-2 brief. **Part 1 only**: the primary (decode disagreement in the evidential-and-hedge class, record against
the larger-model re-decode), part 2 (I2, I3, part E, disagreement by word class, the input-change census) and part 3 (the
other-family recognizer) are **not computed in this round**: they need the long re-decode, part 3
also the package ruling.

**Exploratory; not a test of H1-H10.** **The voice labels are model-coded, not checked by a person; the voice prompts were
developed on the 48 development creators.** Acoustic block statistics describe the sound of the recordings (delivery and
recording conditions), never a speaker's state or a source; no person listened.

> No measure in this study can tell whether a non-human source speaks; every measure describes the speech in these
> recordings and how the creators present it.

**Tier wording.** Unsplit on all seen creators; the by-voice rows on the larger voice-eligible set's creators with words of
both voices in recordings of the audio pass (rule G0: pass), under the private tuning-pool guard. The control sets (all
seen creators with the control's words) were checked by rule G0 too (pass).

## What was run, in order

| Step | Time (UTC) | What |
|---|---|---|
| Prespecification | hashed 19:26:17 | `private/prespec.md` (the filter rule fixed before any count) |
| Sets and rule G0 | 19:56:00 (sets); 19:56:13 to 19:56:18 (G0) | the by-voice set passed |
| Rows, first run | 19:59:55 to 20:00:02 | the controls' sets had not yet been put through rule G0 |
| Sets and rule G0 again | 20:02:22 to 20:02:31 | the two control sets added to rule G0 (both pass); the by-voice set unchanged |
| Rows, second run | 20:02:31 to 20:02:38 | no rule changed |
| Positive control corrected | 20:53:08 to 20:53:15 | the prespecified comparison (below); the by-voice rows unchanged |
| Public files | 20:03:32 to 20:03:36; again 20:53:15 to 20:53:20 (decision 177); again on 2026-12-02 at 20:42:24 to 20:42:26 (corrections and figure footers; no value recomputed) | `public/` |

**The filter rule** (fixed in the prespecification): a recognized word sits in the 1-s block holding its midpoint; the
block is flagged when it holds no stored nucleus, or is digital silence (half or more of its frames) or lies near the
recording's floor (its 90th-percentile level under the recording's 10th percentile plus 6 dB), or when half or more of
its frames outside recognized speech (20 or more) carry the stored classes of sustained voiced tone, instrument-like tone
or music-like sound. 895 stored summaries were read.

## The controls, printed first (`data-f4-Q10-filter.csv`, `fig-f4-Q10-filter`)

- **Positive control (the inserted thanks phrase)**: the words of the segments that artefact filter v2 removes as inserted
  thanks are flagged more often than the kept words of the same recordings: share 0.280 against 0.194, difference
  **0.086 (90% t interval 0.045 to 0.127), so the control passes** (60 to 69 creators). **A departure, corrected**: the
  first coding compared the thanks words with every kept word of the creator's recordings with a stored summary, not only
  of the same recordings as prespecified; the independent check found it, and the control
  was rerun on the prespecified rule (decision 177). It passes either way, so the by-voice rows stand.
- **Negative control**: words in blocks with 4 or more stored nuclei are flagged at a share of 0.001; described.

## The by-voice rows

The flagged share of claimed-voice words minus that of own-voice words, within creator (40 to 49 creators; margin 5
points; no direction named): **any clause, 0.004 (-0.002 to 0.010): equal to the own voice within the margin (accounted
for)**, at 0.043 in the claimed voice and 0.039 in the own voice. By clause (described): no nucleus 0.002; digital silence
or near the floor 0.003; tone or music 0.000. About 4 in 100 recognized words fall in flagged blocks in either voice, and
the two voices do not differ beyond the margin on this rule.

## What is not computed, and why

F-Q10-3 (the word-counting contrasts with and without flagged words: r3-P08's I1, E5's rows, MR-18c's unit rate) runs as
step 2b (decision 174.3); words within 2 s of vocalisation frames (an input to f4-Q15, class c); the primary and parts 2
and 3: not computed in this round (they need the long re-decode; part 3 also the package ruling). Their prespecification is
written before any output of the long re-decode is read by voice. **f4-Q01's by-voice rows need part 2's word-class row
(T-Q01-1), so they are not computed in this round.**

## Multiplicity and privacy

K = 33 (about 1.65 readings beyond a margin expected by chance at half-margin effects). No cell rests on fewer than 5
creators; creator counts print as bands; no per-recording or per-creator value; no audio, name, id, title or quotation.
Every public file passed the identifier scan, the private-path scan and the name screen (0 hits).

> No measure in this study can tell whether a non-human source speaks; every measure describes the speech in these
> recordings and how the creators present it.
