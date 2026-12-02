# r3-P30 version 2: the calibration battery for interval methods

**Exploratory; not a test of H1-H10.** A calibration act on label-free analogues: no rule is tuned, no contrast is read, no label is read and no published entry is re-read. A reading A is never called a finding.

> No measure in this study can tell whether a non-human source speaks; every measure describes the speech in these recordings and how the creators present it.

Fourth-round panel, deposit 5, addendum 2: r3-P30 version 2 (f4-Q09 (ii)), run to its public card [`addendum-1/r3-P30-v2-card.md`](../addendum-1/r3-P30-v2-card.md) (SHA-256 `dcf3e7cf442b2940c335d5a42dd6a0c66936bc915b77fb1c1d98dfe51743ce4b`), under decisions 145, 156 and 159 ([lead decisions](../../../lead-decisions.md)). Written by the calibration-battery agent and, after the run, by two other model agents working for the project lead (none is a person); finished on 2026-12-02. Times are UTC from the clock. Code, pools, raw outputs and the run's ledger are kept privately; the hashes of the public files, the code and the ledger are in [`hash-record.md`](hash-record.md). What was and was not checked independently is in the section 'After the run'.

## What ran

- **Code** hashed at 2026-11-27T18:01:21Z before the first cell: `v2lib.py` `1fcd304614e2fcab07f2546742ede76e12129806b4b1bfb62ceb44421eb88aab`, `build_pools_v2.py` `100292d6ae1cc60053d7e813967931a1ebe3e91bd5f2d71d949b08f3b759b348`, `run_battery.py` `03f475aaa562c95027b3e05960ed61184fc7efe92b0faaf6ee3c71f66a99341f`. The public writers (`write_public_v2.py`, `write_readme_v2.py`) were hashed separately before they read any output of the full run (decision 159).
- **Run:** one worker, the guarded environment, started 2026-11-27T18:02:00Z; cells finished 2026-11-30T12:59:27Z. 18 choice cells by 25 counts; 6,848,000 simulated data sets in all, as the card's section 6 gives them. Base seed 2026112771.
- **r3-P30's nine classes** ran through r3-P30's own `run_cell` (its `battery.py`, unchanged, hash `24367d51...88cf`), with three of its constants replaced: the data sets per cell, the base seed and the counts. Before the run, r3-P30's original grid for `B1_share_one_recording` with r3-P30's constants reproduced r3-P30's published rows exactly (9 choice rows and 36 coverage-grid rows; a test, never a result).
- **New classes:** the precision-weighted slope class (three residual-variance scenarios), the kappa class (two estimands), cross-fitted standardised contrasts, paired persistence and the ICC class (two forms).
- **Not run:** `reml_satt` and `reml_kr` read "not run (package ruling pending)" (decision 145.2). No home-made substitute was written; choices are made among the other candidates.

## How to read the tables

- **Holds (smoothed, binding):** the Monte Carlo 95% interval of the coverage overlaps 0.88 to 0.92, and the lower end of each one-sided miss's Monte Carlo 95% interval is 0.07 or less. r3-P30's deposited rule prints beside it and never binds.
- **Choice:** the cell's default if it holds; otherwise the narrowest holding method; if none holds, the method with the smallest coverage error is named and flagged.
- **Reading a count:** an exact count on the grid reads its own row. An exact count off the grid reads the largest grid count at or below it. A printed band reads `interval-choice-v2-bands.csv`. Below 5: not computed.
- **Where no method holds** at a count, the registered reading rules of deposits 5 and 5a stand unchanged. The row carries the note "no interval method holds at this count in r3-P30 version 2" (decision 145.3).
- **Readings table and figure:** `data-r3-P30v2-readings.csv` and `fig-r3-P30v2-readings` read the named method at every count, including the cells and counts where no method holds, and carry no flag. Those rows and lines are not calibrated readings (listed in the reading notes below).
- **f4-Q07's slopes** take the slope class's scenario-rule choice at their count (`T-Q07-2-slope-choice.csv`).
- **Every other fixed interval** of deposits 5 and 5a stays fixed. Version 2's choice prints beside the row, and a different method prints as a limitation of that row.

## Each cell's choice, in short

