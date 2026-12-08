"""Draws political-plots-2026-12-08.png from political-aggregates-2026-12-08.csv (aggregates only; every row rests on five or more mediums).

    python3 plot_political_aggregates.py
"""
import csv, os, textwrap
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
H = os.path.dirname(os.path.abspath(__file__))
R = list(csv.DictReader(open(os.path.join(H, 'political-aggregates-2026-12-08.csv'), encoding='utf-8')))
G_ = {r['name']: r['group'] for r in csv.DictReader(open(os.path.join(H, 'public_figures.csv'), encoding='utf-8'))}
get = lambda c: [(r['label'], float(r['value'])) for r in R if r['chart'] == c]
tot = {r['label']: int(float(r['value'])) for r in R if r['chart'] == 'totals'}
B, O, A, Y, G = '#257de0', '#f47230', '#00b894', '#f2a600', '#666666'
plt.rcParams.update({'font.size': 9, 'font.family': 'DejaVu Sans', 'axes.spines.top': False, 'axes.spines.right': False, 'axes.spines.left': False})
fig = plt.figure(figsize=(13, 15)); gs = fig.add_gridspec(3, 2, height_ratios=[1.15, 0.8, 1.9], hspace=0.42, wspace=0.95, left=0.24, right=0.95, top=0.9, bottom=0.05)

def hb(a, items, title, sub, colors=None, fmt='{:,.0f}', wrap=38):
    labels = [textwrap.fill(l, wrap) for l, _ in items]; vals = [v for _, v in items]; y = list(range(len(items)))[::-1]
    a.barh(y, vals, color=colors or B, height=0.62); a.set_yticks(y); a.set_yticklabels(labels); a.tick_params(length=0); a.xaxis.set_visible(False)
    mx = max(vals) if vals else 1
    for yi, v in zip(y, vals): a.text(v + mx * 0.015, yi, fmt.format(v), va='center', color='#333')
    a.set_title(title, loc='left', fontsize=11, fontweight='bold', pad=20)
    a.annotate(sub, xy=(0, 1), xycoords='axes fraction', xytext=(0, 6), textcoords='offset points', fontsize=8.5, color=G); a.set_xlim(0, mx * 1.15)

th = get('questions matching a theme')
hb(fig.add_subplot(gs[0, 0]), th, 'Political themes in questions', 'Questions matching each word list; one can match several', [B if '(adjacent)' not in l else '#9dbfe8' for l, _ in th])
hb(fig.add_subplot(gs[0, 1]), get('cluster of political questions'), 'Clusters of the political questions', 'Clusters of sentence embeddings, named by distinctive words', wrap=30)
body, kind = get('political share of texts and videos'), get('political share by kind of recording')
hb(fig.add_subplot(gs[1, 0]), body + kind, 'Share of political texts and videos', 'Percent, by body of text (orange) and kind of recording (blue)', [O] * len(body) + [B] * len(kind), '{:.1f}%')
hb(fig.add_subplot(gs[1, 1]), get('political share of questions, by part of the recording'), 'Political questions, by part of the recording', 'Percent of the questions in each part of a recording', None, '{:.2f}%', 22)
col = {'Politics: United States': B, 'Politics: other countries and history': O, 'Business, finance and technology': A, 'Science and medicine': Y}
fg = get('public figure named, by number of mediums'); a = fig.add_subplot(gs[2, :])
hb(a, fg, 'Public figures named by the most mediums', 'Mediums with at least one mention; only people named by five or more are shown. A mention says nothing about what was said.', [col[G_[l]] for l, _ in fg])
a.legend(handles=[plt.Rectangle((0, 0), 1, 1, color=c) for c in col.values()], labels=list(col), loc='lower right', frameon=False, fontsize=9)
fig.suptitle('Political themes and named public figures in channeling texts and transcripts: exploratory, nothing registered', x=0.03, ha='left', fontsize=13, fontweight='bold', y=0.975)
fig.text(0.03, 0.952, 'Word lists and name patterns over %s questions and %s texts and videos. About 17 of 24 sampled political questions were on topic.' % (format(tot['questions read'], ','), format(tot['texts and videos read'], ',')), fontsize=9, color=G)
fig.text(0.03, 0.015, 'No measure in this study can tell whether a non-human source speaks; every measure describes the speech in these recordings and how the creators present it.', fontsize=8.5, color=G)
fig.savefig(os.path.join(H, 'political-plots-2026-12-08.png'), dpi=140, facecolor='white'); print('saved')
