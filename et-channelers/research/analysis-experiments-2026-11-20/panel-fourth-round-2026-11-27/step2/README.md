# Fourth-round panel, step 2: the by-voice and label-based rows

Exploratory; not a test of H1-H10. Cue counts, sense not resolved, precision unknown. **The voice labels are model-coded,
not checked by a person; the voice prompts were developed on the 48 development creators.** Agreement, never accuracy. A
reading is a description, never a finding.

> No measure in this study can tell whether a non-human source speaks; every measure describes the speech in these
> recordings and how the creators present it.

Step 2 of deposit 5's order of runs (registration section 3.3) ran on 2026-11-27 (UTC, every time from `date -u`), after
addendum 1 (PR #135) and step 1's compute, under the lead's step-2 brief and decisions 146, 154, 156, 162, 166 and 172; the
independent check's corrections are decision 177's. It was run by the step-2 analysis agent, a model agent working for the
project lead (not a person). Each computed entry's prespecification, with the step's common rules, was hashed at
19:26:17Z, before any count; the Python runs went from 19:49:47Z to 20:04:15Z, and from 20:53:08Z to 20:53:20Z for
decision 177's corrections, with the long re-decode paused. No model or API call was made; nothing was committed.

**What was checked.** Step 2 had one independent check, whose points are corrected, and a second check was stopped at the
owner's request after part of it (the points it had raised by then on privacy and on errors of fact are corrected too);
step 2b had no completed independent check.

**Tier wording.** By-voice and other label-based rows read on the larger voice-eligible set of the 71 (addendum 1's
sets; decision 129.6's check: pass), under the private tuning-pool guard (registration 2.3: a reading beyond the margin
also needs the same sign of the point estimate inside and outside the 48, computed privately and never printed). No row
prints by development membership, fold or half. f4-Q04's class-3 rows print on the 48; the 71's cells
read "not printed (privacy rule; decision 166)".

**Rule G0.** Every set of 5 or more creators that a registered restriction narrowed (a cue minimum, a thin rule, an
exclusion, a match, a stratum, a window) was formed from memberships only and checked by addendum 1's `guard_compare.py`,
unchanged (a byte copy whose SHA-256 was checked, run from the step's own folder), before its outcome was read; a smaller
set is not checked and its row reads "not computed". Where a set did not pass, its rows read "not printed (privacy
rule)" and their outcomes were not computed. No two printed rows of one measure rest on sets nested 1 to 4 apart. The
order, stated exactly: the sets were formed from 19:55:44Z and checked from 19:56:13Z to 19:56:18Z, before any row but
T-B1a (printed first, as registered) was read (the outcome file was hashed at 19:58:58Z and rewritten at 20:02:31Z with
the added sets); f4-Q10's two control
sets were added to rule G0 after a first run of its rows (19:59:55Z to 20:00:02Z) and checked at 20:02:27Z to 20:02:31Z
(both pass), and its rows were run again; f4-Q04's sets were formed again at 20:01:45Z after step 1's files changed (the
same memberships), its rows read at 20:01:47Z to 20:01:48Z and the guard file on disk is that of 20:02:31Z (a formal
check: the values are step 1's).

**Placebos (decision 154).** Every use of r3-P42's matched-placebo generator sorted the vocabulary, the recordings and the
candidates canonically before the seeded draw (seed 2026112767, one stream per entry); each band is the central 90% of
200 draws, and its Monte Carlo spread over 10 reseeded draw sets prints beside it.

## The entries

| Entry | Primary (registered) | Step-2 reading | Folder |
|---|---|---|---|
| f4-Q01 | EV-POOLED in first-person claimed-voice interiors over the own voice | **not computed in this round**: its by-voice rows need f4-Q10's word-class row (T-Q01-1), which is part 2 of f4-Q10 and needs the long re-decode | [f4-Q01](f4-Q01/README.md) |
| f4-Q03 | the milieu difference in differences (content TF-IDF) | T-B1a printed first (two computable name classes); the primary **not printed (privacy rule)**; Delta-name 0.208 (-0.164 to 0.615): undetermined | [f4-Q03](f4-Q03/README.md) |
| f4-Q04 (class-3 rows) | (the primary is step 1's) | class 1 against corrected class 3: -0.146 (-0.880 to 0.844), undetermined; den-1 and et-1 bands undetermined; the ordinary-salience cell not readable | [f4-Q04](f4-Q04/README.md) |
| f4-Q06 | the claimed-over-own log balance of inner over outer authority directives | **-0.101 (90% -0.592 to 0.391): undetermined**; every sensitivity row of the primary undetermined | [f4-Q06](f4-Q06/README.md) |
| f4-Q08 | the claimed-over-own ratio of the balance index's odds (TECHNO against LINEAGE) | **not computed (too few terms or creators)**: TECHNO thin on the voice-eligible set | [f4-Q08](f4-Q08/README.md) |
| f4-Q10 (part 1) | (the primary is not computed in this round) | the filter rule's positive control passes (corrected to the prespecified comparison, decision 177); the flagged share, claimed minus own: 0.004 (-0.002 to 0.010), equal within the margin (accounted for) | [f4-Q10](f4-Q10/README.md) |
| f4-Q11 (voice rows) | (the primary is step 1's: described only, decision 129.9) | claimed over own: wire and signal, radio, computing and network undetermined; recording and playback, screen and programme not computed (thin) | [f4-Q11](f4-Q11/README.md) |

**Multiplicity.** K = 33 primaries for the fourth panel (registration 2.7): about 0.05 x 33 = 1.65 readings beyond a
margin or band would be expected by chance at half-margin effects (the third panel: 56 and about 2.8). Step 2 holds no
primary reading beyond a margin. Two described rows read beyond the margin: f4-Q06's position-matched outer-directive
ratio and f4-Q08's science-vocabulary ratio (both claimed over own); neither is a primary, and neither is a finding.

## What each folder holds

`README.md`, `status.json` (the SHA-256 of every public file), `contacts.md` and `public/` (data CSVs with a commented
header; PNG at 200 dpi without text chunks; PDF without document information). Each computed entry's prespecification, its
amendment where there is one, its private results, and the step's code, extract, sets and guard files stay in `private/`
and `common/` and are never published; their hashes are in [`hash-record.md`](hash-record.md).

## Privacy

No cell rests on fewer than 5 creators; no histogram over a banded set; creator counts print as bands of their set;
shares of creators print in word bands; no fold or half value; no name, id, title or quotation; list terms are named
only where 5 or more creators of the row's set use them. Every public file passed an identifier scan (every creator code
of the creator-sets file, every audio key and video id of the ledger, and the creator codes' hash prefixes as needles), a
private-path scan and a name screen against the repository's people and channel files, rerun on 2026-12-02 after the
corrections with the hash record in place: 0 hits; no PNG text chunk and no PDF document information.

## Notes

1. **f4-Q03's primary reads "not printed (privacy rule)"**; that row needs nothing more (decision 174).
2. **Not computed in this round, because they need the long re-decode**: f4-Q01's by-voice rows, the primary among them,
   and f4-Q10's primary and parts 2 and 3.
3. **Rows that no step's code covered run as step 2b (decision 174.3)**: the voice-free family prevalence of f4-Q01 and
   f4-Q06, f4-Q06's F-A5a, F-Q06-1 and F-A4c, f4-Q03's F-B1b and f4-Q10's F-Q10-3. f4-Q08's F-B2c form stays moot while
   REJECT is thin. **Not computed in this round**: f4-Q03's rule rows of the register lists, and f4-Q06's T-Q06-1 and
   page-base origin narratives.
4. **Decision 177's corrections** are applied: final wording; f4-Q06's economy strata print readings only; thin
   families print no value; "the long re-decode" for the re-decode's name; f4-Q10's positive control on the prespecified
   comparison, with its figure; the order of rule G0 stated above; f4-Q04's header and 71 cells; f4-Q08's empty
   term-influence table has its "not computed" row.
5. **Finished on 2026-12-02.** The agent that computed step 2 stopped on 2026-11-27 after the corrected files were
   written. Another model agent checked each correction against the files, finished the wording, reran the scans and
   rehashed every file. No value was recomputed.
6. **Corrected on 2026-12-02, after the second check was stopped.** Rows that are not printed say so in general words;
   f4-Q06's guided-practice row prints its reading only; f4-Q10's negative control prints an open band of creators, its figure
   draws the four shares as points, and its superseded control value is no longer printed; a value that rounds to zero
   prints without a minus sign; the margin is left empty beside a row that prints no estimate; f4-Q11's recording row carries the labeller note; every figure carries a footer with the status, the registered notes and the
   agnosticism line, and was redrawn from the stored results; some times and reasons were corrected. No prespecification,
   amendment, reading or value changed.

> No measure in this study can tell whether a non-human source speaks; every measure describes the speech in these
> recordings and how the creators present it.
