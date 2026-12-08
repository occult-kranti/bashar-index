#!/usr/bin/env python3
"""Find statements about the future in transcripts with a small local language model.

Pipeline:
  1. split each transcript into overlapping word chunks;
  2. keep only chunks that contain a future cue (a cheap regex prefilter, so the
     model reads a fraction of the text);
  3. ask a local model (7B to 9B class, served by Ollama or any OpenAI-compatible
     server) to return the predictions in each chunk as JSON;
  4. validate every item: the quoted words must really occur in the chunk, or the
     item is dropped as invented;
  5. write predictions.csv, then draw charts with --chart.

Nothing here judges whether a prediction came true. Labels are model-made and need
a human check on a sample before any number is reported.

Examples:
  ollama pull gemma2:9b        # or mistral:7b, llama3.1:8b, qwen2.5:7b
  python extract_predictions.py run --dir texts --out predictions.csv --model gemma2:9b
  python extract_predictions.py run --dir texts --out x.csv --dry-run     # prefilter only, no model
  python extract_predictions.py chart --csv predictions.csv --outdir charts
"""
import argparse, csv, json, os, re, sys, time, urllib.request

CUES = re.compile(
    r"(?i)\b(?:will|won't|shall|going to|gonna|about to|is coming|are coming|will be|by (?:the )?(?:end|year|fall|spring|summer|winter|middle)"
    r"|in the (?:next|coming)|within (?:the next )?\w+ (?:days|weeks|months|years)|soon|upcoming|prediction|predict|forecast|timeline"
    r"|(?:19|20)\d\d|next (?:year|month|decade)|years? from now|window|disclosure|first contact|open contact|landing|event|shift)\b")
STRONG = re.compile(r"(?i)\b(?:will|shall|going to|gonna|by (?:the )?(?:end|year)|in the (?:next|coming)|within|(?:20)\d\d|next (?:year|month|decade)|predict)\b")

SYSTEM = """You extract predictions from a transcript excerpt. A prediction is a statement that something will or will not happen in the future, in the outside world or to people in general. Do not include: advice, instructions, promises about this session, statements about the past or present, descriptions of how things work, or the listener's personal future in a private reading.

Return only JSON, with this shape and nothing else:
{"predictions": [{"quote": "...", "claim": "...", "target_date": "...", "date_type": "...", "topic": "...", "specificity": 0, "hedged": false}]}

Field rules:
- quote: the exact words from the excerpt, copied without change, at most 40 words.
- claim: the prediction restated in one plain sentence.
- target_date: the year, year range or date stated (for example "2027", "2026-2030", "2027-03"), or "" if none is stated. Never guess a date.
- date_type: one of "exact", "year", "range", "relative" (such as "in three years"), "vague" (such as "soon"), "none".
- topic: one of "contact_or_disclosure", "earth_changes", "politics_or_economy", "technology", "spiritual_shift", "health", "conflict", "other".
- specificity: 0 if it could never be checked, 1 if it could be checked only loosely, 2 if a named event with a time limit that an outsider could check.
- hedged: true if the speaker qualifies it (probably, may, potential, up to you, timelines can change).
If the excerpt has no prediction, return {"predictions": []}."""

EXAMPLE_USER = 'Excerpt:\n"""\nand as we have said many times you are creators. by the autumn of 2027 your governments will, in all probability, acknowledge that they are in contact with other civilizations. so breathe, relax, and follow your excitement.\n"""'
EXAMPLE_REPLY = json.dumps({"predictions": [{
    "quote": "by the autumn of 2027 your governments will, in all probability, acknowledge that they are in contact with other civilizations",
    "claim": "Governments will acknowledge contact with other civilizations by autumn 2027.",
    "target_date": "2027", "date_type": "year", "topic": "contact_or_disclosure", "specificity": 2, "hedged": True}]})

TOPICS = {"contact_or_disclosure", "earth_changes", "politics_or_economy", "technology", "spiritual_shift", "health", "conflict", "other"}
DTYPES = {"exact", "year", "range", "relative", "vague", "none"}