v2: version 2's choice by grid count (* = no method holds; the method named has the smallest coverage error). r3-P30: its printed choice by its own grid (2,000 data sets, its own rule; * = flagged there).

| Cell | v2 choice by count | r3-P30's printed choice |
|---|---|---|
| `A_log_ratio` | 5 to 8: re_hksj_floor; 9 to 71: re_hksj | 5 to 8: re_hksj_floor; 12 to 18: re_hksj; 23: re_hksj_floor*; 30: re_hksj; 40: re_hksj_floor; 50: re_hksj; 71: two_stage* |
| `B_share_difference` | 5 to 23: t_cm; 29: hl; 30: t_cm; 39 to 71: hl | 5 to 8: t_cm; 12: hl; 18: t_cm; 23: hl; 30: t_cm*; 40: hl; 50: re_hksj_floor; 71: re_dl |
| `B1_share_one_recording` | 5 to 71: t_cm | 5: boot_t; 8 to 71: t_cm |
| `C_standardised` | 5: hl; 8: two_stage; 9 to 11: two_stage*; 12 to 14: two_stage; 18 to 23: boot_t; 29: t_cm; 30: boot_t; 39 to 71: t_cm | 5: t_cm*; 8: hl*; 12: two_stage*; 18: two_stage; 23: boot_t; 30 to 71: t_cm |
| `D_superiority` | 5: t_cm*; 8: hl; 9: t_cm*; 10 to 11: hl*; 12: t_cm*; 14 to 60: two_stage*; 67 to 71: two_stage | 5: re_hksj_floor*; 8: hl*; 12 to 18: t_cm*; 23 to 40: two_stage*; 50: re_hksj_floor*; 71: two_stage |
| `E_rank_correlation` | 5 to 71: t_cm | 5 to 71: t_cm |
| `F_slope` | 5 to 8: hl*; 9 to 30: t_cm*; 39 to 40: boot_t*; 48 to 71: boot_t | 5 to 8: hl*; 12 to 23: t_cm*; 30 to 50: boot_t*; 71: boot_t |
| `G_few_recordings` | 5: re_hksj*; 8 to 71: t_cm | 5: boot_t; 8: hl; 12 to 71: t_cm |
| `H_rare_counts` | 5 to 71: t_cm | 5: hl; 8 to 71: t_cm |
| `F_slope_pw_s30` | 5 to 71: t_cm | no r3-P30 class |
| `F_slope_pw_s365` | 5: re_hksj_floor*; 8 to 11: t_cm*; 12 to 71: t_cm | no r3-P30 class |
| `F_slope_pw_s3650` | 5: re_hksj_floor*; 8 to 14: re_hksj; 18 to 71: t_cm | no r3-P30 class |
| `K_kappa_diff` | 5 to 18: jack_t; 19: jack_t*; 20: jack_t; 22: jack_t*; 23 to 40: jack_t; 48 to 59: kb_basic; 60 to 70: kb_pct; 71: kb_basic | no r3-P30 class |
| `K_kappa_single` | 5: kb_t*; 8: jack_t*; 9 to 10: kb_t*; 11: jack_t*; 12 to 23: kb_t*; 29 to 40: kb_t; 48 to 71: kb_bca | no r3-P30 class |
| `C_standardised_xfit` | 5: t_cm; 8 to 19: two_stage; 20 to 71: t_cm | no r3-P30 class |
| `P_paired_persistence` | 5 to 18: t_cm; 19 to 20: t_cm*; 22 to 29: t_cm; 30: t_cm*; 39 to 49: t_cm; 50 to 59: t_cm*; 60 to 71: t_cm | no r3-P30 class |
| `I_icc_cons` | 5 to 71: kb_pct* | no r3-P30 class |
| `I_icc_abs` | 5 to 71: kb_pct* | no r3-P30 class |

