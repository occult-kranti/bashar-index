# Question and forecast tools (8 December 2026)

Written 2026-12-08 at 02:46 UTC and updated 2026-12-08 at 04:49 UTC (from `date -u`). This folder holds the scripts that turn a folder of
transcripts into an organised question dataset, and one background briefing.
Everything here is **exploratory; not a test of H1-H10**. Nothing here is registered, no registered result uses these
scripts, and no output of theirs is in this repository. The only figures below are checks of the tools themselves.

> No measure in this study can tell whether a non-human source speaks; every measure describes the speech in these
> recordings and how the creators present it.

## What is here

| File | What it does |
| --- | --- |
| `extract_questions.py` | Lists the questions in a folder of transcripts, and the numbered questioner turns of the Law of One session pages. |
| `question_overlap.py` | Scores how far the questions of two or more corpora overlap, against a shuffled baseline, and groups them into topics. |
| `extract_predictions.py` | Asks a small local language model (7B to 9B class) for the statements about the future in each transcript, checks each quoted item against the text, and draws charts. |
| `questions_pipeline.py` | **Start here for new transcripts.** One command from a folder of transcripts to the question dataset: extraction, question type and kind, who asks where known, repeated-wording and language flags, topics with a reproducibility score, and the rows split by family of claimed source, medium, topic and question type. |
| `political_search.py`, `public_figures.csv` | Counts political themes (word lists) and named public figures (name patterns) in a question dataset and its transcripts. Described below. |
| `qa_extract.py` | Version 3.3 (3.2 plus the opening-talk finder below; question detection and question ids are unchanged). Pairs each question with its answer across file layouts (inline labels, labels on their own line, paragraphs, hard-wrapped text, recogniser segments, caption turns), types each question, reads the claimed source from the text itself, and labels the kind of a recording. Revised five times after reading files and sampled output by hand. |
| `topic_prep.py` | Flags non-English questions and removes personal names before topics are fitted, so a topic is not built around who is in the room. |
| `crawl_transcripts.py` | Collects written transcripts and messages from creators' own websites given a list of sites, so text that already exists is not transcribed again. Obeys robots.txt, waits between requests, never retries a refusal, records the video ids each page embeds. The operator starts it; it makes no call otherwise. |
| `embed.py` | Sentence embeddings (all-MiniLM-L6-v2, ONNX) with long texts split into chunks and averaged. |
| `research-questions-2026-12-08.md` | The two research questions set on 7 December (RQ-A and RQ-B), their planned figures, the instruments and the method commitments, with an amendment of 8 December: the cohort has been read and is no longer the hold-out. |
| `draft-registration-new-recordings-2026-12-08.md` | **Draft, not registered.** The hypotheses, gates and tests for recordings published after 8 December, with the tool hashes. It binds nobody until hashed and merged under the registry's rules, before any count. |
| `USAGE.md` | Commands and options. |
| `background/literature-briefing-2026-12-07.pdf` | A cited literature briefing written for the owner. It names published sources and authors; it holds nothing from the cohort. |

## Running it on transcripts that arrive later

```
export MINILM_ONNX_DIR=/path/to/all-MiniLM-L6-v2      # folder with model.onnx and tokenizer.json; omit and pass --no-embeddings to cluster on TF-IDF
python3 questions_pipeline.py --transcripts NEW_TRANSCRIPTS --out OUT --speech --meta meta.csv --clusters 12 --try-clusters 8 12 16 20
```

`NEW_TRANSCRIPTS` holds one sub-folder per medium or channel and one `.txt` per recording. `--speech` is for speech-to-text
files. `meta.csv` is optional (`id` or `file`, `title`, `date`); a title that names a known family of source fills in the
claimed source where the transcript itself does not. The output folder holds transcript text and belongs in the private
archive. The run prints, for each number of clusters tried, how reproducible the topics are.

The same extractor and the same settings must be used for every batch that is to be compared. Record the extractor version
printed in `summary/summary.json` with each run.

## What checking the tools by hand found (8 December)

One reader judged samples by eye; there was no second reader, so these are first checks, not validated accuracy.

- **Is it a question?** Of 132 extracted sentences, about 96% were real questions; the rest were speech-to-text run-ons.
- **Question type.** On a fresh random sample of 70 questions the type label was judged right for 74% under extractor 3.1
  and 90% under 3.2. Remaining faults: an either-or without a clear shape, a question embedded after "and", and a real
  question typed as rhetorical in monologue.
- **Claimed source.** In an independent check of 41 texts the label read from the text was right in 22, debatable in 3 and
  wrong in 16 (before the fixes in 3.1). Counts by claimed source are not usable until these labels are validated by hand.
- **Reply pairing.** Replies found by a speaker label were mostly the real answer (7 of 8); "replies" where the same
  speaker carries on were mostly not answers to a real question (1 of 7).
- **Topics.** Repeating the clustering six times on each of two samples, 12 clusters on 50 principal components of the
  sentence embeddings were the most reproducible setting tried (agreement between runs 0.81 and 0.87; 36 clusters on the
  raw embeddings gave about 0.55). Silhouette stays near 0.07, so topics overlap and are a reading aid, not categories.
  A first, smaller experiment pointed to 16 clusters and the larger one did not bear it out.
