# f4-Q10, step 2b: F-Q10-3, the word-counting contrasts with and without flagged words (fourth panel)

Run on 2026-11-27 (UTC, every time from `date -u`) by the step-2 analysis agent, a model agent working for the project
lead (not a person), under deposit 5's registration (section 4.10), the lead's decision 174 (item 3) and the entry's
step-2b amendment (hashed at 20:32:56Z, before any contrast was computed). It completes part 1 of f4-Q10. The primary and
parts 2 and 3 are not computed in this round (they need the long re-decode).

**Exploratory; not a test of H1-H10.** **The voice labels are model-coded, not checked by a person; the voice prompts were
developed on the 48 development creators.** Acoustic block statistics describe the sound, never a speaker's state or a
source.

> No measure in this study can tell whether a non-human source speaks; every measure describes the speech in these
> recordings and how the creators present it.

**Tier.** By-voice rows on the larger voice-eligible set of the 71 (decision 129.6: pass). Each narrowed set (the
I1-like interior set, the unit-rate set, the E5-like set) passed rule G0. No split record was read.

**Re-implemented, not rerun.** Rerunning the published chains (r3-P08's I1, E5, MR-18c) on a word stream without flagged
words would change unit boundaries and break the join with the voice labels, and I1's chain reads deposit 2's split record.
So each contrast was re-implemented from its published definition, once with every recognized word and once without the
words that step 2's filter rule flags. The values are this re-implementation's, not the published rows. One detail fixed
in code so that the two versions pair: a unit enters the unit-rate contrast only if it holds one or more syllable among its
unflagged words.

## What was run

| Step | Time (UTC) | What |
|---|---|---|
| Amendment | hashed 20:32:56 | `private/amendment.md` (step 2b) |
| Sets and rule G0 | 20:38:35; 20:38:39 | the three narrowed sets (memberships only), then guard_compare.py: all pass |
| Rows | 20:39:11 to 20:39:32 | the rows below |
| Public files | 20:41:15 to 20:41:20; again 20:54:05 (after f4-Q01's fix; no value of this entry changed); again on 2026-12-02 at 20:41:56 to 20:41:58 (corrections and figure footers; no value recomputed) | `public/` |

## F-Q10-3 (`data-f4-Q10-word-counting-forest.csv`, `fig-f4-Q10-word-counting-forest`)

Creator-balanced estimates, claimed against own, with their 90% t intervals; described, with no reading word:

| Contrast (40 to 49 creators each) | With every word | Without flagged words | Paired difference |
|---|---|---|---|
| I1-like: recognized syllables per second of interior time (log ratio) | -0.092 (-0.132 to -0.051) | -0.095 (-0.138 to -0.052) | -0.0036 (-0.0085 to 0.0012) |
| E5-like: fillers per 1,000 words | -0.188 (-0.597 to 0.221) | -0.207 (-0.617 to 0.204) | -0.0190 (-0.0647 to 0.0268) |
| E5-like: gaps of 1 s or more per 100 words | 0.258 (0.026 to 0.491) | 0.493 (0.159 to 0.827) | 0.2345 (0.1048 to 0.3642) |
| MR-18c's unit rate: mean log syllables per minute | -0.080 (-0.116 to -0.043) | -0.083 (-0.121 to -0.045) | -0.0036 (-0.0097 to 0.0026) |

Leaving out the flagged words barely moves the rate contrasts and the filler contrast. It roughly doubles the
claimed-minus-own difference in long gaps. By construction a gap is measured between consecutive kept words, so dropping a
flagged word joins the gaps on either side of it; no row here measures how often that happens.

## Multiplicity and privacy

K = 33 (about 1.65 readings beyond a margin expected by chance at half-margin effects). No cell rests on fewer than 5
creators; creator counts print as bands; no per-recording or per-creator value. Every public file passed the identifier
scan, the private-path scan and the name screen (0 hits).

> No measure in this study can tell whether a non-human source speaks; every measure describes the speech in these
> recordings and how the creators present it.
