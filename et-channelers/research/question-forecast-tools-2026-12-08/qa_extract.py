#!/usr/bin/env python3
"""Extract question and answer pairs from channeling transcripts of mixed layout.

Layouts handled, detected per file:
  inline    "Name: text" speaker labels at the start of lines
  ownline   a short speaker label on a line of its own, then the speech
  para      paragraphs with no labels (question paragraph, then answer paragraph)
  wrapped   hard-wrapped caption or podcast text with no speakers (rejoined first)
  single    one long line of speech-to-text with no speakers

Each question gets a type and each pair says how the answer was found:
  dialogue  the next turn by a different labelled speaker
  paragraph the paragraph after a paragraph that ends in a question
  self      the same speaker's words that follow the question (often rhetorical)
  adjacent  the sentences that follow in unlabelled speech (weakest)

Outputs two linked tables: questions.csv and answers.csv (joined on pair_id).
"""
import argparse, csv, hashlib, os, re, sys

VERSION = "2.3"
BOILER = re.compile(r"(?i)^(?:subscribe to\b.*|continue reading.*|← all transcripts|watch the original video|transcript|summary:?|"
                    r"please see translations into.*|posted by .*|labels?:.*|share this.*|read more.*|watch the episode here.*|"
                    r"click here.*|copyright .*|©.*|all rights reserved.*|email this.*|newer post.*|older post.*|home|"
                    r"\d+ comments?:?|no comments:?|love these quotes\??.*|make a donation.*|"
                    r"listen on (?:itunes|spotify|apple).*|follow (?:me|us) on .*|sign up (?:for|to) .*|join (?:my|our) (?:newsletter|mailing list).*)$")
INLINE = re.compile(r"^\s{0,3}(\(?[A-ZÀ-Ý][\w .'’&/()-]{0,38}\)?)\s*:\s+(\S.*)$")
NUMBERED = re.compile(r"^\s*\d{1,3}\.\d{1,3}\s*(Questioner|Ra)\b[:.]?\s*")
BARE = re.compile(r"^(Questioner|Ra)\s+(?=[A-Z\[“\"(])")
FUNCTION = set("i we you he she it they the a an in on at as when if and but or so to of for with from by this that these those there "
               "then now here what why how who where which yes no not is are was were be been do does did can will would all my our your "
               "his her its their one two three love light peace joy thank thanks blessings namaste amen dear beloved".split())
NOT_SPEAKER = re.compile(r"(?i)^(?:note|notes|ps|p\.s|update|source|link|links|tip|theme|themes|personal|collective|topics?|summary|"
                         r"http|https|www|chapter|part|session|date|time|example|warning|important|"
                         r"possible experiences|theme in a \d+ year|translation|transcript|ig|thank you to|subscribe to|"
                         r"the key moments in this episode are|group question)$")
CHANNELING = re.compile(r"(?i)^\(?\s*([A-Za-z][\w .'’/-]{0,30}?)\s+channell?ing\s*\)?$")
END = (".", "!", "?", "…", '"', "”", "’", ")", ":", ";", ",")
QSTART = r"(?:who|what|when|where|why|how|which|whose|is|are|was|were|do|does|did|can|could|would|will|should|shall|may|might|have|has|had|am|isn't|aren't|don't|doesn't|won't|wouldn't|couldn't)"
TAG = re.compile(r"(?i)^(?:and |so |but |or )?(?:right|ok(?:ay)?|yes|yeah|no|you know|you see|see|huh|really|correct|all ?right|"
                 r"is(?:n't| it not| not that)? (?:it|that)(?: so| right| true)?|does(?:n't)? it|do(?:n't)? you(?: think| agree| see)?|"
                 r"does that make sense|make sense|do you understand|understand|you understand|what|why|how|who|you know what i mean|"
                 r"know what i mean|are(?:n't)? you|can you|shall we|will you|would(?:n't)? you|ready)\W*$")
CONFIRM = re.compile(r"(?i)\b(?:is (?:that|this|it) (?:correct|right|so|true|accurate|the case)|am i (?:correct|right)|is that what you(?:'re| are) saying|"
                     r"would (?:that|this|it) be (?:correct|accurate|right|true)|do i understand|did i (?:hear|understand)|"
                     r"is this (?:statement )?correct|correct\?\s*$|right\?\s*$|is that right|are you saying|you(?:'re| are) saying)\b")