def chunks(text, size, overlap):
    words = text.split()
    step = max(1, size - overlap)
    for i in range(0, max(1, len(words)), step):
        part = words[i:i + size]
        if part:
            yield i, " ".join(part)
        if i + size >= len(words):
            break


def wanted(chunk, min_cues):
    return len(STRONG.findall(chunk)) >= min_cues and bool(CUES.search(chunk))


def call_model(url, model, chunk, timeout, api_key):
    body = {"model": model, "temperature": 0, "response_format": {"type": "json_object"},
            "messages": [{"role": "system", "content": SYSTEM},
                         {"role": "user", "content": EXAMPLE_USER}, {"role": "assistant", "content": EXAMPLE_REPLY},
                         {"role": "user", "content": 'Excerpt:\n"""\n%s\n"""' % chunk}]}
    req = urllib.request.Request(url, data=json.dumps(body).encode(), headers={
        "Content-Type": "application/json", "Authorization": "Bearer " + api_key})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.load(r)["choices"][0]["message"]["content"]


def norm(s):
    return re.sub(r"[^a-z0-9 ]", "", re.sub(r"\s+", " ", s.lower())).strip()


def parse_reply(reply, chunk):
    """Return (valid items, number dropped). Tolerates text around the JSON."""
    m = re.search(r"\{.*\}", reply, re.S)
    if not m:
        return [], 0
    try:
        items = json.loads(m.group(0)).get("predictions", [])
    except (ValueError, AttributeError):
        return [], 0
    good, dropped, body = [], 0, norm(chunk)
    for it in items if isinstance(items, list) else []:
        if not isinstance(it, dict):
            dropped += 1; continue
        quote = str(it.get("quote", "")).strip()
        q = norm(quote)
        # the quote must be in the excerpt (first 8 words are enough to allow small copy slips)
        if len(q.split()) < 4 or " ".join(q.split()[:8]) not in body:
            dropped += 1; continue
        date = str(it.get("target_date", "") or "").strip()
        if date and not re.search(r"(19|20)\d\d", date):
            date = ""
        if date and not any(y in chunk for y in re.findall(r"(?:19|20)\d\d", date)):
            date = ""                                  # a year the excerpt never states
        dt = it.get("date_type") if it.get("date_type") in DTYPES else ("year" if date else "none")
        try:
            spec = min(2, max(0, int(it.get("specificity", 0))))
        except (TypeError, ValueError):
            spec = 0
        good.append({"quote": quote, "claim": str(it.get("claim", "")).strip(), "target_date": date, "date_type": dt,
                     "topic": it.get("topic") if it.get("topic") in TOPICS else "other",
                     "specificity": spec, "hedged": int(bool(it.get("hedged", False)))})
    return good, dropped


def run(a):
    files = sorted(os.path.join(r, n) for r, _, fs in os.walk(a.dir) for n in fs if n.lower().endswith(".txt"))
    if a.limit:
        files = files[:a.limit]
    done = set()
    if a.resume and os.path.exists(a.out):
        done = {r["file"] for r in csv.DictReader(open(a.out, encoding="utf-8"))}
    cols = ["source", "file", "word_offset", "quote", "claim", "target_date", "date_type", "topic", "specificity", "hedged", "model"]
    out = None
    if not a.dry_run:
        new = not (a.resume and os.path.exists(a.out))
        out = open(a.out, "a" if not new else "w", newline="", encoding="utf-8")
        w = csv.DictWriter(out, fieldnames=cols)
        if new:
            w.writeheader()
    total = kept = found = dropped = errors = 0
    seen = set()
    for path in files:
        rel = os.path.relpath(path, a.dir)
        if rel in done:
            continue
        source = rel.split(os.sep)[0] if os.sep in rel else ""
        text = re.sub(r"\s+", " ", open(path, encoding="utf-8", errors="ignore").read())
        for off, ch in chunks(text, a.chunk_words, a.overlap):
            total += 1
            if not wanted(ch, a.min_cues):
                continue
            kept += 1
            if a.dry_run:
                continue
            try:
                reply = call_model(a.url, a.model, ch, a.timeout, a.api_key)
            except Exception as e:                      # keep going; the file can be rerun with --resume
                errors += 1
                print("model error on %s@%d: %s" % (rel, off, e), file=sys.stderr)
                time.sleep(1)
                continue
            items, d = parse_reply(reply, ch)
            dropped += d
            for it in items:
                key = (rel, norm(it["quote"])[:80])     # overlapping chunks repeat the same quote
                if key in seen:
                    continue
                seen.add(key); found += 1
                w.writerow(dict(it, source=source, file=rel, word_offset=off, model=a.model))
            out.flush()
    if out:
        out.close()
    print("files %d | chunks %d | sent to model %d (%.0f%%) | predictions %d | dropped as unsupported %d | errors %d" %
          (len(files), total, kept, 100 * kept / max(1, total), found, dropped, errors))


