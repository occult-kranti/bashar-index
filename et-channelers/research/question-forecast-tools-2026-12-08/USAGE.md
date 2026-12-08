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

## From a folder of transcripts to the question dataset

```
python3 questions_pipeline.py --transcripts DIR --out OUT [--speech] [--meta meta.csv] [--clusters 12] [--try-clusters 8 12 16 20] [--no-embeddings]
```

Writes `OUT/questions_all.csv`, the same rows split under `by_claimed_source_family/`, `by_medium/`, `by_topic/` and
`by_question_type/`, cross-tables and `summary.json` under `OUT/summary/`, and the raw extraction under `OUT/extract/`.
With sentence embeddings it needs `onnxruntime`, `tokenizers` and the model folder named by `MINILM_ONNX_DIR`;
with `--no-embeddings` it needs only `numpy` and `scikit-learn`.

## Collecting text that creators already publish

```
python3 crawl_transcripts.py --sites sites.json --out transcripts_from_sites --contact "address or page for site owners" --dry-run
python3 crawl_transcripts.py --sites sites.json --out transcripts_from_sites --contact "address or page for site owners" --only some-person-id --limit 20
```

`sites.json` is a list of objects with `person_id`, `site_url`, `listing_method` (`wp-json`, `sitemap`, `rss` or `substack`),
`listing_url`, `access`, `full_text`, `robots` and `usable`. The site list itself names creators and stays in the private
archive. `--dry-run` only lists posts. The collected folder has the layout `questions_pipeline.py` reads.

Since extractor 3.3 each question also carries `segment` (`opening` before the point where questions from a listener start, `exchange` after it,
empty when no start was found), `word_at` (its word position in the text) and `structure` (the shape of the text). On text without speaker
labels these come from wording alone and are a rough guess; see the README.