**The slope scenario rule by printed band (T-Q07-2):** 5 to 9: t_cm (no method holds across the band); 10 to 19: t_cm (no method holds across the band); 20 to 29: t_cm; 30 to 39: t_cm; 40 to 49: t_cm; 50 to 59: t_cm; 60 to 69: t_cm; all but fewer than 5 of the 71: t_cm; 10-14 (TL-7.1's printed channel band): t_cm (no method holds across the band); all but fewer than 5 of TL-7.1's 10-14 (r3-P36): t_cm (no method holds across the band).

## Departures from the card's letter, and details it left open

The card's own departures from r3-P30 (section 11) apply: the new seed, the denser grid, 20,000 data sets at the used counts, the smoothed rule binding, Monte Carlo intervals and choice stability, the band and scenario rules, the no-interval rule, 2,000 resamples for K and I, the built slope response, and one worker. The details the card left open were fixed in `code/v2lib.py`'s header before the run:

- **D1, streams.** Generators are seeded as r3-P30's: the base seed and the CRC-32 of a key. The keys are the card's section 8 keys.
- **D2, mean widths.** Outside r3-P30's nine, mean widths are taken over the data sets that give a finite interval. Coverage and misses are shares of all data sets. The sign-flip size is taken over the data sets where the test is defined.
- **D3, Monte Carlo intervals.** Wilson score intervals with z = 1.959964.
- **D4, choice stability.** Multinomial weights over the cell's data sets.
- **D5, slope class:**
  - m is uniform on 3 to the smaller of 8 and the channel's eligible recordings. This is the card's explicit statement, not r3-P30's clipped draw.
  - The residual SD is sqrt(SSR / (n - 2)).
  - The three scenarios also share each data set's Webb weights and sign-flip signs.
  - `wcb_webb` uses CR1 standard errors; the factor cancels in the percentile-t interval.
  - `pw_t_trunc90`'s cap is numpy's linear 0.90 quantile.
- **D6, kappa class:**
  - Units follow r3-P30's `D_superiority` unit rule as its code applies it: 3 or more words and a positive duration.
  - Neighbours are the adjacent class units of the same recording.
  - The four bootstrap intervals share one set of 2,000 resamples.
  - Jackknives delete one drawn position at a time.
  - BCa counts ties as half.
- **D7, cross-fitted class:**
  - CAL's pairs were rebuilt and checked against r3-P30's `C_standardised` pool.
  - The meta methods keep r3-P30's own draw from the creators with 2 or more recordings, with that draw's own folds.
  - Folds alternate over a random permutation.
- **D8, paired persistence and ICC:**
  - The new set is the first 3 of a random ordering of the creator's recordings.
  - The ICC is computed from a two-way ANOVA.
  - `icc_f` follows McGraw and Wong's single-measure forms at alpha 0.10.
- **D9, recording keys.** The cache holds no recording key, so each key was taken from CAL's own construction order through the run ledger, and checked row by row (fixed before the run). A departure from card 1.2: besides the upload day and the key, the store's panel field was used, to keep confirmed days only. The store's file also holds timeline rows; it was parsed whole, and nothing else in it was used. The recording keys come from the run ledger, whose rows of every group were read with the run's creator list and cut to the seen rows; no transcript, label or title was opened.

## Privacy

- Every simulated count is 5 or more.
- No per-creator or per-channel value, row or point appears in any public file.
- Pools print only as bands. r3-P30's nine print as r3-P30 printed them. The new pools print in the form "between L and 71" (fixed before any output of the full run was read).
- No pool truth, regime share, slope, span, spread, upload day or pool kappa is printed.
- Every public file passed the identifier scan, the private-path search and the name screen against the people directories before publication.

## Files

| File | SHA-256 |
|---|---|
| `data-r3-P30v2-classes.csv` | `98cb8526a6abb72289b7322f3fdf9060544d21968827e287187d366769a47fe5` |
| `data-r3-P30v2-coverage-grid.csv` | `d03875f13feb6617ae97a629893f660d05bd2eb917ea5fc958e8639336d90a0e` |
| `data-r3-P30v2-readings.csv` | `42f76616b56cbe7933f9c853dbda8efeb5f187fba55ebe3c117fcf7fed276313` |
| `data-r3-P30v2-size.csv` | `d6623486e067325e69d692e8e698a31d0785988d2d9f344a0474164b98c2973d` |
| `fig-F-C2b-slope-coverage-grid.pdf` | `289b19a45f96675696b2d97501ac64a0a6c3e266d195fe5f28570ef6f92ca2ff` |
| `fig-F-C2b-slope-coverage-grid.png` | `4b7353083d78d91b57fd31dde36aa140e0170e1b146122e21c5202377f134093` |
| `fig-r3-P30v2-choice-stability.pdf` | `6c53bcdcad0942716dd8a862453e384316fbefd7ec5b77df3d0217e5bb24bbd4` |
| `fig-r3-P30v2-choice-stability.png` | `fbbb57c3b17abe97a5006f2ae073b9102ae5c64bc23e8969a7c5da672fd44a7a` |
| `fig-r3-P30v2-coverage-grid-a.pdf` | `22fa79d9f3b75ec36c3f210aaaed29f2e81698fc3eb9838a3daad6b4c6eb5d26` |
| `fig-r3-P30v2-coverage-grid-a.png` | `dccceefebe3b27d7c7ae0cfdbf3de11cdd01b0bdc218d4881a3bd913a29434a6` |
| `fig-r3-P30v2-coverage-grid-b.pdf` | `9caea0a10f3a3b463979ac5a07d2771f9ea6dcefd9a5cb4919a64323730d158b` |
| `fig-r3-P30v2-coverage-grid-b.png` | `5f7e91ea98b52f6b1bebc72b28ee6a19d1127b02690fd7d6cdc238c933a0c201` |
| `fig-r3-P30v2-readings.pdf` | `25d483e461c7ba928a5fa09b7ef05a7d319d905d98d32b2a62e9d83eb65abbb8` |
| `fig-r3-P30v2-readings.png` | `90d72bdf866c596961f6ad8cfcaa86a4d2b0f94157ef1f017a7450418061def8` |
| `interval-choice-v2-bands.csv` | `f6ef5982ecd7dca680e1a9e05e40200f2cd0f22274631e047d0dd5e7cab56b09` |
| `interval-choice-v2.csv` | `605b0e4dbae8961a543930ff6a9c46cb6f3c9ac38a1d9b6588f2f2ce2c5817eb` |
| `T-Q07-2-slope-choice.csv` | `c2b2bb6064181fd83e40a2050a6b3fd21f675cd59467cc9be5410bd646fa1c32` |
| `T-Q09-1-choice-v2.csv` | `c7f30a8ca551934a1edbb4973ecea0754bf7bdafecc057796938d4717f5dc3f4` |


## After the run (added 2026-12-02, a departure made after the run)

The agent that built the battery stopped at a usage limit. Another model agent working for the project lead (not a person)
checked the run and ran the two public writers unchanged. A third model agent then applied one correction pass. This section and
`data-r3-P30v2-choice-comparisons.csv` were added by `code/write_after_run_v2.py` (the correction pass is its third version,
SHA-256 `edf3a4b3e8892cbee069d23f1717143b12dea1b98b83d8896b8a9b87bbc4e189`), written and hashed after the run and after its outputs were read. It computes no choice: every value in
the new table is the hashed runner's. The project lead accepted the departure on 2026-12-02.

Everything above this heading is the hashed writer's output except for these edits: the title; the source, date and link lines at
the top; the bullet on the readings table and figure in 'How to read the tables'; D9; the pool-band and last privacy lines; and the
hash of `data-r3-P30v2-classes.csv` in the file table. In that CSV's header one phrase on pool bands was removed and one decision
number replaced. No data value changed in any file.

**What was checked, and what was not**

- **The run was verified by the agent that ran the writers.** The list is in 'Checks of the run'.
- **This publication had no completed independent check.** One was begun on 2026-12-02 and stopped at the owner's request after
  part of it. The faults it had found that called for a change in these files are corrected here; the corrections were not checked
  by anyone else. Among the things not checked independently: most of the choice-stability shares, the construction of the new
  pools, and the text inside the figures.

**Checks of the run**

- The runner's three code files and the two writers still have the hashes recorded before they ran. The writers were hashed at
  2026-11-27T18:09:19Z, before they read any output of the full run (and after some of its units had finished):
  `write_public_v2.py` `52c18c0722d2fd10c049f01ea7130ec9d3d4383d5fb0e617d6c61588770bafae`, `write_readme_v2.py` `ba94e74240310d72d95905d87d00d6db3637dd24e114ddb96b966bf9dab47580`.
- The run's ledger holds 350 of 350 units, each once, in the card's order, with the card's data sets (6,848,000). All 350
  raw files have the hashes the ledger gives them. No unit is missing, duplicated or out of order, and the run started once.
- Coverage, misses, mean widths and no-interval shares were recomputed from the raw files for all 2,750 rows of cell, method
  and count, and the readings table and sign-flip sizes as well: no difference. Choices, bands and the slope scenario rule were
  recomputed by separate code: no difference. The runner's last step, run again, gave the same aggregate. Choice stability was
  not recomputed.
- **One unit spanned a long interruption** (`C_standardised` at 70 creators: begun 2026-11-28T03:07:46Z, finished
  2026-11-30T00:39:54Z), because the computer slept. The process went on when the computer woke, with no restart. That unit was
  simulated again from its stream with the hashed code: every array was identical. Three other units (`F_slope_pw` at 5, `B1_share_one_recording`
  at 71, `I_icc` at 71), simulated again, were also identical.
- **The unit after it ran unusually slowly** (`C_standardised` at 71: 1,777.4 s, against 570.7 to 663.3 s for the same class at 59
  to 69) and was not simulated again in this verification. The check that was stopped left a log of a re-simulation of it, with
  every array identical; that log was not reported or reviewed and is not claimed as a check.
- The computer's restart on 2 December came after the run had finished.

**What the hashed writers left out, and where it is now**

- **Card 7.6, comparisons.** `interval-choice-v2.csv` prints r3-P30's choice and the deposited rule's choice, but not the
  comparison with the choice at the next grid count. All three comparisons are in `data-r3-P30v2-choice-comparisons.csv`.
- **Decision 145.3's note** ("no interval method holds at this count in r3-P30 version 2") belongs to a cell and count at which no method holds. It prints in
  `interval-choice-v2.csv`, on the six candidate rows of `T-Q07-2-slope-choice.csv` whose named method does not hold, and on every
  such cell and count of the comparisons table. `T-Q09-1-choice-v2.csv` has no note column; its rows with
  `v2_holds_smoothed` = no carry the note. Band rows and scenario rows keep the card's own words (section 7.5): no single method
  holds at every count of the band, or at every count in every scenario. At some of those counts a method does hold. For example,
  for the slope class at 12 and 14 each scenario has one (`t_cm` in the 30-day and 365-day scenarios, `re_hksj` in the
  3,650-day one), and `C_standardised_xfit` has one at 5, 8 and 9. See `interval-choice-v2.csv`.
- **Choice-stability figure.** Its caption does not give the data sets per point: 20,000 at the used counts; 2,000 at count
  8, and at every count for paired persistence and the ICC.
- **Pool bands.** Card 10.3 names the register's printed forms. The new pools print in the form "between L and 71" instead,
  fixed before any output of the full run was read, with no register against the 48 or the 23.
- **Screens.** The writer screened the tables and figures. All the public files were screened again, with the writer's own screens,
  after the last edit: clean.

**Further details from the code's header, not listed above** (card 9.1)

- **D3:** n is the cell's data sets. **D4:** 1,000 resamples, drawn in blocks of 50; every measure, both rules and the choice are
  recomputed in each resample.
- **D5:** upload days are date ordinals. The regime and the spread use all of the channel's eligible recordings; the median is over
  the final pool. The draw of a channel's units is repeated up to 1,000 times until it spans 60 days or more. `wcb_webb` uses the
  residuals of the pooled within-channel slope, and t* over the finite replicates; its interval is [b - q95 se, b - q05 se].
- **D6:** the kappa recordings are CAL's eligible recordings (English-only recognizer, not publisher audio). Windows are cut at the
  recording's edges. R is coded hedge-or-condition first, then future, then unmarked. The jackknife is done in the data set and in
  each resample; `kb_t` uses the finite t* with a positive standard error; the acceleration is 0 where the jackknife has no spread;
  `t_creator` is read at the pooled truth.
- **D7:** `boot_pct_refit` redraws the folds over each resample's distinct creators. Resamples with a fold of fewer than 2 distinct
  creators drop out; with no finite resample there is no interval.
- **D8:** recordings and rate are r3-P30's `F_slope` ones (log words per minute defined, positive audio seconds). `kb_pct` and
  `kb_bca` resample rows; the ICC truth uses 2,000 splits of the whole pool, each creator once.
- The header's notes on how the tables are stored and how the random numbers are ordered stay with the private code.

**Reading notes** (from the tables; nothing is tuned)

- No method holds at 115 of the 450 cell-and-count rows (57 of them at used counts): `C_standardised` at 9, 10, 11; `D_superiority` at 5, 9, 10, 11, 12, 14, 18, 19, 20, 22, 23, 29, 30, 39, 40, 48, 49, 50, 59, 60; `F_slope` at 5, 8, 9, 10, 11, 12, 14, 18, 19, 20, 22, 23, 29, 30, 39, 40; `G_few_recordings` at 5; `F_slope_pw_s365` at 5, 8, 9, 10, 11; `F_slope_pw_s3650` at 5; `K_kappa_diff` at 19, 22; `K_kappa_single` at 5, 8, 9, 10, 11, 12, 14, 18, 19, 20, 22, 23; `P_paired_persistence` at 19, 20, 30, 50, 59; `I_icc_cons` at every grid count; `I_icc_abs` at every grid count.
- **Slopes below 18 channels.** Under the scenario rule no single method holds in all three scenarios at any grid count below 18.
  The default `t_cm` holds in the 30-day scenario at all of them. It fails only by covering too much: in the 365-day scenario at 5 to
  11, and in the 3,650-day scenario at 5 to 14 (coverage up to 0.949). From 18 channels it holds in all three scenarios. Under r3-P30's
  deposited rule (beside, never binding) it would also fail at 18 (365 and 3,650 days) and at 23 (30 days); see
  `data-r3-P30v2-coverage-grid.csv`. REML was not run, so its place in this choice is unknown.
- **The weighted slope candidates** (`re_hksj`, `re_hksj_floor`, `wcb_webb`, `pw_t_trunc90`) estimate weighted means, while the
  truth is the creator-balanced mean. Their coverage is read at that truth, as the card fixes.
- **Kappa.** The registered creator bootstrap `kb_pct` (f4-Q09's interval) holds for `K_kappa_diff` at 60, 67, 69 and 70
  only, and for `K_kappa_single` nowhere. Its coverage for `K_kappa_diff` at 11, 23, 48 and 71 is 0.837, 0.865, 0.879, 0.883; at 48 and 71 the
  coverage meets the rule's tolerance and the upper miss (0.078 and 0.076) does not. It stays f4-Q09's interval; this is a limitation
  printed beside the row. The kappa analogue has no fitting step, so the variance that cross-fitting adds to f4-Q09's proxy is not
  calibrated, and T-C1a's kappas weigh statements, not words (card 3.3). The kappa class has run, which is the card's condition
  for clearing f4-Q09's flag (card 2, point 3).
- **f4-Q09 (iii)** reads the mean widths in margins and `data-r3-P30v2-readings.csv` at each primary's count band (card 2, point 4).
- **Very large mean widths at 5 creators** (`boot_t` in r3-P30's classes; `kb_t` in the kappa class, among them the method
  named for `K_kappa_single` at 5) come from resamples with almost no spread. They are printed as they are. The cross-fitted class
  also has wide intervals at 5: `boot_t` 713 margins and the chosen `t_cm` 25.6.
- **The readings table and figure** read the method named by the choice at every count, including the cells and counts where no method
  holds, and carry no flag. At 109 of the 115 cells and counts listed above (the slope class is not in them; 545 of the 1,875 rows)
  the method is named although none holds, so those rows are not calibrated readings. The figure draws 19 of its 75 lines from them:
  `D_superiority` at 12, 23, 40 and 48; `F_slope` at 12, 23 and 40; `K_kappa_single` at 12 and 23; both ICC cells at all five counts.
  Join the table to `data-r3-P30v2-choice-comparisons.csv` to find them.
- **The readings figure's title** was fixed before the run, from r3-P30's. It does not describe the ICC cells, whose named
  method does not hold and reads A at a true effect of 0 in more than 0.05 of data sets at 12 and 23 creators. At 1.5 margins
  the share read A is one half or more in 205 of the 375 rows.

| File added after the run | SHA-256 |
|---|---|
| `data-r3-P30v2-choice-comparisons.csv` | `f98d0ad4963dd60d68bd8f197bb053f66071001c9ecb34dbee3f8b9ff7767191` |
