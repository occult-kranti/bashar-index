# f4-Q03, step 2: the cross-creator correspondence ladder (fourth panel)

Run on 2026-11-27 (UTC, every time from `date -u`) by the step-2 analysis agent, a model agent working for the project
lead (not a person), under deposit 5's registration (section 4.3; step 2 of section 3.3), addendum 1 and the lead's
step-2 brief.

**Exploratory; not a test of H1-H10.** **The voice labels are model-coded, not checked by a person; the voice prompts were
developed on the 48 development creators.** Register rows are "lexical-subset scores", never Biber's scores; by voice they
carry the census note that the labeller reads ordinary English. "The creator dominates" never prints without the
difference-in-differences row beside it, and no value is set beside Wahbeh and Glick's on one scale.

> No measure in this study can tell whether a non-human source speaks; every measure describes the speech in these
> recordings and how the creators present it.

**Tier wording.** Unsplit on all eligible seen creators, as r3-P15 ran (200-token blocks inside one voice span, the
block set that passed decision 129.6), with the vocabulary and every standardisation fitted by fold on creators
disjoint from those read. Every narrowed set of 5 or more creators was checked by addendum 1's `guard_compare.py`,
unchanged (rule G0); a smaller set is not checked and its row reads "not computed".

## What was run, in order

| Step | Time (UTC) | What |
|---|---|---|
| Prespecification | hashed 19:26:17 | `private/prespec.md`: blocks, NAMES' mask, topics, folds, representations, and **T-B1a's family-to-class map and claimed-voice rule, fixed before anything ran** |
| Extract | 19:50:08 to 19:55:29 | shared with the step (NAMES' mask flags; claimed-voice self-naming keys; f4-Q03's instrument scopes) |
| T-B1a, printed first | 19:56:01 to 19:56:05 (hashed 19:56:13) | `public/data-f4-Q03-name-classes.csv`, before any rung; one header line reworded and the file rehashed at 20:50:46 (decision 177), and another on 2026-12-02 at 20:44:25 (no value changed) |
| Rule G0 | 19:56:13 to 19:56:18 | the narrowed sets of 5 or more creators, by guard_compare.py, unchanged |
| Amendment 1 | hashed 19:58:58 | `private/prespec-amendment-1.md`: recorded before any rung |
| The rows that print | 20:00:02 to 20:00:16 | the rows below |
| Public files | 20:03:32 to 20:03:36; again 20:53:15 to 20:53:20 (decision 177); again on 2026-12-02 at 20:42:24 to 20:42:26 (corrections and figure footers; no value recomputed) | `public/` |

## T-B1a: the name-class feasibility count, printed first (`data-f4-Q03-name-classes.csv`)

Creators holding one or more claimed-voice block in a recording of each class: open, fewer than 5 (not computable);
franchise-like, 10 to 19; unnamed, 50 to 59. Two classes are computable, so the entry does not reduce to creator against
topic. The map is a rule (deposit 3's L04 classes OPEN and FRANCHISE; any other listed being or collective in NAMES' store
is franchise-like; a recording with no keyed self-naming frame in its claimed voice is unnamed); no name prints.

## The primary (registration 4.3): not printed (privacy rule)

The milieu difference in differences (cross-creator, topic-matched distance, claimed-claimed minus own-own, same creator
pairs, content TF-IDF; margin 0.20 between-creator SD) reads **"not printed (privacy rule)"** and was not computed. The
following rows read "not printed (privacy rule)" too: T-Q03-1 in every representation (the function-word control, topic
shares, register, the widened mask), the topic-matched across-creator rungs, the same-class rung, the own-own halves rung,
the claimed-voice register centroid, both nulls and the middle model's span row. The resultant length is not computed.

**Expected decidability** (registration 4.3): "the difference in differences may decide only if 30 or more creators
qualify; the name rungs are expected to stay undetermined or not computed."

## The rows that print (each fitted and standardised on its own set)

- **T-Q03-2, Delta-name** (`data-f4-Q03-name.csv`): claimed-claimed and topic-matched, different minus same computable
  class (franchise-like, unnamed), standardised: **0.208 (crossed bootstrap 90% -0.164 to 0.615): undetermined** (40 to 49
  creators). Delta-creator: not computed (too few creators hold claimed blocks in two classes).
- **F-B1a, the claimed-own within-recording rung** (`data-f4-Q03-ladder.csv`): creator-balanced distances (90% t
  intervals) in each representation, a description read against no margin; every other rung reads "not printed
  (privacy rule)".
- **F-B1c, register map** (`data-f4-Q03-register-map.csv`): own talk, D1 0.495 (-0.257 to 1.247), D4 -0.534 (-0.743 to
  -0.324) (30 to 39 creators); own guided practice: not computed (fewer than 5 creators); the claimed-voice centroid:
  not printed (privacy rule); the resultant length: not computed.
- No figure is drawn: with one rung left per representation, the ladder and the map have nothing to compare.

## Account cells (`data-f4-Q03-accounts.csv`)

Shared milieu: not readable (not printed: privacy rule). Name convergence: not readable (Delta-name undetermined).
Claimed-voice style: not readable. Calendar and market: forbid nothing (absorbed).

## What is not computed, and why

Biber's tagger features (decision 138.3); the rule rows of the register lists (not computed in this round); F-B1b's
variance shares (run as step 2b, decision 174.3); the embedding arms (f4-Q16, class c); the rows above that read "not
printed (privacy rule)".

## Multiplicity and privacy

K = 33 (about 1.65 readings beyond a margin expected by chance at half-margin effects). No cell rests on fewer than 5
creators; creator counts print as bands; no fold value or size; no name, id, title or quotation. Every public file passed
the identifier scan, the private-path scan and the name screen (0 hits).

> No measure in this study can tell whether a non-human source speaks; every measure describes the speech in these
> recordings and how the creators present it.
