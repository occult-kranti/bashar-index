#!/usr/bin/env python3
"""From a folder of transcripts to an organised question dataset with topics.

  python3 questions_pipeline.py --transcripts DIR --out OUT [--speech] [--meta meta.csv] [--clusters 12] [--try-clusters 8 12 16 20] [--no-embeddings]

DIR holds one sub-folder per medium or channel, with one .txt file per text or video. --speech marks speech-to-text files
(no speaker labels). meta.csv is optional: columns file (path relative to DIR) or id (file name without .txt), then title and date.

Steps: (1) qa_extract.py finds every question, its reply and the source the text names; (2) each question gets a type, a kind,
who asked it where that is known, a repeated-wording flag and a language flag; (3) content questions are clustered into topics:
personal names removed, sentence embeddings (or TF-IDF when no embedding model is present), 50 principal components, k-means;
(4) the reproducibility of the clusters is measured by repeating the clustering; (5) the rows are written whole and split by
family of claimed source, medium, topic and question type, with cross-tables.

Nothing here can tell whether a non-human source speaks; every count describes the text and how its makers present it.
The output holds transcript text and names. Keep it private."""
import argparse, collections, csv, itertools, json, os, re, sys
import numpy as np
from sklearn.cluster import KMeans
from sklearn.decomposition import PCA, TruncatedSVD
from sklearn.feature_extraction.text import CountVectorizer, TfidfVectorizer, ENGLISH_STOP_WORDS
from sklearn.metrics import adjusted_rand_score, silhouette_score
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import qa_extract as qa, topic_prep
csv.field_size_limit(10**9)
DIRECT = {'open', 'yes_no', 'choice', 'request', 'reported', 'procedural'}
GROUP = lambda t: ('direct question' if t in DIRECT else 'rhetorical' if t == 'rhetorical' else 'tag or check' if t in ('tag', 'tag_final', 'confirmation')
                   else 'short or elliptical' if t == 'short' else 'statement-form or other')
ASKER = dict(dialogue='another labelled speaker', self='the same speaker', paragraph='next paragraph replies (asker not labelled)')
FILLER = ("yes okay ok like just know going really thing things said say says saying think want got mean um uh yeah right ve ll re didn doesn isn wasn aren wouldn couldn let "
          "question questions does did doing make makes made need needs way ways come comes coming came tell told ask asking asked look looking lot kind sort bit actually maybe "
          "sure good great little big shall able speak speaking talk talking answer answers time times people person thank thanks hello hi gonna wanna kinda don hey oh well").split()
slug = lambda t: re.sub(r'[^a-z0-9]+', '-', str(t).lower()).strip('-')[:60] or 'none'
rd = lambda p: list(csv.DictReader(open(p, encoding='utf-8-sig')))


def write(path, rows, cols):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w', newline='', encoding='utf-8') as fh:
        w = csv.DictWriter(fh, cols, extrasaction='ignore'); w.writeheader(); w.writerows(rows)


def cluster(M, k, seed, n_init=5):
    return KMeans(n_clusters=k, n_init=n_init, random_state=seed).fit(M)


