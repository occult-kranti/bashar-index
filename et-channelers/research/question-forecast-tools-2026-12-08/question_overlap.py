#!/usr/bin/env python3
"""Measure how far the questions in two or more corpora overlap.

Input: question CSVs made by extract_questions.py (columns corpus, source, question).
Method: each question becomes a vector (TF-IDF by default; sentence embeddings with
--embed MODEL if sentence-transformers is installed). For every ordered pair of
corpora A -> B it reports the share of A's questions whose nearest question in B is
at least --threshold similar, with a shuffled-vocabulary baseline, and it clusters
all questions into topics to show which topics each corpus asks about.

Example:
  python question_overlap.py loo_questions.csv yt_questions.csv --outdir overlap --topics 20
"""
import argparse, csv, os, random
import numpy as np
from sklearn.cluster import KMeans
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.preprocessing import normalize


def load(paths, keep_tags, max_per_source, seed):
    rows = []
    for p in paths:
        for r in csv.DictReader(open(p, encoding="utf-8")):
            if not keep_tags and r.get("rhetorical_tag") == "1":
                continue
            rows.append(r)
    if max_per_source:                      # stop one prolific source dominating a corpus
        rnd, by = random.Random(seed), {}
        for r in rows:
            by.setdefault((r["corpus"], r["source"]), []).append(r)
        rows = [r for g in by.values() for r in (rnd.sample(g, max_per_source) if len(g) > max_per_source else g)]
    return rows


def vectors(texts, embed):
    if embed:
        from sentence_transformers import SentenceTransformer
        m = SentenceTransformer(embed)
        return normalize(m.encode(texts, batch_size=64, show_progress_bar=True)), None
    vec = TfidfVectorizer(lowercase=True, stop_words="english", ngram_range=(1, 2), min_df=2, sublinear_tf=True)
    return vec.fit_transform(texts), vec


def nearest(A, B, block=2000):
    best, arg = [], []
    for i in range(0, A.shape[0], block):
        s = A[i:i + block] @ B.T
        s = s.toarray() if hasattr(s, "toarray") else np.asarray(s)
        best.append(s.max(axis=1)); arg.append(s.argmax(axis=1))
    return np.concatenate(best), np.concatenate(arg)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("csvs", nargs="+")
    ap.add_argument("--outdir", default="overlap")
    ap.add_argument("--threshold", type=float, default=0.5, help="similarity that counts as a match")
    ap.add_argument("--topics", type=int, default=20)
    ap.add_argument("--embed", default="", help="sentence-transformers model name, e.g. all-mpnet-base-v2")
    ap.add_argument("--keep-tags", action="store_true", help="keep questions flagged as rhetorical tags")
    ap.add_argument("--max-per-source", type=int, default=0, help="cap questions per source (0 = no cap)")
    ap.add_argument("--seed", type=int, default=42)
    a = ap.parse_args()
    os.makedirs(a.outdir, exist_ok=True)
    rows = load(a.csvs, a.keep_tags, a.max_per_source, a.seed)
    texts = [r["question"] for r in rows]
    corp = np.array([r["corpus"] for r in rows])
    X, vec = vectors(texts, a.embed)
    names = sorted(set(corp))
    print("questions per corpus:", {n: int((corp == n).sum()) for n in names})

    rng = np.random.default_rng(a.seed)
    with open(os.path.join(a.outdir, "overlap_summary.csv"), "w", newline="", encoding="utf-8") as fs, \
         open(os.path.join(a.outdir, "nearest_matches.csv"), "w", newline="", encoding="utf-8") as fm:
        ws, wm = csv.writer(fs), csv.writer(fm)
        ws.writerow(["from", "to", "n_from", "mean_best_similarity", "share_matched", "baseline_share_matched", "threshold"])
        wm.writerow(["from", "to", "similarity", "question", "nearest_question", "from_source", "to_source"])
        for A in names:
            for B in names:
                if A == B:
                    continue
                ia, ib = np.where(corp == A)[0], np.where(corp == B)[0]
                best, arg = nearest(X[ia], X[ib])
                # baseline: the same A questions against B with feature columns shuffled,
                # which keeps each question's length and weight profile but breaks shared meaning
                perm = rng.permutation(X.shape[1])
                base, _ = nearest(X[ia][:, perm], X[ib])
                ws.writerow([A, B, len(ia), round(float(best.mean()), 4), round(float((best >= a.threshold).mean()), 4),
                             round(float((base >= a.threshold).mean()), 4), a.threshold])
                for k in np.argsort(-best)[:500]:
                    wm.writerow([A, B, round(float(best[k]), 3), texts[ia[k]], texts[ib[arg[k]]],
                                 rows[ia[k]]["source"], rows[ib[arg[k]]]["source"]])
                print("%s -> %s: mean best %.3f, matched %.1f%% (baseline %.1f%%)" %
                      (A, B, best.mean(), 100 * (best >= a.threshold).mean(), 100 * (base >= a.threshold).mean()))

    k = min(a.topics, max(2, X.shape[0] // 20))
    km = KMeans(n_clusters=k, n_init=5, random_state=a.seed).fit(X)
    with open(os.path.join(a.outdir, "question_topics.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["topic", "n_questions", "top_terms"] + ["share_of_" + n for n in names] + ["example"])
        terms = vec.get_feature_names_out() if vec is not None else None
        for c in np.argsort(-np.bincount(km.labels_, minlength=k)):
            idx = np.where(km.labels_ == c)[0]
            top = ", ".join(terms[i] for i in np.argsort(-km.cluster_centers_[c])[:8]) if terms is not None else ""
            # share of each corpus's own questions that fall in this topic (comparable across corpus sizes)
            shares = [round(float((corp[idx] == n).sum() / max(1, (corp == n).sum())), 4) for n in names]
            d = X[idx] @ km.cluster_centers_[c]
            w.writerow([int(c), len(idx), top] + shares + [texts[idx[int(np.argmax(d))]]])
    print("written:", ", ".join(sorted(os.listdir(a.outdir))))


if __name__ == "__main__":
    main()