REQUEST = re.compile(r"(?i)(?:\b(?:can|could|would|will|may|might) (?:you|we|i)(?: please| kindly| perhaps| guys)? (?:tell|speak|talk|explain|comment|elaborate|"
                     r"share|give|describe|say|address|clarify|expand|go into|offer|help|ask|discuss|touch on|shed)\b|\bplease (?:tell|explain|comment|"
                     r"elaborate|speak|share|describe|clarify)\b|\bi(?: would|'d) like to (?:ask|know|hear)\b|\bmy question (?:is|was|would be)\b|"
                     r"\bi(?: was|'m| am) wondering\b|\bany (?:comment|thoughts|advice|guidance)\b|\bwhat (?:can|could) you (?:tell|say|share)\b)")
RHET = re.compile(r"(?i)^(?:and |so |but |now,? |well,? |you see,? )*(?:what if|why not|isn't (?:it|that|this)|aren't (?:you|we|they)|don't you|doesn't (?:it|that)|"
                  r"wouldn't (?:you|it|that)|couldn't (?:you|it)|how many (?:of you|times)|who (?:among|of) you|who (?:would|wouldn't|doesn't) |"
                  r"what do (?:i|we) mean|what does (?:this|that|it) (?:all )?mean|do you see|can you (?:see|feel|imagine|sense)|do you (?:feel|remember|recall|know) (?:the|that|how|what)|"
                  r"have you (?:ever|not|noticed)|are you (?:ready|willing|beginning|starting|feeling|getting|still)|is it (?:not|any wonder)|why (?:is this|is that|do we say|would you)|"
                  r"how (?:do you do|can you do|does one do) (?:this|that)|so what (?:does|do|is|are|can)|and what (?:is|are|does|do) )")
REPORTED = re.compile(r"(?i)\b(?:asks?|asked|wonders?|wants? to know|writes?|wrote|question (?:from|is from|comes from)|next question|first question|"
                      r"last question|another question|a question (?:about|on|from)|someone (?:asks?|asked)|viewer|listener|caller)\b[^?]{0,80}[:,-]")
PROCEDURAL = re.compile(r"(?i)\b(?:is there (?:another|a further|a final|any other|a follow-?up|any further) (?:query|question)|"
                        r"are there any (?:more|other|further|final) (?:queries|questions)|may we (?:ask|answer|speak|be of)|does that answer|"
                        r"any other questions|is there a(?:nother)? query|next question|are we ready|shall we (?:begin|start|continue)|"
                        r"can you hear me|is everybody (?:here|ready)|any (?:other )?final thoughts|ready to (?:go|begin)|"
                        r"may we (?:further )?(?:attempt|clarify)|how (?:can|may) (?:we|i) (?:be of service|help you|serve))\b")
TAG_FINAL = re.compile(r"(?i),?\s+(?:right|ok(?:ay)?|yes|no|yeah|correct|you know|you see|huh|is(?:n't| not)? (?:it|that)|does(?:n't)? (?:it|that)|"
                       r"do(?:n't)? (?:you|we|they)|did(?:n't)? (?:you|we|they|it)|are(?:n't)? (?:you|we|they)|was(?:n't)? it|would(?:n't)? (?:you|it)|"
                       r"would it not|is it not|do we|can(?:'t)? (?:you|we)|shall we|you know what i mean)\W*$")
WH = re.compile(r"(?i)\b(?:who|what|when|where|why|how|which|whose)\b")


