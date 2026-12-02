# f4-Q03, step 2b: F-B1b, the variance shares (fourth panel)

Run on 2026-11-27 (UTC, every time from `date -u`) by the step-2 analysis agent, a model agent working for the project
lead (not a person), under deposit 5's registration (section 4.3), the lead's decision 174 (item 3) and the entry's
step-2b amendment (hashed at 20:32:56Z, before any share was computed).

**Exploratory; not a test of H1-H10.** **The voice labels are model-coded, not checked by a person; the voice prompts were
developed on the 48 development creators.** Register rows are lexical-subset scores, never Biber's scores; by voice they
carry the census note that the labeller reads ordinary English.

> No measure in this study can tell whether a non-human source speaks; every measure describes the speech in these
> recordings and how the creators present it.

**Read this beside the difference in differences, which is not printed.** f4-Q03's primary (the milieu difference in
differences) reads "not printed (privacy rule)". "The creator dominates"
never prints without that row beside it, so nothing here is read as a statement about a shared register or a source.

**Tier.** Unsplit on all eligible seen creators: 200-token blocks inside one voice span (the block set that passed
decision 129.6). Vocabularies and standardisations fitted by fold on
creators disjoint from those read (step 2's folds rule). Under the private tuning-pool guard.

## What was run

| Step | Time (UTC) | What |
|---|---|---|
| Amendment | hashed 20:32:56 | `private/amendment.md` (step 2b) |
| Run | 20:39:39 to 20:41:10 | fold fits; shares, bootstrap and permutation band |
| Public files | 20:41:15 to 20:41:20; again 20:54:05 (after f4-Q01's fix; no value of this entry changed); again on 2026-12-02 at 20:41:56 to 20:41:58 (corrections and figure footers; no value recomputed) | `public/` |

## F-B1b (`data-f4-Q03-variance-shares.csv`, `fig-f4-Q03-variance-shares`)

The share of block-pair distance carried by "same creator", "same name class" and "same topic": Shapley shares of the
R-squared of a main-effects regression over the block pairs of one voice, in points of 100, with the residual. The creator
share has a 90% creator-bootstrap interval and is read against the creator-level permutation band (and against 5
points), never against 0.20 SD.

| Representation, voice | Creator share (90%) | Against the band | Name class | Topic | Residual |
|---|---|---|---|---|---|
| content, claimed | 7.3 (5.7 to 9.4) | outside (above); 5 points or more | 0.4 | 1.6 | 90.7 |
| content, own | 5.3 (4.1 to 7.7) | outside (above); 5 points or more | 0.1 | 0.8 | 93.8 |
| function words, claimed | 4.7 (1.8 to 9.9) | outside (above); under 5 points | 0.0 | 0.3 | 94.9 |
| function words, own | 1.2 (0.9 to 1.8) | outside (above); under 5 points | 0.0 | 0.2 | 98.6 |
| topic shares, claimed | 5.0 (2.6 to 9.1) | outside (above); under 5 points | 2.9 | 8.2 | 83.9 |
| topic shares, own | 6.7 (2.4 to 12.7) | outside (above); 5 points or more | 0.1 | 7.2 | 86.0 |
| register, claimed | 0.1 (0.1 to 0.2) | outside (above); under 5 points | 0.1 | 0.1 | 99.8 |
| register, own | 0.1 (0.1 to 0.4) | outside (above); under 5 points | 0.0 | 0.0 | 99.8 |

The permutation bands lie near zero, so every creator share sits above its band; only the content rows (both voices) and
the own-voice topic-share row reach 5 points (the claimed-voice topic-share row prints 5.0 and lies just under 5 before
rounding). Most of the block-pair distance is residual in every representation. The
name-class share is under 1 point except in the claimed-voice topic-share row (2.9). In the topic-share representation the
topic share is large by construction, since a block's topic comes from the same frozen topic model.

## Multiplicity and privacy

K = 33 (about 1.65 readings beyond a margin expected by chance at half-margin effects). No cell rests on fewer than 5
creators; the set prints as a band; no fold value; no name, id, title or quotation. Every public file passed the
identifier scan, the private-path scan and the name screen (0 hits).

> No measure in this study can tell whether a non-human source speaks; every measure describes the speech in these
> recordings and how the creators present it.
