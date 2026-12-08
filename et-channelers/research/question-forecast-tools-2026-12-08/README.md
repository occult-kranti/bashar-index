# Question and forecast tools (8 December 2026)

Written 2026-12-08 at 02:46 UTC (from `date -u`). This folder adds three scripts and one background briefing.
Everything here is **exploratory; not a test of H1-H10**. Nothing here is registered, no count from these scripts has
been read into any result, and no output of theirs is in this repository.

> No measure in this study can tell whether a non-human source speaks; every measure describes the speech in these
> recordings and how the creators present it.

## What is here

| File | What it does |
| --- | --- |
| `extract_questions.py` | Lists the questions in a folder of transcripts, and the numbered questioner turns of the Law of One session pages. |
| `question_overlap.py` | Scores how far the questions of two or more corpora overlap, against a shuffled baseline, and groups them into topics. |
| `extract_predictions.py` | Asks a small local language model (7B to 9B class) for the statements about the future in each transcript, checks each quoted item against the text, and draws charts. |
| `qa_extract.py` | Version 3.0. Pairs each question with its answer across file layouts (inline labels, labels on their own line, paragraphs, hard-wrapped text, recogniser segments, caption turns), types each question, reads the claimed source from the text itself, and labels the kind of a recording. Revised three times after reading files by hand. |
| `embed.py` | Sentence embeddings (all-MiniLM-L6-v2, ONNX) with long texts split into chunks and averaged. |
| `research-questions-2026-12-08.md` | The two research questions set on 7 December (RQ-A and RQ-B), their planned figures, the instruments and the method commitments. |
| `USAGE.md` | Commands and options. |
| `background/literature-briefing-2026-12-07.pdf` | A cited literature briefing written for the owner. It names published sources and authors; it holds nothing from the cohort. |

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