def read_units(text):
    """Return (layout, [(speaker, text)])."""
    raw = [l.strip() for l in text.replace("\r", "").split("\n")]
    lines = [l for l in raw if l and not BOILER.match(l)]
    # numbered session turns such as "16.48 Questioner Who ...?" and bare "Ra I am Ra." become inline labels
    lines = [NUMBERED.sub(lambda m: m.group(1) + ": ", l) for l in lines]
    lines = [BARE.sub(lambda m: m.group(1) + ": ", l) for l in lines]
    lines = [re.sub(r"^(Questioner|Ra):$", r"\1", l.strip()) for l in lines]
    if not lines:
        return "empty", []
    if len(lines) <= 2 and sum(len(l) for l in lines) > 1500:
        return "single", [("", " ".join(lines))]
    # inline labels
    hits = [(i, INLINE.match(l)) for i, l in enumerate(lines)]
    labs = [m.group(1).strip() for _, m in hits if m and not NOT_SPEAKER.match(m.group(1).strip()) and len(m.group(1).split()) <= 4]
    counts = {}
    for s in labs:
        counts[s] = counts.get(s, 0) + 1
    speakers = {s for s, c in counts.items() if c >= 2}
    if len(speakers) >= 2 and sum(counts[s] for s in speakers) >= 4:
        units, cur = [], None
        for l in lines:
            m = INLINE.match(l)
            if m and m.group(1).strip() in speakers:
                if cur: units.append(cur)
                cur = [m.group(1).strip(), m.group(2)]
            elif cur:
                cur[1] += " " + l
            else:
                cur = ["", l]
        if cur: units.append(cur)
        return "inline", [(s.replace("'", "’"), t) for s, t in units]
    lens = sorted(len(l) for l in lines)
    ended = sum(1 for l in lines if l.endswith((".", "?", "!", '"', "”"))) / len(lines)
    chan_marks = any(CHANNELING.match(l) for l in lines)
    if not chan_marks and len(lines) > 80 and lens[len(lens) // 2] < 95 and ended < 0.55:
        return "wrapped", [("", " ".join(lines))]
    # labels on their own line
    def label_like(l):
        if CHANNELING.match(l):
            return True
        return (len(l) <= 40 and len(l.split()) <= 4 and not l.endswith(END) and l[:1].isupper()
                and l.lower() not in FUNCTION and l.split()[0].lower() not in FUNCTION)
    cand = {}
    for i, l in enumerate(lines[:-1]):
        if label_like(l) and len(lines[i + 1]) > 60 and not NOT_SPEAKER.match(l) and not re.search(r"\d{4}|\d+(st|nd|rd|th)\b", l):
            cand[l] = cand.get(l, 0) + 1
    own = {l for l, c in cand.items() if c >= 2 and not CHANNELING.match(l)}
    chan = any(CHANNELING.match(l) for l in lines)
    if len(own) >= 1 and (chan or len(own) >= 2 or sum(cand[l] for l in own) >= 4):
        units, cur = [], None
        for i, l in enumerate(lines):
            if CHANNELING.match(l):
                continue
            is_lab = l in own or (label_like(l) and i + 1 < len(lines) and len(lines[i + 1]) > 60 and (chan or l in own)
                                  and not NOT_SPEAKER.match(l) and len(l.split()) <= 3)
            if is_lab:
                if cur: units.append(cur)
                cur = [l, ""]
            elif cur:
                cur[1] = (cur[1] + " " + l).strip()
            else:
                cur = ["", l]
        if cur: units.append(cur)
        return "ownline", [(s.strip(" :").replace("'", "’"), t) for s, t in units if t]
    lines = [l for l in lines if not CHANNELING.match(l)]
    if len(lines) == 1:
        return "single", [("", lines[0])]
    return "para", [("", l) for l in lines]


def sentences(text):
    text = re.sub(r"\s+", " ", text).strip()
    parts = re.split(r"(?<=[.!?…])[\"”’)]*\s+(?=[\"“‘(\[]?[A-Z0-9])", text)
    return [p.strip() for p in parts if p.strip()]


def qtype(q, pair_type, prev):
    core = re.sub(r"[\"“”‘]", "", q.replace("’", "'")).strip()
    lead = re.match(r"^[^:?]{3,90}:\s+(?=\S)", core)                 # "Another question I have: Will ...?"
    if lead and len(core) - lead.end() > 12:
        core = core[lead.end():]
    n = len(core.split())
    if n > 60:
        return "runon"
    if PROCEDURAL.search(core):
        return "procedural"
    if CONFIRM.search(core) and n <= 8:
        return "confirmation"
    if n <= 3 or TAG.match(core):
        return "tag"
    if TAG_FINAL.search(core):
        return "tag_final"
    if CONFIRM.search(core):
        return "confirmation"
    if REQUEST.search(core) or REPORTED.search(prev[-160:] + " "):
        return "request" if REQUEST.search(core) else "reported"
    if pair_type in ("self", "adjacent") and RHET.match(core):
        return "rhetorical"
    if re.match(r"(?i)^(?:and |so |but |then |now,? |well,? )*" + QSTART + r"\b", core) and re.search(r"(?i)\bor\b", core) and not WH.match(core):
        return "choice"
    if WH.search(" ".join(core.split()[:4])):
        return "open"
    if re.match(r"(?i)^(?:and |so |but |then |now,? |well,? )*" + QSTART + r"\b", core):
        return "yes_no"
    return "open" if WH.search(core) else "declarative"


def is_question(s):
    return s.rstrip("\"”’) ").endswith("?") and len(s) < 700


def pairs_from(layout, units, max_answer_words):
    """Yield dicts for every question found."""
    for ui, (spk, text) in enumerate(units):
        sents = sentences(text)
        qi = [i for i, s in enumerate(sents) if is_question(s)]
        if not qi:
            continue
        nxt = units[ui + 1] if ui + 1 < len(units) else None
        for k, i in enumerate(qi):
            q = sents[i]
            last_block = all(j in qi for j in range(i, len(sents)))        # nothing but questions after it in this unit
            if layout in ("inline", "ownline") and last_block and nxt and nxt[0] != spk:
                ptype, ans, aspk = "dialogue", nxt[1], nxt[0]
            elif layout == "para" and last_block and nxt:
                ptype, ans, aspk = "paragraph", nxt[1], ""
            else:
                stop = qi[k + 1] if k + 1 < len(qi) else len(sents)
                ans = " ".join(sents[i + 1:stop])
                ptype, aspk = ("adjacent" if layout in ("single", "wrapped") else "self"), spk
            words = ans.split()
            yield {"speaker": spk, "question": q, "pair_type": ptype, "answer_speaker": aspk,
                   "answer": " ".join(words[:max_answer_words]), "answer_words": len(words),
                   "context": " ".join(sents[max(0, i - 1):i]), "unit": ui, "sent": i}


def run(root, out_dir, max_answer_words=250, files=None):
    os.makedirs(out_dir, exist_ok=True)
    qf = open(os.path.join(out_dir, "questions.csv"), "w", newline="", encoding="utf-8")
    af = open(os.path.join(out_dir, "answers.csv"), "w", newline="", encoding="utf-8")
    ff = open(os.path.join(out_dir, "files.csv"), "w", newline="", encoding="utf-8")
    qw = csv.writer(qf); aw = csv.writer(af); fw = csv.writer(ff)
    qw.writerow(["pair_id", "source", "kind", "file", "layout", "speaker", "question", "q_words", "q_type", "pair_type", "has_answer"])
    aw.writerow(["pair_id", "source", "kind", "file", "answer_speaker", "answer", "answer_words", "truncated"])
    fw.writerow(["source", "kind", "file", "layout", "words", "units", "speakers", "questions"])
    if files is None:
        files = sorted(os.path.join(r, n) for r, _, fs in os.walk(root) for n in fs if n.endswith(".txt"))
    n = 0
    for path in files:
        rel = os.path.relpath(path, root)
        parts = rel.split(os.sep)
        source, kind = parts[0], (parts[1] if len(parts) > 2 else "")
        text = open(path, encoding="utf-8", errors="ignore").read()
        layout, units = read_units(text)
        nq = 0
        for p in pairs_from(layout, units, max_answer_words):
            pid = hashlib.sha1(("%s|%d|%d" % (rel, p["unit"], p["sent"])).encode()).hexdigest()[:12]
            t = qtype(p["question"], p["pair_type"], p["context"])
            has = int(p["answer_words"] >= 5)
            qw.writerow([pid, source, kind, rel, layout, p["speaker"], p["question"], len(p["question"].split()), t, p["pair_type"], has])
            if has:
                aw.writerow([pid, source, kind, rel, p["answer_speaker"], p["answer"], p["answer_words"], int(p["answer_words"] > max_answer_words)])
            nq += 1
        fw.writerow([source, kind, rel, layout, len(text.split()), len(units), len({s for s, _ in units if s}), nq])
        n += nq
    for f in (qf, af, ff):
        f.close()
    return n


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--dir", required=True, help="root folder: <source>/<kind>/<file>.txt or <source>/<file>.txt")
    ap.add_argument("--outdir", required=True)
    ap.add_argument("--max-answer-words", type=int, default=250)
    a = ap.parse_args()
    print("questions:", run(a.dir, a.outdir, a.max_answer_words))
