"""Shared text preparation for topic clustering: language flag and name masking."""
import re, collections
NONEN = {'de': set('und ist das nicht wir ich der die wie oder was sie es ein eine zu mit auf für den dem sind auch wenn dass kann'.split()),
         'es': set('que de la el los las es por para una como qué en se lo del con su al más pero sus le ya o este sí porque esta entre cuando muy sin sobre también me hasta hay donde quien desde todo nos'.split()),
         'pt': set('que não uma você para com é os as do da em um no na se por mais como mas foi ao ele das tem à seu sua ou ser quando muito há nos já está eu também só pelo pela até isso ela entre era depois sem mesmo'.split()),
         'fr': set('est les des que vous nous pas une le la et à en un pour dans ce qui ne sur se au plus par je avec tout faire son mais comme ou si leur y dire elle'.split())}
EN = set('the of and to in is that it you for are with as this be on have not what do we can they will from or by an at your which their there how if about so when would who'.split())
def lang(q):
    w = re.findall(r"[a-zà-ÿ']+", q.lower())
    if len(w) < 4: return 'en'
    en = sum(t in EN for t in w)
    best = max((sum(t in s for t in w), k) for k, s in NONEN.items())
    return best[1] if best[0] >= 3 and best[0] > en * 1.5 and best[0] / len(w) >= 0.25 else 'en'
KEEP = set('earth god jesus christ atlantis lemuria mars venus moon sun jupiter saturn sirius orion egypt america china russia bible christmas internet english spanish covid christian buddha buddhist catholic jewish islam muslim hindu american european africa asia europe india israel japan germany france england california trump biden putin ukraine pentagon nasa cia ufo ufos antarctica amazon bermuda giza stonehenge mayan maya sumerian annunaki anunnaki nibiru akashic kundalini reiki tarot zodiac mercury neptune uranus pluto andromeda milky galactic federation creator source'.split())
def name_masker(questions, extra_names=()):
    """Mask capitalised mid-sentence words that are rarely written in lower case (personal names, rare places)."""
    cap, low = collections.Counter(), collections.Counter()
    for q in questions:
        toks = re.findall(r"[A-Za-zÀ-ÿ][A-Za-zÀ-ÿ'’-]*", q)
        for i, t in enumerate(toks):
            if i and re.match(r"^[A-Z][a-zà-ÿ]{2,}$", t): cap[t.lower()] += 1
            elif t.islower(): low[t] += 1
    names = {w for w, c in cap.items() if c >= 2 and low[w] < 0.2 * c and w not in KEEP} | {n.lower() for n in extra_names if len(n) > 2}
    pat = re.compile(r"\b([A-Z][a-zà-ÿ]{2,})(?:[’']s)?\b")
    def mask(q):
        return pat.sub(lambda m: ' ' if m.group(1).lower() in names else m.group(0), q)
    return mask, names