def chart(a):
    import collections
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    rows = list(csv.DictReader(open(a.csv, encoding="utf-8")))
    os.makedirs(a.outdir, exist_ok=True)
    years = collections.Counter()
    for r in rows:
        m = re.search(r"(19|20)\d\d", r["target_date"])
        if m:
            years[int(m.group(0))] += 1
    fig, ax = plt.subplots(figsize=(9, 4))
    if years:
        xs = sorted(years); ax.bar(xs, [years[x] for x in xs], color="#1f4e79")
    ax.set_xlabel("Year the prediction points to"); ax.set_ylabel("Predictions")
    ax.set_title("Dated predictions by target year (n = %d of %d)" % (sum(years.values()), len(rows)))
    fig.tight_layout(); fig.savefig(os.path.join(a.outdir, "predictions_by_target_year.png"), dpi=160); plt.close(fig)

    topics = collections.Counter(r["topic"] for r in rows)
    spec = collections.defaultdict(collections.Counter)
    for r in rows:
        spec[r["topic"]][r["specificity"]] += 1
    order = [t for t, _ in topics.most_common()]
    fig, ax = plt.subplots(figsize=(9, 4)); left = [0] * len(order)
    for s, col, lab in (("0", "#c9d1da", "cannot be checked"), ("1", "#7fa3c7", "loosely checkable"), ("2", "#1f4e79", "checkable, with a time limit")):
        vals = [spec[t][s] for t in order]
        ax.barh(order, vals, left=left, color=col, label=lab); left = [l + v for l, v in zip(left, vals)]
    ax.invert_yaxis(); ax.set_xlabel("Predictions"); ax.legend(frameon=False); ax.set_title("Predictions by topic and checkability")
    fig.tight_layout(); fig.savefig(os.path.join(a.outdir, "predictions_by_topic.png"), dpi=160); plt.close(fig)

    with open(os.path.join(a.outdir, "prediction_summary.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f); w.writerow(["source", "predictions", "dated", "checkable_with_time_limit", "hedged"])
        by = collections.defaultdict(list)
        for r in rows:
            by[r["source"]].append(r)
        for s, g in sorted(by.items(), key=lambda x: -len(x[1])):
            w.writerow([s, len(g), sum(1 for r in g if r["target_date"]), sum(1 for r in g if r["specificity"] == "2"),
                        sum(1 for r in g if r["hedged"] == "1")])
    print("charts and summary written to", a.outdir)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    r = sub.add_parser("run"); r.add_argument("--dir", required=True); r.add_argument("--out", required=True)
    r.add_argument("--model", default="gemma2:9b"); r.add_argument("--url", default="http://localhost:11434/v1/chat/completions")
    r.add_argument("--api-key", default="ollama"); r.add_argument("--chunk-words", type=int, default=350)
    r.add_argument("--overlap", type=int, default=50); r.add_argument("--min-cues", type=int, default=2)
    r.add_argument("--timeout", type=int, default=180); r.add_argument("--limit", type=int, default=0, help="only the first N files")
    r.add_argument("--dry-run", action="store_true", help="count the chunks the model would read, without calling it")
    r.add_argument("--resume", action="store_true", help="skip files already in --out")
    c = sub.add_parser("chart"); c.add_argument("--csv", required=True); c.add_argument("--outdir", default="charts")
    a = ap.parse_args()
    run(a) if a.cmd == "run" else chart(a)


if __name__ == "__main__":
    main()
