# Fourth-round panel, step 2b: the rows that no step's code covered

Exploratory; not a test of H1-H10. Cue counts, sense not resolved, precision unknown. **Where a row reads the voice labels,
they are model-coded, not checked by a person, and the voice prompts were developed on the 48 development creators.**
Agreement, never accuracy. A reading is a description, never a finding.

> No measure in this study can tell whether a non-human source speaks; every measure describes the speech in these
> recordings and how the creators present it.

Step 2b runs the rows that the lead's decision 174 (item 3) assigned after step 2: the voice-free family prevalence of
f4-Q01 and f4-Q06, f4-Q06's F-A5a, F-Q06-1 and F-A4c (page against speech), f4-Q03's F-B1b and f4-Q10's F-Q10-3. It was run on
2026-11-27 (UTC, every time from `date -u`) by the step-2 analysis agent, a model agent working for the project lead (not
a person). Each entry's amendment was hashed at 20:32:56Z, before any output of its rows was read; the code was hashed
before the first run. No model or API call; no split record (F-Q10-3 needed none); nothing committed.

**What was checked.** Step 2 had one independent check, whose points are corrected, and a second check, of steps 2 and 2b
together, was stopped at the owner's request after part of it (the points it had raised by then on privacy and on errors
of fact are corrected too); step 2b had no completed independent check.

**Tiers.** Label-free rows (the prevalence, F-A5a, F-Q06-1, F-A4c) follow step 1's rules: the 48 development creators are
**a second description on a disjoint set**; the 23 print as the published reference where main prints them (r3-P53's
mode counts); deposit 5's lists are new, so main prints no 23 value for their families and **the 71's values are not
printed** (decision 166). Label-based rows (F-B1b, F-Q10-3) read the voice-eligible sets of step 2 under the private
tuning-pool guard. Every narrowed set of 5 or more creators was checked by addendum 1's `guard_compare.py`, unchanged
(rule G0), before its outcome was read; a smaller set is not checked and its row reads "not computed". Where a set did not
pass, its rows read "not printed (privacy rule)".

## The entries

| Entry | Rows | In short | Folder |
|---|---|---|---|
| f4-Q01 | T-A1a's voice-free columns | EV-PERCEPT, EV-HEAR, EV-SENSE, EV-REPORT, EV-INFER, BOOST and ATTRIB each used by 30 or more of the 48; EV-POOLED 13.075 per 10,000 tokens; AUTH-DISCLAIM not computed (too few terms or creators); no by-voice row (not computed in this round: they need the long re-decode) | [f4-Q01](f4-Q01/README.md) |
| f4-Q03 | F-B1b | the creator share of block-pair distance lies above its permutation band in every representation and voice (5 points or more only for content, both voices, and own-voice topic shares); most distance is residual; read beside the primary, which is not printed | [f4-Q03](f4-Q03/README.md) |
| f4-Q06 | prevalence, F-A5a, F-Q06-1, F-A4c | INNER-DIR, OUTER-DIR and LISTENER-AUTH each used by 30 or more of the 48; higher self and relay described by 30 or more of the 48 on speech, every mode thin on the page base; F-A4c not printed (privacy rule) | [f4-Q06](f4-Q06/README.md) |
| f4-Q10 | F-Q10-3 | leaving out flagged words barely moves the rate and filler contrasts and raises the long-gap contrast | [f4-Q10](f4-Q10/README.md) |

**Multiplicity.** K = 33 primaries for the fourth panel (registration 2.7): about 1.65 readings beyond a margin or band
would be expected by chance at half-margin effects (the third panel: 56 and about 2.8). Step 2b holds no primary.

## What each folder holds

`README.md`, `status.json` (the SHA-256 of every public file), `contacts.md` and `public/` (data CSVs with a commented
header; PNG at 200 dpi without text chunks; PDF without document information). Each entry's amendment and private results,
and the step's code, extract, sets and guard files, stay in `private/` and `common/`; their hashes are in
[`hash-record.md`](hash-record.md).

## Disclosures

1. **A code fault, found in the first outputs and fixed.** In the first run, f4-Q01's differing forms (section 6) were
   looked up under the matching scope's name instead of the list name of `disagreement-rows.csv`, so the family rows kept
   them. The fix follows the amendment (family rows count only the forms both authors placed alike); the extract and the
   f4-Q01 and f4-Q06 rows were rerun before publication. Three f4-Q01 rows changed, each lower: EV-PERCEPT, EV-POOLED and
   the relay sensitivity row; no computed f4-Q06 value changed. No rule changed. The
   publication code changed two printed forms with it: the permutation band prints to 2 decimals, and a mode combination
   whose modes are thin reads "not computed".
2. **Page text** counts each distinct title and description line once per creator, so a repeated template weighs once.
3. **F-Q10-3 re-implements** the three published contrasts rather than rerunning their chains (see f4-Q10's README).
4. **Figures.** f4-Q06's two figures named in its amendment are not drawn (see its README).
5. **Finished on 2026-12-02.** The agent that computed step 2b stopped on 2026-11-27 before f4-Q01's README, the scans and
   the hash records. Another model agent wrote that README from the amendment, the results and the public CSV, added the
   registered recognizer sentence to f4-Q01's CSV header, finished the wording, ran the scans and hashed every file. No
   value was recomputed.
6. **Corrected on 2026-12-02, after the second check was stopped.** Rows that are not printed say so in general words
   and print nothing else; f4-Q06's "other combinations" prints "fewer than 5 of the 48", as its amendment fixes; the margin
   is left empty beside a row that prints no estimate; every figure carries a footer with the status, the registered notes
   and the agnosticism line, and was redrawn from the stored results. No amendment, reading or value changed.
7. **Not computed in this round**: f4-Q06's T-Q06-1 and page-base origin narratives, f4-Q03's rule rows of the register
   lists, and the by-voice rows that need the long re-decode.

## Privacy

No cell rests on fewer than 5 creators; no histogram over a banded set; creator counts print as bands; no fold or half
value; no name, id, title, page text or quotation; list terms are named only where 5 or more of the 48 use them. Every
public file passed an identifier scan, a private-path scan and a name screen against the repository's people and channel
files, rerun on 2026-12-02 after the corrections with the hash record in place: 0 hits; no PNG text chunk and no PDF
document information.

> No measure in this study can tell whether a non-human source speaks; every measure describes the speech in these
> recordings and how the creators present it.
