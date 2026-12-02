# f4-Q01, step 2b: the evidential and attribution families, voice-free prevalence on the 48 (fourth panel)

Run on 2026-11-27 (UTC, every time from `date -u`) by the step-2 analysis agent, a model agent working for the project
lead (not a person), under deposit 5's registration (section 4.1), the lead's decision 174 (item 3) and the entry's
step-2b amendment (hashed at 20:32:56Z, before any count of f4-Q01's list). This README was written on 2026-12-02 by
another model agent from the amendment, the results and the public CSV; no value was recomputed. f4-Q01's by-voice rows
are not computed in this round: they need f4-Q10's word-class row (see [step 2's f4-Q01](../../step2/f4-Q01/README.md)).

**Exploratory; not a test of H1-H10.** Cue counts, sense not resolved, precision unknown. No frame is read as authorship.
**Recognizer deletion of hedges not yet bounded** (registration 4.1: every row of f4-Q01 carries this sentence until
f4-Q10's word-class row exists).

> No measure in this study can tell whether a non-human source speaks; every measure describes the speech in these
> recordings and how the creators present it.

**Tier wording.** Label-free rows (all speech, all sides, no voice label read): the 48 development creators are **a second
description on a disjoint set**, never a replication or a confirmation. f4-Q01's list is new in deposit 5, so main prints
no 23 value for its families, and **the 71's values are not printed** (decision 166). Creator counts print as bands of the
48.

## What was run

| Step | Time (UTC) | What |
|---|---|---|
| Amendment | hashed 20:32:56 | `private/amendment.md`: the rows, the thin rule, the printing rules |
| Extract, first run | 20:37:45 to 20:38:04 | the list's two scopes matched on the step-2 extract's token sequences of the 48 |
| Rows, first run | 20:38:45 to 20:39:09 | superseded: section 6's forms were not left out (below) |
| Code fixed | hashed 20:42:00 | the lookup of the forms that the two authors placed differently |
| Extract and rows, final run | 20:53:22 to 20:53:38; 20:53:40 to 20:54:01 | the rows below |
| Public files | 20:54:05; the CSV again on 2026-12-02 at 20:10:43 | `public/`; the second time adds only the recognizer sentence to the CSV's header (no value, figure or reading changed); again on 2026-12-02 at 20:41:56 to 20:41:58 (corrections and figure footers; no value recomputed) |

No registered restriction narrows the 48 here, so rule G0 needs no new check.

## T-A1a, the voice-free columns (`data-f4-Q01-prevalence.csv`, `fig-f4-Q01-prevalence`)

Per family: the thin rule on the 48 (3 or more expanded forms used by 5 or more of the 48; the pooled family as a whole),
the creators of the 48 using it, and the creator-balanced rate per 10,000 tokens over all speech of the 48. Family rows
count only the forms both authors placed alike (section 6). The terms used by 5 or more of the 48 are named in the CSV.

| Family | Creators using it | Rate per 10,000 tokens |
|---|---|---|
| EV-PERCEPT | 30 or more of the 48 | 6.264 |
| EV-HEAR | 30 or more of the 48 | 1.828 (a) |
| EV-SENSE | 30 or more of the 48 | 1.453 |
| EV-REPORT | 30 or more of the 48 | 1.529 (a) |
| EV-INFER | 30 or more of the 48 | 2.002 |
| EV-POOLED (the five above) | 30 or more of the 48 | 13.075 |
| BOOST | 30 or more of the 48 | 23.679 |
| ATTRIB | 30 or more of the 48 | 1.611 (a) |
| AUTH-DISCLAIM | not computed (too few terms or creators) | |

(a) "the labeller may read this frame": a form of the family occurs in the frozen voice codebook (decision 137.1). The
status matters for the by-voice rows, which are not computed in this round; it is printed here so that it travels with the
family.

**Sensitivity rows** (never primary):

| Row | Creators using it | Rate per 10,000 tokens |
|---|---|---|
| EV-PERCEPT, "f4-Q01: all listed forms" | 30 or more of the 48 | 6.663 |
| EV-REPORT, "f4-Q01: all listed forms" | 30 or more of the 48 | 1.529 |
| EV-POOLED, "f4-Q01: all listed forms" | 30 or more of the 48 | 13.474 |
| EV-POOLED with L10's relay phrase pairs (row Q01-091, decision 137.3) | 30 or more of the 48 | 14.433 |

The description: each computed family is used by 30 or more of the 48, and the boosters are the densest family. A rate is
a cue count over all speech, with no voice side, no comparison group and no margin; nothing here is read against one.

## A code fault, found and fixed before publication

In the first run, section 6's lookup was wrong: the forms of f4-Q01 that the two authors placed differently were looked up
under the matching scope's name instead of the list name of `disagreement-rows.csv`, so the family rows kept them. The
fault was found in the first outputs, before any public file was released. The code was fixed to follow the amendment (no
rule changed), and the extract and the rows were rerun. **Three rows changed, each lower: EV-PERCEPT, EV-POOLED and the
relay sensitivity row (Q01-091).** The first run's EV-PERCEPT and EV-POOLED values are the "all listed forms" rows above,
and EV-PERCEPT's list of named terms lost one term (it stays in the "all listed forms" row). No other row of f4-Q01
changed, and no computed value of f4-Q06 changed.

## Account cells

Every forbidden cell of f4-Q01 (registration 4.1) concerns a by-voice row, so no account is scored in this step.

## What is not computed, and why

AUTH-DISCLAIM: thin on the 48. Every by-voice row, the primary among them: not computed in this round (they need f4-Q10's
word-class row, T-Q01-1, which needs the long re-decode). FILTER and AWARE are f4-Q06's families and print in f4-Q06's
step-2b prevalence table.

## Multiplicity and privacy

K = 33 (about 1.65 readings beyond a margin expected by chance at half-margin effects); no row here is read against a
margin. No cell rests on fewer than 5 creators; creator counts print as bands; terms are named only where 5 or more of the
48 use them; no name, id, title, quotation or list form beyond those term labels. Every public file passed the identifier
scan, the private-path scan and the name screen (0 hits; no PNG text chunk, no PDF document information).

> No measure in this study can tell whether a non-human source speaks; every measure describes the speech in these
> recordings and how the creators present it.