def stability(M, k, runs=6, sample=6000):
    """Mean pairwise adjusted Rand agreement between repeated clusterings, and the silhouette of the first."""
    rs = np.random.default_rng(42); s = rs.choice(len(M), size=min(sample, len(M)), replace=False)
    labs = [cluster(M, k, seed).labels_[s] for seed in range(1, runs + 1)]
    ari = [adjusted_rand_score(a, b) for a, b in itertools.combinations(labs, 2)]
    return round(float(np.mean(ari)), 3), round(float(silhouette_score(M[s], labs[0], metric='cosine')), 4)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--transcripts', required=True); ap.add_argument('--out', required=True)
    ap.add_argument('--speech', action='store_true', help='files are speech-to-text without speaker labels')
    ap.add_argument('--meta', help='CSV with file or id, title, date')
    ap.add_argument('--clusters', type=int, default=12); ap.add_argument('--try-clusters', type=int, nargs='*', default=[])
    ap.add_argument('--per-medium', type=int, default=2500, help='most questions one medium may give to the topic fit')
    ap.add_argument('--no-embeddings', action='store_true', help='cluster on TF-IDF reduced by SVD instead of sentence embeddings')
    a = ap.parse_args()
    ex = os.path.join(a.out, 'extract')
    qa.run(a.transcripts, ex, speech_all=a.speech)
    meta = {}
    if a.meta:
        for r in rd(a.meta): meta[r.get('file') or r.get('id')] = r
    files = {}
    for r in rd(os.path.join(ex, 'files.csv')):
        m = meta.get(r['file']) or meta.get(os.path.basename(r['file'])[:-4]) or {}
        title = m.get('title') or r['title']; ent = r['entity']
        if not ent and m.get('title'):                      # a video title that names a known family
            hit = next((re.search(pat, title, re.I) for _, pat in qa.FAMILIES if re.search(pat, title, re.I)), None)
            ent = hit.group(0) if hit else ''
        fam = qa.family(ent) if ent else 'No source named'
        files[r['file']] = dict(medium=r['source'], doc=r['file'], title=title[:200], date=m.get('date', ''), year=m.get('date', '')[:4], claimed_source=ent, family=fam,
                                speech_kind=r['speech_kind'], words=int(r['words']), questions=0, structure=r.get('structure', ''),
                                opening_words=r.get('opening_words', ''), transition_from=r.get('transition_from', ''))
    ans = {r['pair_id']: int(r['answer_words']) for r in rd(os.path.join(ex, 'answers.csv'))}
    rows = []
    for r in rd(os.path.join(ex, 'questions.csv')):
        f = files[r['file']]; f['questions'] += 1
        rows.append(dict(question_id=r['pair_id'], medium=f['medium'], doc=f['doc'], title=f['title'], date=f['date'], year=f['year'], claimed_source=f['claimed_source'], family=f['family'],
                         speaker=r['speaker'], question=r['question'], q_words=int(r['q_words']), q_type=r['q_type'], q_group=GROUP(r['q_type']), pair_type=r['pair_type'],
                         asker=ASKER.get(r['pair_type'], 'not known (no speaker labels)'), has_answer=r['has_answer'], answer_words=ans.get(r['pair_id'], ''), lang=topic_prep.lang(r['question']),
                         segment=r.get('segment', ''), word_at=r.get('word_at', ''), structure=f['structure']))
    docs_of = collections.defaultdict(set)
    key = lambda q: re.sub(r'\W+', ' ', q.lower()).strip()
    for r in rows: docs_of[key(r['question'])].add(r['doc'])
    for r in rows: r['repeated'] = int(len(docs_of[key(r['question'])]) >= 4)
    # ---- topics
    content = np.array([r['q_words'] >= 5 and r['q_group'] in ('direct question', 'statement-form or other') and r['q_type'] not in ('procedural', 'runon') and r['lang'] == 'en' for r in rows])
    speakers = {w for r in rows for w in re.findall(r"[A-Za-z]{3,}", r['speaker'])} | {w for r in rows for w in re.split(r'[^A-Za-z]+', r['medium'])}
    mask_names, names = topic_prep.name_masker([r['question'] for r, c in zip(rows, content) if c], speakers)
    fampat = re.compile("|".join("(?:%s)\\w*" % p for _, p in qa.FAMILIES), re.I)
    texts = [re.sub(r"[’']\w+", " ", fampat.sub(" ", mask_names(r['question']))) for r in rows]
    stop = list(ENGLISH_STOP_WORDS.union(FILLER))
    cidx = [i for i in range(len(rows)) if content[i]]
    quality = dict(content_questions=len(cidx), names_masked=len(names))
    if len(cidx) >= 200:
        ctexts = [texts[i] for i in cidx]
        if a.no_embeddings:
            X = TfidfVectorizer(lowercase=True, stop_words=stop, ngram_range=(1, 2), min_df=3, sublinear_tf=True).fit_transform(ctexts)
            Z = TruncatedSVD(n_components=min(50, X.shape[1] - 1), random_state=42).fit_transform(X); quality['space'] = 'TF-IDF reduced to 50 components'
        else:
            import embed
            E = embed.embed(ctexts); np.save(os.path.join(a.out, 'question_embeddings.npy'), E.astype(np.float32))
            json.dump([rows[i]['question_id'] for i in cidx], open(os.path.join(a.out, 'question_embedding_ids.json'), 'w'))
            Z = E; quality['space'] = '50 principal components of sentence embeddings'
        import random
        rnd = random.Random(42); by = collections.defaultdict(list)
        for j, i in enumerate(cidx):
            if not rows[i]['repeated']: by[rows[i]['medium']].append(j)
        fit = sorted(j for v in by.values() for j in (rnd.sample(v, a.per_medium) if len(v) > a.per_medium else v))   # no one medium sets the topics
        if not a.no_embeddings:
            pca = PCA(n_components=min(50, len(fit) - 1, Z.shape[1]), random_state=42).fit(Z[fit]); Z = pca.transform(Z)
        Z = Z / np.clip(np.linalg.norm(Z, axis=1, keepdims=True), 1e-9, None); ZF = Z[fit]
        tried = []
        for k in sorted(set(a.try_clusters + [a.clusters])):
            if k < len(fit):
                st, sil = stability(ZF, k); tried.append(dict(clusters=k, stability=st, silhouette=sil)); print('clusters', k, 'stability', st, 'silhouette', sil, flush=True)
        km = cluster(ZF, a.clusters, 42, n_init=10)
        cen = km.cluster_centers_ / np.linalg.norm(km.cluster_centers_, axis=1, keepdims=True); sim = Z @ cen.T; lab = sim.argmax(1)
        order = np.argsort(-np.bincount(lab, minlength=a.clusters)); tnum = {int(t): n + 1 for n, t in enumerate(order)}
        cv = CountVectorizer(lowercase=True, stop_words=stop, ngram_range=(1, 2), max_features=60000, token_pattern=r"(?u)\b[a-zA-Z][a-zA-Z-]{2,}\b")
        CM = cv.fit_transform([' '.join(ctexts[j] for j in np.where(lab == t)[0]) for t in range(a.clusters)]).toarray().astype(float); vocab = np.array(cv.get_feature_names_out())
        keep = CM.sum(0) >= 5; CM = CM[:, keep]; vocab = vocab[keep]; S = (CM / np.clip(CM.sum(1, keepdims=True), 1, None)) * np.log(1 + CM.sum() / a.clusters / (CM.sum(0) + 1))
        tlabel = {}
        for t in range(a.clusters):
            ws = []
            for j in np.argsort(-S[t]):
                if not any(vocab[j] in o.split() or o in vocab[j].split() for o in ws): ws.append(vocab[j])
                if len(ws) == 4: break
            tlabel[tnum[t]] = ', '.join(ws)
        for j, i in enumerate(cidx):
            rows[i]['topic'] = tnum[int(lab[j])]; rows[i]['topic_label'] = tlabel[rows[i]['topic']]; rows[i]['topic_weight'] = round(float(sim[j].max()), 3)
        quality.update(clusters=a.clusters, tried=tried, topics=[dict(topic=t, label=tlabel[t]) for t in sorted(tlabel)])
    for r in rows:
        r.setdefault('topic', 0); r.setdefault('topic_label', 'not placed (procedural, tag, short, run-on or not English)'); r.setdefault('topic_weight', '')
    # ---- write
    cols = ['question_id', 'medium', 'claimed_source', 'family', 'title', 'date', 'year', 'doc', 'speaker', 'question', 'q_words', 'q_type', 'q_group', 'pair_type', 'asker', 'has_answer',
            'answer_words', 'repeated', 'lang', 'topic', 'topic_label', 'topic_weight', 'segment', 'word_at', 'structure']
    write(os.path.join(a.out, 'questions_all.csv'), rows, cols)
    for folder, keyf in (('by_claimed_source_family', lambda r: r['family']), ('by_medium', lambda r: r['medium']), ('by_question_type', lambda r: r['q_type']),
                         ('by_topic', lambda r: 'topic-%02d-%s' % (r['topic'], slug(r['topic_label'])[:40]))):
        g = collections.defaultdict(list)
        for r in rows: g[keyf(r)].append(r)
        for k, rs in g.items(): write(os.path.join(a.out, folder, slug(k) + '.csv'), rs, cols)
    write(os.path.join(a.out, 'summary', 'texts.csv'), sorted(files.values(), key=lambda f: (f['medium'], f['doc'])), ['medium', 'title', 'date', 'claimed_source', 'family', 'speech_kind', 'words', 'questions', 'doc'])
    def cross(x, y, name):
        c = collections.Counter((r[x], r[y]) for r in rows); xs = sorted({k[0] for k in c}, key=lambda v: -sum(n for k, n in c.items() if k[0] == v)); ys = sorted({k[1] for k in c}, key=str)
        with open(os.path.join(a.out, 'summary', name), 'w', newline='', encoding='utf-8') as fh:
            w = csv.writer(fh); w.writerow([x + ' \\ ' + y] + ys + ['total']); [w.writerow([v] + [c[(v, u)] for u in ys] + [sum(c[(v, u)] for u in ys)]) for v in xs]
    cross('family', 'topic_label', 'family_by_topic.csv'); cross('medium', 'topic_label', 'medium_by_topic.csv'); cross('family', 'q_type', 'family_by_question_type.csv'); cross('medium', 'family', 'medium_by_family.csv')
    summary = dict(extractor=qa.VERSION, texts=len(files), mediums=len({f['medium'] for f in files.values()}), questions=len(rows), direct=sum(r['q_group'] == 'direct question' for r in rows),
                   kinds=collections.Counter(r['q_group'] for r in rows).most_common(), types=collections.Counter(r['q_type'] for r in rows).most_common(),
                   families=collections.Counter(r['family'] for r in rows).most_common(), repeated=sum(r['repeated'] for r in rows), not_english=sum(r['lang'] != 'en' for r in rows), topic_quality=quality)
    json.dump(summary, open(os.path.join(a.out, 'summary', 'summary.json'), 'w'), ensure_ascii=False, indent=1)
    print('questions', summary['questions'], 'direct', summary['direct'], 'texts', summary['texts'], 'mediums', summary['mediums'])


if __name__ == '__main__':
    main()
