# Channeling transcript tools

Three scripts. Python 3.9+, with scikit-learn, numpy and matplotlib. No other packages are required.

## 1. Extract questions

    python extract_questions.py loo --fetch --dir loo_html --out loo_questions.csv
    python extract_questions.py transcripts --dir path/to/transcripts --corpus youtube --out yt_questions.csv

- `loo` reads the Law of One session pages. Every numbered exchange ("12.5 Questioner: ... Ra: ...") is one row.
- `transcripts` reads every `.txt` under a folder. The first folder level is taken as the source (one folder per channel).
- Rows flagged `rhetorical_tag = 1` are short tags such as "right?" and are dropped by the overlap script by default.
- Limit: without speaker labels, an audience question and the speaker's own rhetorical question look the same.

## 2. Measure question overlap

    python question_overlap.py loo_questions.csv yt_questions.csv --outdir overlap --topics 20 --max-per-source 400

Writes three files:
- `overlap_summary.csv`: for each pair of corpora, the share of questions with a close match in the other corpus, next to a shuffled baseline.
- `nearest_matches.csv`: the 500 closest question pairs for each direction, for reading by eye.
- `question_topics.csv`: question clusters with their top terms and the share of each corpus in each cluster.

Add `--embed all-mpnet-base-v2` to use sentence embeddings instead of TF-IDF (needs `pip install sentence-transformers`).

## 3. Extract predictions with a small local model

    ollama pull gemma2:9b
    python extract_predictions.py run --dir path/to/transcripts --out predictions.csv --model gemma2:9b
    python extract_predictions.py chart --csv predictions.csv --outdir charts

- `--dry-run` shows how many chunks the model would read without calling it.
- `--resume` skips files already in the output, so a stopped run can continue.
- `--min-cues 3` makes the prefilter stricter and the run faster.
- Any OpenAI-compatible server works: set `--url` and `--model`.
- Every extracted quote is checked against the excerpt; items whose quote is not in the text are dropped, and a year that the excerpt never states is blanked.

The prediction labels are made by a model. Check a random sample by hand before reporting any count.
