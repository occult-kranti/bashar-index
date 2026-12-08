# Two new research questions (8 December 2026)

Written 2026-12-08 (clock: `date -u`). Set by the owner on 7 December 2026 as the questions to focus on next.
**Exploratory; not a test of H1-H10.** Nothing below is registered. This file names no creator, channeller or being,
and holds no transcript text, count or result.

> No measure in this study can tell whether a non-human source speaks; every measure describes the speech in these
> recordings and how the creators present it.

## Why new questions

H1 to H10 are each a single contrast inside a recording or a creator. The first round could not determine any of
them, mostly because too few creators were eligible. The two questions below are wider: one describes the content
of what is asked and answered across claimed sources, the other describes the population of claimed sources and
creators. Both can be answered with label-free or pattern-based instruments, and both have a natural hold-out.

## RQ-A. How do questions and answers vary across claimed sources and across creators?

A claimed source is the being or group a creator says is speaking. Claimed sources are grouped into families (for
example by the star system or the kind of being named).

- **A1. Questions.** How are question topics distributed across claimed-source families? Questions come mostly from
  interviewers and audiences, so they show what people ask each kind of source.
- **A2. Answers.** For similar questions, are the answers more alike (a) within one family across different
  creators, or (b) within one creator across different families? This separates a family-level pattern from one
  creator's vocabulary.
- **A3. Vocabulary and topics.** Which words and topics are shared by all families, and which are distinctive of one?
- **A4. Representation.** Do the answers to A1 to A3 hold under two representations of text: TF-IDF and sentence
  embeddings?

Planned figures, each drawn once with TF-IDF and once with embeddings where that applies:

1. Family-by-family similarity matrix for questions, and the same for answers.
2. Share of each family's questions in each question topic.
3. For each question topic, how alike the families' answers are.
4. Distinctive words of each family, for questions and for answers.
5. Cell-level comparison: pairs of (creator, family) cells that share a creator, share a family, or share neither.

## RQ-B. How many claimed sources and creators are there, and how are recordings spread across them?

- **B1. Counts.** How many creators present how many claimed sources, and how many claimed sources does one
  creator present?
- **B2. Concentration.** Are recordings spread evenly across claimed sources, or do a few hold most of them?
  Reported as rank-frequency, top-k share and a Gini coefficient.
- **B3. Frequency.** How often does each creator publish, and does frequency differ by claimed-source family?
- **B4. Change.** How have the number of claimed sources and of creators changed by year?

Planned figures: rank-frequency of claimed sources by titles and by channels; sources per creator and creators per
source; uploads per month per creator; first appearances per year.

## Instruments

| Instrument | What it gives | File |
| --- | --- | --- |
| Layout detection | How speakers are marked in a file: inline labels, labels on their own line, paragraphs, hard-wrapped text, recogniser segments, caption turns | `qa_extract.py` |
| Question and answer pairing | Each question, its type, the answer, and how the answer was found (next labelled speaker, next paragraph, same speaker, following words, following words with an answer onset) | `qa_extract.py` |
| Claimed-source detection | The source a text says is speaking, taken from the title, a channelling marker, a byline or speaker label, a sign-on or a sign-off; mapped to a family | `qa_extract.py` |
| Kind of recording | Entity-voice channelling, own-voice talk, conversation, guided meditation or promo, from rates of second-person "outsider" phrases, meditation verbs, promo phrases and backchannels | `qa_extract.py` |
| Embeddings | Sentence embeddings with long texts split into chunks and averaged, so nothing is cut at the model limit | `embed.py` |

Version 3 of the extractor follows a manual read of 22 transcripts: 12 recordings of the newest uploads of large
cohort channels, and 10 archive texts drawn at random. What that read changed:

- The newest uploads of a channel are often not channelling: clips, trailers, news shows, lectures, meditations,
  interviews. A kind label is needed before any content comparison.
- Recogniser output is one segment per line. Read as paragraphs, a question was paired with the next clause only.
  Speech is now joined into one stream.
- Caption tracks mark a change of speaker with `>>`. That is now used as a turn boundary.
- Non-speech tags, caption credits and thanks phrases inserted by the recogniser are removed.
- Site footers (related posts, translations, share links) were being read as text. They are cut.
- One creator presents several claimed sources, and the text itself names the source in its title or sign-on. This
  is what makes A2 possible.