- **Speech-to-text files have no speaker labels**, so who asks a question in them is not known.

The cohort transcripts were read during this exploratory work. They can no longer serve as an untouched hold-out for these
tools; a confirmatory test needs recordings collected after 8 December and a registration made before they are counted.

## Opening talk, then questions (extractor 3.3, added 2026-12-08 at 05:33 UTC)

An observation from the owner: after the channeling starts, the source often talks for some minutes and only then takes questions. Version 3.3
records this for every transcript, because a question inside the opening talk is the speaker's own and a question after it may be a listener's.

- `structure(layout, units)`: for a transcript **with speaker labels**, the word position of the first turn by a listener (a turn of 200 words
  or fewer by a speaker other than the one with the most words), and the shape of the transcript: a talk first, a question first with a
  long reply, questions throughout, or no questions from others.
- `find_transition(text)`: for a transcript **without labels**, a guess from wording alone: an invitation to ask, a question worded the way
  a listener asks, or a question whose next sentence opens like a reply. One mark is not enough; a second has to follow within 600 words.
- New columns: `segment` (`opening`, `exchange`, or empty), `word_at` and `structure` in `questions_all.csv`; `structure`, `opening_words`,
  `transition_at` and `transition_from` in `files.csv`. Shapes found by pattern end in "(by pattern)".

How well the pattern-only guess works, measured on labelled transcripts with the labels removed (1,624 transcripts with questions from a
listener): a start was found in 88%; it was within 150 words of the labelled start in 49%; the middle miss was 78 words; it was late more
often than early; and in 44% of transcripts with no listener question it still reported a start. As a sign of who asks it is weak: 32% of the
questions it placed in the opening talk were a listener's, against 59% after the start. So on speech without labels the split is a rough
guess, and its accuracy on speech-to-text is not measured, because no speech transcript with hand-marked turns was available.

The labelled check set comes from fewer than five publishers, so nothing about how recordings are built is reported in this repository; only
the accuracy of the tool is.

Does the split help the topic clusters? It was tested and it does not: agreement between six runs was 0.816 on all content questions and
0.756 on questions after the start, against 0.84 for a random set of the same size. Topics are therefore still fitted on all content questions,
and `segment` is kept as a separate variable.

## Political themes and named public figures (added 8 December)

`political_search.py` reads the `questions_all.csv` written by the pipeline and, if given, the folder of transcripts.

- **Themes.** Eight word lists. Five count as political: government and politicians, elections and voting, war and armed conflict, hidden
  power and control, and protest, law and rights. Three are reported beside them as adjacent and do not count: economy and the financial
  system, disclosure and government secrecy, and pandemic measures. A question is political if it matches a political list. A text is
  political with three or more political mentions and at least one per 1,000 words.
- **Named public figures.** `public_figures.csv` holds a name, a group and a pattern for each person: politicians of the United States and
  of other countries, present and historical and chosen across parties, with business, technology and science figures. It holds no
  creator, channeller or being. Names are matched with their capitals as written. A row is written only if five or more mediums name the
  person, so no small cell leaves the tool.
- **What it is not.** It counts what texts talk about. It does not judge whether anything said is true, and it makes no judgement of any
  person named. A mention says nothing about what was said.
- **How blunt it is.** On the first run a reader looked at 24 questions the lists marked political and found about 17 on topic. Misses
  were a word used as a figure of speech, the same word in a non-political sense, and a speech-to-text spelling that looked like a
  country. Surnames shared with other people, and companies named after a person, are counted with the person. Treat counts as rough and
  read a sample before using any of them.

### First exploratory plots of political themes (added 2026-12-08 at 06:19 UTC)

![Political themes and named public figures](political-plots-2026-12-08.png)

`political-plots-2026-12-08.png` and `political-aggregates-2026-12-08.csv` hold aggregates only, from the owner's first run of
`political_search.py`: 763 of 98,672 questions and 1,141 of 12,737 texts and videos (9.0%) match the political word lists, from
71 of 102 mediums and channels. Every row rests on five or more mediums (the last column of the CSV says how many); rows with fewer,
any breakdown by medium, and any breakdown by claimed source are left out. This is exploratory: no hypothesis about it was registered
before the count, so it supports no claim beyond description. The lists are blunt (about 17 of 24 sampled questions were on topic).

> No measure in this study can tell whether a non-human source speaks; every measure describes the speech in these recordings and how the
> creators present it.

## Limits

- The scripts make no network call except two that the operator starts: `--fetch` (the public Law of One session pages)
  and the call to the operator's own local model server.
- A local model costs nothing against the model-call ceiling, but its labels are model-coded and not checked by a person.
  Any comparison between its labels and another model's is agreement, never accuracy.
- The question extractor has no speaker labels: a question from the audience and a speaker's own rhetorical question
  are not told apart.
- The prediction prompt has not been run on a real model. Its reply checking and charts were tested against a stand-in
  server only.
- Outputs hold transcript text and quotations. They belong in the private archive, never in this repository.
- Before any of this is used for a count, it needs a registration under the registry's rules.
