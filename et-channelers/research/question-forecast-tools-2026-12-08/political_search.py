"""Political themes and named public figures in a question dataset and its transcripts.

Word lists and name patterns only: this counts what texts talk about. It does not judge any statement or any person.

    python3 political_search.py --questions OUT/questions_all.csv --transcripts DIR --out OUT/political [--names public_figures.csv]

--questions   the questions_all.csv written by questions_pipeline.py (needs question_id, medium, doc, question)
--transcripts the same folder of .txt files the pipeline read (DIR/<medium>/<file>.txt); optional
--names       a CSV with name, group, pattern (a regular expression matched with capitals as written)

Writes political_themes.csv, political_questions.csv, political_share_by_medium.csv and named_public_figures.csv.
Rows that describe fewer than --min-mediums mediums (default 5) are left out of named_public_figures.csv.
"""
import argparse, collections, csv, os, re

THEMES = collections.OrderedDict([
 ('Government and politicians', r"\b(?:president(?:s|ial)?|prime ministers?|governments?|congress|senat(?:e|ors?)|parliaments?|white house|politic(?:s|al|ians?)|democrats?|republicans?|political part(?:y|ies)|supreme court|constitution(?:al)?|legislation|dictators?|monarchy|regimes?|kremlin|geopolitic\w*)\b"),
 ('Elections and voting', r"\b(?:elections?|electoral|vot(?:e|es|ed|ing|ers?)|ballots?|candidac(?:y|ies)|presidential candidates?|election campaign|inauguration|midterms?)\b"),
 ('War and armed conflict', r"\b(?:wars?|warfare|invasions?|invad(?:e|ed|ing)|militar(?:y|ies)|arm(?:y|ies)|troops|soldiers|missiles?|nuclear (?:war|weapons?|bombs?|strikes?)|bombings?|nato|ceasefire|ukrain\w*|gaza|israel\w*|palestin\w*|iran(?:ian)?s?|north korea\w*|taiwan\w*|syria|terroris\w+)\b"),
 ('Hidden power and control', r"\b(?:cabal|deep state|illuminati|elites?|new world order|globalists?|shadow government|world economic forum|great reset|surveillance|censorship|mainstream media|propaganda|the powers that be)\b"),
 ('Protest, law and rights', r"\b(?:protest(?:s|ers|ing)?|revolutions?|riots?|uprisings?|immigra\w+|refugees?|abortion|gun (?:control|laws?|violence)|racis[mt]\w*|human rights|freedom of speech|civil (?:war|rights|unrest)|martial law)\b"),
 ('Economy, money and the financial system', r"\b(?:econom(?:y|ies|ic)|inflation|recession|federal reserve|central banks?|banking|bankers|currenc(?:y|ies)|stock markets?|tax(?:es|ation)|tariffs?|national debt|financial (?:system|reset|collapse|crisis)|crypto\w*|bitcoin|nesara|gesara|quantum financial)\b"),
 ('Disclosure and government secrecy', r"\b(?:disclosure|cover[- ]?ups?|pentagon|uaps?|whistle-?blowers?|classified|declassif\w+|cia|fbi|nasa|area 51|black budget|secret space program)\b"),
 ('Pandemic and public health measures', r"\b(?:covid\w*|coronavirus|pandemics?|vaccin\w+|lockdowns?|quarantine)\b")])
CORE = list(THEMES)[:5]            # counted as political; the other three are adjacent themes
TH = {k: re.compile(v, re.I) for k, v in THEMES.items()}
csv.field_size_limit(10**9)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--questions', required=True); ap.add_argument('--transcripts'); ap.add_argument('--out', required=True)
    ap.add_argument('--names', default=os.path.join(os.path.dirname(os.path.abspath(__file__)), 'public_figures.csv'))
    ap.add_argument('--min-mediums', type=int, default=5)
    a = ap.parse_args(); os.makedirs(a.out, exist_ok=True)
    figs = [(r['name'], r['group'], re.compile(r['pattern'])) for r in csv.DictReader(open(a.names, encoding='utf-8'))]
    Q = list(csv.DictReader(open(a.questions, encoding='utf-8-sig')))
    for r in Q:
        r['_th'] = [k for k, rx in TH.items() if rx.search(r['question'])]
        r['_fig'] = [n for n, _, rx in figs if rx.search(r['question'])]
    docs = []
    if a.transcripts:
        for root, _, fs in os.walk(a.transcripts):
            for n in fs:
                if not n.endswith('.txt'): continue
                p = os.path.join(root, n); text = open(p, encoding='utf-8', errors='ignore').read(); w = max(1, len(text.split()))
                hits = {k: len(rx.findall(text)) for k, rx in TH.items()}; core = sum(hits[k] for k in CORE)
                docs.append(dict(medium=os.path.relpath(p, a.transcripts).split(os.sep)[0], hits=hits, political=core >= 3 and 1000 * core / w >= 1,
                                 figs={m for m, _, rx in figs if rx.search(text)}))

    def wr(name, cols, rows):
        with open(os.path.join(a.out, name), 'w', newline='', encoding='utf-8-sig') as fh:
            w = csv.writer(fh); w.writerow(cols); w.writerows(rows)
    wr('political_themes.csv', ['theme', 'counted_as_political', 'questions', 'texts_with_two_or_more_mentions'],
       [[k, 'yes' if k in CORE else 'no, adjacent', sum(k in r['_th'] for r in Q), sum(d['hits'][k] >= 2 for d in docs)] for k in THEMES])
    wr('political_questions.csv', ['question_id', 'medium', 'doc', 'question', 'political_themes', 'counted_as_political', 'public_figures_named'],
       [[r['question_id'], r['medium'], r['doc'], r['question'], '; '.join(r['_th']), int(any(t in CORE for t in r['_th'])), '; '.join(r['_fig'])] for r in Q if r['_th'] or r['_fig']])
    c = collections.Counter(d['medium'] for d in docs); h = collections.Counter(d['medium'] for d in docs if d['political'])
    wr('political_share_by_medium.csv', ['medium', 'political_texts', 'texts', 'percent'], sorted(([m, h[m], c[m], round(100 * h[m] / c[m], 2)] for m in c), key=lambda x: -x[3]))
    rows = []
    for n, g, _ in figs:
        dd = [d for d in docs if n in d['figs']]; qq = sum(n in r['_fig'] for r in Q); nm = len({d['medium'] for d in dd} | {r['medium'] for r in Q if n in r['_fig']})
        if nm >= a.min_mediums: rows.append([n, g, len(dd), nm, qq])
    wr('named_public_figures.csv', ['name', 'group', 'texts', 'mediums', 'questions'], sorted(rows, key=lambda x: -x[2]))
    pol = sum(any(t in CORE for t in r['_th']) for r in Q)
    print('questions', len(Q), 'political', pol, '| texts', len(docs), 'political', sum(d['political'] for d in docs), '| public figures kept', len(rows), 'of', len(figs))


if __name__ == '__main__':
    main()