- A quoted "I am ..." inside a lecture is not a sign-on. Sign-offs are accepted only in the collective form at the
  very end of a text.

## Method commitments

Taken from how measurement papers in this field are expected to work (see References).

1. **Validate every pattern against hand labels.** A stratified sample by layout and by channel, labelled by two
   people independently; report agreement between them (Krippendorff's alpha) and then precision, recall and F1 of
   each pattern class with intervals. Until then every label is pattern-coded and unchecked, and comparisons
   between instruments are agreement, never accuracy. This needs the ethics determination, because it is reading
   by people.
2. **Count creators, not recordings.** Recordings of one creator are not independent. Every interval and test
   resamples or permutes whole creators, and A2 is tested by shuffling family labels within creator.
3. **Baselines.** Channelled text is compared with own-voice talk by the same creators, with non-channelled
   spiritual talk, and with language-model text on the same questions, so that "similar" has a reference level.
4. **Remove the label from the text.** Names of sources, families and creators are masked before vectorising, or a
   classifier only finds the names.
5. **Two representations, more than one model.** TF-IDF and at least two embedding models; a result that appears
   under one only is reported as such.
6. **Validate topics.** Report coherence, stability across seeds and across the number of topics, and a word-
   intrusion check by people before a topic is named or interpreted.
7. **Control what else differs.** Period, medium (published text against speech), kind of recording, language and
   translation all differ by creator; they enter as strata or covariates.
8. **Hold-out.** The text archive has been read and is the development set. The cohort transcripts have not been
   run through these instruments; they are the hold-out. A confirmatory version of RQ-A is registered under the
   registry's rules before any count is taken on them.
9. **Multiplicity.** One primary contrast per question, stated in advance; everything else is described.
10. **Report coverage.** For every figure: how many creators, recordings and words it rests on, how many were left
    out and why, and which labels were pattern-coded.

## Amendment of 8 December: commitment 8 no longer holds as written

Added 2026-12-08 at 05:04 UTC. Commitment 8 above says the cohort transcripts had not been run through these instruments and were the
hold-out. Later on 8 December, at the owner's request, the instruments were run on the cohort transcripts for
exploratory description. The original wording is left in place so that the change is visible. From this point the
cohort is development material like the text archive, nothing counted on it is confirmatory, and the hold-out is
recordings published after 8 December that no person or tool of the project has read. The confirmatory version of
RQ-A is drafted in `draft-registration-new-recordings-2026-12-08.md`; it is not registered.

Two instrument changes since this document was written: the extractor is at version 3.2 after two rounds of hand
checking, and topics use 12 clusters on 50 principal components with names removed, the most reproducible setting in a
six-run, two-sample comparison.

## Threats to validity

- Text volume is very uneven: a few sources hold most of the archive.
- Published text and speech differ; publishers edit.
- Families are a coding choice; a different grouping can change A2.
- Questions in speech files cannot be assigned to a speaker without labels.
- Claimed-source detection reads what the text says about itself; it misses sources named only in video titles.

## References

- Grimmer, J., & Stewart, B. M. (2013). Text as data: the promise and pitfalls of automatic content analysis
  methods for political texts. *Political Analysis*, 21(3), 267-297.
- Hutto, C., & Gilbert, E. (2014). VADER: a parsimonious rule-based model for sentiment analysis of social media
  text. *Proceedings of ICWSM*. https://doi.org/10.1609/icwsm.v8i1.14550
- Chang, J., Boyd-Graber, J., Gerrish, S., Wang, C., & Blei, D. (2009). Reading tea leaves: how humans interpret
  topic models. *NeurIPS*.
- Ying, L., Montgomery, J. M., & Stewart, B. M. (2022). Topics, concepts, and measurement: a crowdsourced procedure
  for validating topics as measures. *Political Analysis*.
- Reimers, N., & Gurevych, I. (2019). Sentence-BERT. *EMNLP-IJCNLP*.
- ICWSM 2027 submission instructions and paper checklist. https://www.icwsm.org/2027/submit/
