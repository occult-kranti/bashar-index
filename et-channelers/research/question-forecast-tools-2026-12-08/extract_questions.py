#!/usr/bin/env python3
"""Extract questions from channeling transcripts into one CSV.

Two modes:
  loo          Law of One session pages (HTML or text). Each numbered exchange
               "12.5 Questioner: ... Ra: ..." becomes one row. Use --fetch to
               download sessions 1-106 from lawofone.info first.
  transcripts  Any folder of .txt transcripts (searched recursively), such as
               speech-to-text of YouTube videos. A question is a sentence that
               ends in "?" or, where punctuation is missing, starts with a
               question word. Speaker is unknown: audience questions and the
               channeler's own rhetorical questions are both kept and flagged.

Examples:
  python extract_questions.py loo --fetch --dir loo_html --out loo_questions.csv
  python extract_questions.py transcripts --dir texts --corpus youtube --out yt_questions.csv
"""
import argparse, csv, html, os, re, sys, urllib.request

QWORDS = r"(?:who|what|when|where|why|how|which|whose|is|are|was|were|do|does|did|can|could|would|will|should|shall|may|might|have|has|had|am)"
TAGS = {"right", "okay", "ok", "yes", "no", "you know", "you see", "isn't it", "is it not", "correct",
        "all right", "alright", "does that make sense", "do you understand", "yeah", "huh", "really"}


def clean_html(raw):
    raw = re.sub(r"(?is)<(script|style|nav|header|footer)[^>]*>.*?</\1>", " ", raw)
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", raw)))


def fetch_loo(folder):
    os.makedirs(folder, exist_ok=True)
    for s in range(1, 107):
        path = os.path.join(folder, "s%03d.html" % s)
        if os.path.exists(path):
            continue
        req = urllib.request.Request("https://www.lawofone.info/s/%d" % s, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=60) as r, open(path, "wb") as f:
            f.write(r.read())
        print("fetched session", s, file=sys.stderr)


def is_interrogative(text):
    t = text.strip()
    return t.endswith("?") or "?" in t or bool(re.match(r"(?i)^(?:and |so |but |then |now |well,? )?" + QWORDS + r"\b", t))


def loo_rows(folder):
    pat = re.compile(r"(\d{1,3})\s*\.\s*(\d{1,3})\s+Questioner:\s*(.*?)\s*Ra:\s*(.*?)(?=\s\d{1,3}\s*\.\s*\d{1,3}\s+(?:Questioner|Ra):|$)", re.S)
    for name in sorted(os.listdir(folder)):
        if not name.lower().endswith((".html", ".htm", ".txt")):
            continue
        raw = open(os.path.join(folder, name), encoding="utf-8", errors="ignore").read()
        text = clean_html(raw) if "<" in raw[:2000] else re.sub(r"\s+", " ", raw)
        seen = set()
        for m in pat.finditer(text):
            sess, num, q, a = int(m.group(1)), int(m.group(2)), m.group(3).strip(), m.group(4).strip()
            if (sess, num) in seen or not q:
                continue
            seen.add((sess, num))
            yield {"corpus": "law_of_one", "source": "session %d" % sess, "item": "%d.%d" % (sess, num),
                   "question": q, "n_words": len(q.split()), "is_interrogative": int(is_interrogative(q)),
                   "rhetorical_tag": 0, "answer_words": len(a.split())}


def split_sentences(text):
    text = re.sub(r"\s+", " ", text)
    return [s.strip() for s in re.split(r"(?<=[.!?])\s+(?=[\"'A-Z0-9])", text) if s.strip()]


def transcript_rows(folder, corpus, min_words):
    for root, _, files in os.walk(folder):
        for name in sorted(files):
            if not name.lower().endswith(".txt"):
                continue
            path = os.path.join(root, name)
            sents = split_sentences(open(path, encoding="utf-8", errors="ignore").read())
            rel = os.path.relpath(path, folder)
            source = rel.split(os.sep)[0] if os.sep in rel else corpus
            for i, s in enumerate(sents):
                ends_q = s.endswith("?")
                starts_q = bool(re.match(r"(?i)^" + QWORDS + r"\b", s)) and not s.endswith((".", "!")) 
                if not (ends_q or starts_q):
                    continue
                core = re.sub(r"[^a-z' ]", "", s.lower()).strip()
                n = len(s.split())
                tag = int(core in TAGS or n < min_words)
                if n > 80:           # run-on speech-to-text, not one question
                    continue
                yield {"corpus": corpus, "source": source, "item": "%s#%d" % (rel, i), "question": s,
                       "n_words": n, "is_interrogative": 1, "rhetorical_tag": tag, "answer_words": ""}


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("mode", choices=["loo", "transcripts"])
    ap.add_argument("--dir", required=True, help="folder of session pages or transcripts")
    ap.add_argument("--out", required=True, help="output CSV")
    ap.add_argument("--corpus", default="youtube", help="corpus label for transcripts mode")
    ap.add_argument("--fetch", action="store_true", help="loo mode: download the 106 sessions into --dir first")
    ap.add_argument("--min-words", type=int, default=4, help="shorter questions are flagged as tags")
    a = ap.parse_args()
    if a.mode == "loo" and a.fetch:
        fetch_loo(a.dir)
    rows = list(loo_rows(a.dir) if a.mode == "loo" else transcript_rows(a.dir, a.corpus, a.min_words))
    cols = ["corpus", "source", "item", "question", "n_words", "is_interrogative", "rhetorical_tag", "answer_words"]
    with open(a.out, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(rows)
    kept = sum(1 for r in rows if not r["rhetorical_tag"])
    print("%d rows written to %s (%d after dropping flagged tags; %d sources)" %
          (len(rows), a.out, kept, len({r["source"] for r in rows})))


if __name__ == "__main__":
    main()
