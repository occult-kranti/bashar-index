# Draft for registration: the question study on recordings not yet collected

Written 2026-12-08 at 05:04 UTC (from `date -u`). **Draft; not registered.** Nothing in it has been counted on new recordings. It binds
nobody until the owner hashes and merges it under the registry's rules, and that must happen before any recording
it covers is downloaded, transcribed or counted. It replaces nothing in the registry of H1 to H10.

> No measure in this study can tell whether a non-human source speaks; every measure describes the speech in these
> recordings and how the creators present it.

## Why a new set of recordings is needed

The two research questions of 7 December (RQ-A and RQ-B, in `research-questions-2026-12-08.md`) were explored on the
private text archive and then, at the owner's request, on the cohort transcripts as well. Both have now been read
through these tools, so neither can serve as an untouched test set. Exploration suggested that who publishes a text
matters more for its wording than which source the text names. That observation rests on few creators and on labels
that failed a hand check; it is a reason to state a hypothesis, not a finding.

## The recordings this covers

- Recordings published after 2026-12-08 00:00 UTC by the channels of the frozen cohort list, and written posts published
  after that time on creators' own sites.
- Nothing published earlier, and nothing that any person or tool of this project has read before the registration.
- A test runs only with 12 or more eligible creators. No published row, bin or cell describes fewer than 5 creators.

The creators are largely the ones already explored, so a result generalises to new recordings of these creators, not
to creators never seen. Where 12 or more creators new to the project are available, the same tests are repeated on
them alone and reported beside the main result.

## Tools, frozen

| Tool | Version | SHA-256 |
| --- | --- | --- |
| `qa_extract.py` | 3.3 | `af9e99330e54ff5bd8da2cdc481786f4dcbd44f1f5062356b767dc83264fd97e` |
| `questions_pipeline.py` | 8 December 2026 | `04ab27ce771aa9fa142f69b52381f7f4f191aa6a6cae768ae814b3ad123c897f` |
| `topic_prep.py` | 8 December 2026 | `5100675af2408eb5ee597aaee40db476310e5db133dec1a929eac4829a6ecba3` |

Sentence embeddings: all-MiniLM-L6-v2, texts split into chunks of at most 180 words and averaged. A second embedding
model is named at registration. Topics: 12 clusters on 50 principal components, names of people and of claimed sources
removed first. Any change to a tool after registration is an amendment, dated and published, and never follows a look
at the result it would affect.

## Gates that must be passed before any test

Each gate is reading by people, so each waits for the ethics or exemption determination.

1. **Question type.** Two readers label 300 questions, stratified by type and by channel, without seeing the pattern
   label. Agreement between the readers (Krippendorff's alpha) must reach 0.67. The pattern label's precision and recall
   against their agreed label are then reported per type. On a first check by one reader the pattern label was judged
   right for 90% of 70 questions.
2. **Claimed source.** Two readers label the source that 300 recordings present, and its family. The pattern label must
   reach precision 0.90 and recall 0.80 against their agreed label. If it does not, the tests use the hand labels and
   only the recordings that carry them. On a first check the pattern label was right in 22 of 41 texts, so this gate is
   expected to fail unless the patterns improve first.
3. **Who asks.** Speech-to-text has no speaker labels. Tests about questions put by others use only recordings whose
   turns are known, by a written transcript with labels or by turns marked by hand.

## Hypotheses

One primary test (Q1). Q2 to Q4 are secondary and corrected together with it (Holm). Every interval resamples whole
creators; recordings of one creator are never treated as independent.

- **Q1, primary. The creator shapes the text more than the family of claimed source.** Texts are grouped by creator and
  family, each group cut to the same size (30 texts) so that large groups do not look more alike by size alone. The mean
  similarity between two groups of one creator with different families is larger than the mean similarity between two
  groups of different creators with the same family. Test: the difference, with a one-sided 95% interval from 10,000
  resamples of creators. It counts against Q1 if the interval includes zero. The embedding result is primary; the TF-IDF
  result must have the same sign or the result is reported as holding under one representation only.
- **Q2. The family still leaves a mark inside a creator.** For each creator with two or more families, the similarity
  between the creator's family groups is lower than when family labels are shuffled among that creator's own texts
  (1,000 shuffles per creator, combined across creators by a sign test). It counts against Q2 if the observed similarity
  is not below the shuffled level.
- **Q3. Similar questions draw similar replies within a creator, and far less across creators.** Question pairs with a
  TF-IDF cosine of 0.45 or more are matched. Reply similarity for matched pairs within a creator exceeds that for matched
  pairs across creators, and matched pairs across creators exceed random reply pairs from the same two creators. Only
  recordings that pass gate 3 are used.
- **Q4. Reply length follows the creator more than the family.** In a model of the logarithm of reply length with creator
  and family as random effects, the share of variance carried by creator exceeds the share carried by family.
- **Q5, descriptive, no test.** How many creators present each family, and what share of named sources is presented by
  one creator only, using hand-validated names and a list of name variants fixed before counting.

Reported whatever the outcome: how many creators, recordings and words each test rests on, how many were left out and
why, every test that was not determinable, and every result that goes against its hypothesis.

## A further secondary question, added with extractor 3.3

- **Q6, descriptive, no test unless gate 3 is passed.** Among recordings whose turns are known, how many open with a talk of 150 words or more
  before the first listener turn, and how long that talk is. On recordings without known turns the pattern-only start point is reported
  only beside its measured error, never as a count of recordings. Updated 2026-12-08 at 05:33 UTC; the tool table above carries the 3.3 hashes.

- **Q7, descriptive, no test.** On the covered recordings: the share of recordings and of questions that match the political word lists of
  `political_search.py` (hash fixed at registration), and the public figures named by five or more creators. A sample of 100 matched
  questions is read by two readers first; if fewer than 80 are on topic the lists are reported as failed, not tuned. Added 2026-12-08 at 06:19 UTC, after an
  exploratory run on already-read material (`political-plots-2026-12-08.png`), which is why this can only be descriptive.

- **Q8, secondary. Repeated questions draw scattered replies, and the scatter follows the creator.** Among recordings whose turns are known, content
  questions are grouped when their sentence embeddings are nearly the same (cosine of 0.72 or more, generic follow-ups removed) and the group
  spans two or more creators. For each group the replies are placed in the answer topics fitted beforehand. Two predictions: (a) the spread of
  a group's replies over answer topics is no smaller than that of random groups of replies of the same size (so the same question does not
  bring the same kind of reply); (b) within a group, two replies from the same creator are more alike than two replies from different
  creators. Test for (b): the difference in mean reply likeness, with an interval from resampling creators; it counts against (b) if the
  interval includes zero. Reported only if at least 30 groups span five or more creators; otherwise reported as not determinable.
  Added 2026-12-08 at 06:45 UTC, after an exploratory look at ten small groups in already-read material, which is why the thresholds above are fixed here
  before any new recording is read.
- **A caution carried into every family comparison (from the review of 8 December).** In the material read so far a single creator supplies
  most of the text of each large family of claimed source. Any result stated "by family" is therefore reported beside the number of
  creators behind the family and the largest creator's share, and beside the same result with that creator left out.

## What must not happen

- No count on the covered recordings before this draft is registered.
- No rule above loosened after its result is seen.
- No output with transcript text, titles, video ids or creator names in this repository. Outputs stay in the private
  archive.

## Running it once registered

```
python3 questions_pipeline.py --transcripts NEW_RECORDINGS --out OUT --speech --meta meta.csv --clusters 12
```

`OUT/summary/summary.json` records the extractor version; it must read 3.3.
