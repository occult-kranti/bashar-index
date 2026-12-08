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

VERSION = "3.3"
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
                 r"does that make sense|make sense|do you understand|understand|you understand|you know what i mean|"
                 r"know what i mean|shall we|ready)\W*$")
CONFIRM = re.compile(r"(?i)\b(?:is (?:that|this|it) (?:correct|right|true|accurate|the case|so(?=\W*$))|am i (?:correct|right)|is that what you(?:'re| are) saying|"
                     r"would (?:that|this|it) be (?:correct|accurate|right|true)|do i understand|did i (?:hear|understand)|"
                     r"is this (?:statement )?correct|is that right|(?<!what )are you saying|is it true that|am i to understand|so (?:what )?you(?:'re| are) saying)\b")
REQUEST = re.compile(r"(?i)(?:\b(?:can|could|would|will|may|might) (?:you|we|i)(?: please| kindly| perhaps| guys)? (?:tell|speak|talk|explain|comment|elaborate|"
                     r"share|give|describe|say|address|clarify|expand|go into|offer|help|ask|discuss|touch on|shed)\b|\bplease (?:tell|explain|comment|"
                     r"elaborate|speak|share|describe|clarify)\b|\bi(?: would|'d) like to (?:ask|know|hear)\b|\bmy question (?:is|was|would be)\b|"
                     r"\bi(?: was|'m| am) wondering\b|\bany (?:comment|thoughts|advice|guidance)\b|\bwhat (?:can|could) you (?:tell|say|share)\b)")
RHET = re.compile(r"(?i)^(?:and |so |but |now,? |well,? |you see,? )*(?:what if|why not|isn't (?:it|that|this)|aren't (?:you|we|they)|don't you|doesn't (?:it|that)|"
                  r"wouldn't (?:you|it|that)|couldn't (?:you|it)|how many (?:of you|times)|who (?:among|of) you|who (?:would|wouldn't|doesn't) |"
                  r"what do (?:i|we) mean|what does (?:this|that|it) (?:all )?mean|do you see|can you (?:see|feel|imagine|sense)|do you (?:feel|remember|recall|know) (?:the|that|how|what)|"
                  r"have you (?:ever|not|noticed)|are you (?:ready|willing|beginning|starting|feeling|getting|still)|is it (?:not|any wonder)|why (?:is this|is that|do we say|would you)|"
                  r"how (?:do you do|can you do|does one do) (?:this|that))")
REPORTED = re.compile(r"(?i)\b(?:asks?|asked|wonders?|wants? to know|writes?|wrote|question (?:from|is from|comes from)|next question|first question|"
                      r"last question|another question|a question (?:about|on|from)|someone (?:asks?|asked)|viewer|listener|caller)\b[^?]{0,80}[:,-]")
PROCEDURAL = re.compile(r"(?i)\b(?:is there (?:another|a further|a final|any other|a follow-?up|any further) (?:query|question)|"
                        r"are there any (?:more|other|further|final) (?:queries|questions)|may we (?:ask|answer|speak|be of)|does that answer|"
                        r"any other questions|is there a(?:nother)? query|next question|are we ready|shall we (?:begin|start|continue)|"
                        r"can you hear me|does (?:this|that|it) make sense|is everybody (?:here|ready)|any (?:other )?final thoughts|ready to (?:go|begin)|"
                        r"may we (?:further )?(?:attempt|clarify)|how (?:can|may) (?:we|i) (?:be of service|help you|serve))\b")
TAG_FINAL = re.compile(r"(?i),?\s+(?:right|remember|ok(?:ay)?|yes|no|yeah|correct|you know|you see|huh|is(?:n't| not)? (?:it|that)|does(?:n't)? (?:it|that)|"
                       r"do(?:n't)? (?:you|we|they)|did(?:n't)? (?:you|we|they|it)|are(?:n't)? (?:you|we|they)|was(?:n't)? it|would(?:n't)? (?:you|it)|"
                       r"would it not|is it not|do we|can(?:'t)? (?:you|we)|shall we|you know what i mean)\W*$")
WH = re.compile(r"(?i)\b(?:who|what|when|where|why|how|which|whose)\b")


# ---------------------------------------------------------------- document level (v3)
FOOTER = re.compile(r"(?im)^(?:related posts|posted by|subscribe to:?|share this:?|translations?:?|read translation|translated by .*|"
                    r"tags?:.*|filed under.*|leave a (?:reply|comment).*|previous post.*|next post.*|you may also like.*|"
                    r"love these quotes\??.*|watch the (?:original )?video.*|more from .*)$")
NONSPEECH = re.compile(r"\[(?:music|applause|laughter|laughs|clears throat|silence|inaudible|noise|sighs|coughs)[^\]]*\]|\((?:music|applause|laughter)\)", re.I)
HALLUCINATED = re.compile(r"(?i)^(?:subtitles? by (?:the )?amara\.org.*|thanks? for watching[.!]*|thank you for watching[.!]*|"
                          r"please subscribe.*|transcribed by .*|www\.\S+)$")
SIGNON = re.compile(r"(?:\b|[“\"])(?:I am|I’m|I'm|We are|We’re|We're|This is)\s+(?:the\s+|those of\s+|those known as\s+|known to you as\s+|"
                    r"the ones? (?:known|called) as\s+|the one you (?:know|call) as\s+)?"
                    r"([A-ZÀ-Ý][\w’'/.-]*(?:\s+(?:of|the|and|[A-ZÀ-Ý0-9][\w’'/.-]*)){0,6})")
NOT_ENTITY = set("pleased happy here glad delighted honored honoured grateful very so now always with not also all one aware sure "
                 "going able ready excited back just in on at your a an and the that this what who you we they he she it there "
                 "currently today tonight still sorry afraid speaking coming talking sending love light source god creator "
                 "your host joined".split())
TITLE_ENTITY = re.compile(r"(?:∞|–|—|\|)\s*(?:channell?ing\s+)?(The\s+)?([A-ZÀ-Ý0-9][\w’'/.: -]{2,60}?)\s*(?:,\s*channell?ed by.*|–.*)?$")
TITLE_LEAD = re.compile(r"^Channell?ing\s+([A-ZÀ-Ý][\w’' .-]{2,40}?)\s*[–—-]")
THROUGH = re.compile(r"(?:^|--|[:–—|]\s*)(?:The\s+)?([A-ZÀ-Ý][\w’' ]{2,40}?)\s+through\s+[A-ZÀ-Ý][\w.’' -]{2,30}$")
SIGNOFF_LOWER = re.compile(r"We are (?:the )?([a-z][a-z-]+(?: [a-z-]+){1,7})\.\s*$")
OPENING = re.compile(r"\b(?:The\s+)?((?:[A-ZÀ-Ý][\w’'/-]+\s+){0,3}[A-ZÀ-Ý][\w’'/-]+)")
FAMILIES = [
 ("Arcturian", r"arcturi"), ("Pleiadian", r"pleiad|pleid|pleyad|plejar|tayget|swaruu|\bmari\b|yazhi|an[ée]eka|laarkmaa"), ("Sirian", r"\bsiri(?:an|us)"),
 ("Andromedan", r"andromed"), ("Lyran", r"\blyra"), ("Orion", r"\borion"), ("Essassani", r"sassani|bashar"),
 ("Federation or council", r"(?<!con)federation|ashtar|galactic council|council of (?:light|nine|twelve)"),
 ("Confederation (Law of One)", r"\bra\b|q[’']uo|hatonn|latwii|laitos|l/?leema|oxal|confederation|yadda|nona|monka|amira"),
 ("Hybrid", r"hybrid|yahyel|ashanti"), ("Angelic", r"archangel|\bangels?\b|\bangelic|\bgabriel$|\bmichael$|metatron|\braphael$|\buriel\b"),
 ("Ascended master", r"ascended master|st\.? germain|saint germain|thymus|kuthumi|el morya|quan yin|sananda|yeshua|\bjesus\b|mother mary|mary magdalene"),
 ("Creator or source", r"\bcreators?\b|source|elohim|\bgod\b"), ("Earth or nature", r"gaia|\bfae\b|faer|ophelia|dragon|elemental|lemuri|\batlant(?:is|ean)|agarth|\btelos\b"),
]


def trim(text):
    """Cut site footers, strip non-speech tags and known speech-to-text artefacts."""
    m = FOOTER.search(text, max(0, int(len(text) * 0.5)))
    if m:
        text = text[:m.start()]
    text = NONSPEECH.sub(" ", text)
    return "\n".join(l for l in text.split("\n") if not HALLUCINATED.match(l.strip()))


def clean_entity(e):
    e = re.sub(r"\s+", " ", e).strip(" .,:;–—-“”\"'")
    e = re.sub(r"(?i)^(?:(?:and|so|now|well|okay|ok|again|yes|hello|hi),?\s+)*(?:here(?:'s|’s| is| we have)|this is|it(?:'s|’s| is)|we have)\s+", "", e)   # "Now, here's X" -> "X"
    e = re.sub(r"\s+(?:and|of|the)$", "", e)
    w = e.split()
    if w and (re.match(r"(?i)^(?:are|is|was|were|am|be|been|not|of|in|on|to|at|a|an|here|there|going|very|so|all|also|just|oh|take|thank|thanks|please|let)$", w[0])
              or re.search(r"(?i)\b(?:i(?:'m|’m| am)|and i|you(?:'re|’re| are)|thank you)\b", e)):
        return ""                                         # a clause, not a name: "are not of God", "Sarah and I'm"
    if not w or w[0].lower() in NOT_ENTITY or len(e) < 3 or len(e) > 60:
        return ""
    if re.fullmatch(r"(?i)(?:(?:january|february|march|april|may|june|july|august|september|october|november|december|jan|feb|mar|apr|jun|jul|aug|sept?|oct|nov|dec)\.?|\d{1,4}(?:st|nd|rd|th)?|part|session|episode|vol(?:ume)?|[,./-]|\s)+", e):
        return ""
    return re.sub(r"^(?:9D|9th Dimensional|The)\s+", "", e)


def family(entity):
    low = entity.lower()
    for name, pat in FAMILIES:
        if re.search(pat, low):
            return name
    return "Other or unknown" if entity else ""


def doc_meta(text):
    """Title, the entity the text itself says is speaking, how that was found, and its family."""
    lines = [l.strip() for l in text.split("\n") if l.strip() and not BOILER.match(l.strip())]
    title = lines[0] if lines else ""
    ent, how = "", ""
    for l in lines[:3]:                                   # 1. the title line names the source
        if re.match(r"^(?:Mon|Tues|Wednes|Thurs|Fri|Satur|Sun)day,|^\d", l):
            continue
        m = TITLE_LEAD.search(l) or THROUGH.search(l) or (TITLE_ENTITY.search(l) if re.search(r"[∞–—|]", l) else None)
        if m:
            ent, how = clean_entity(m.group(m.lastindex)), "title"
            if ent:
                break
    if not ent:                                           # 2. a label line straight after a channeling marker
        for i, l in enumerate(lines[:6]):
            if CHANNELING.match(l) and i + 1 < len(lines) and len(lines[i + 1].split()) <= 3:
                ent, how = clean_entity(lines[i + 1]), "marker"
                break
    body = " ".join(lines)
    if not ent:                                           # 3. a short byline, or the first speaker label, that names a known family
        for l in lines[:8]:
            m = INLINE.match(l)
            cand = m.group(1) if m else (l if len(l.split()) <= 5 else "")
            if cand and family(cand) not in ("", "Other or unknown"):
                ent, how = clean_entity(cand) or cand.strip(), ("speaker label" if m else "byline")
                break
    if not ent:                                           # 4. a sign-on at the start, or a collective sign-off at the end
        for m in SIGNON.finditer(body[:500]):
            e = clean_entity(m.group(1).split(". ")[0])
            if e and len(e.split()) <= 6:
                ent, how = e, "sign-on"
                break
        if not ent:
            tail = body[-300:]
            m = re.search(r"We are (?:the |those of )?([A-ZÀ-Ý][\w’'/-]*(?:\s+(?:of|the|[A-ZÀ-Ý0-9][\w’'/-]*)){0,6})[.!”\"]*\s*$", tail) or SIGNOFF_LOWER.search(tail)
            if m:
                ent, how = clean_entity(m.group(1)[:1].upper() + m.group(1)[1:]), "sign-off"
    if not ent:                                           # 5. a known family named in the opening words
        for m in OPENING.finditer(body[:300]):
            if family(m.group(1)) not in ("", "Other or unknown"):
                ent, how = clean_entity(m.group(1)), "opening"
                break
    return {"title": title[:160], "entity": ent, "entity_from": how, "family": family(ent)}


DEIXIS = re.compile(r"(?i)\b(?:your (?:planet|world|society|societies|species|civili[sz]ation|present (?:year|day|time)|reality|"
                    r"earth|governments?|scientists?|language|time ?(?:frame|line)|collective|physical (?:reality|body)|"
                    r"upcoming|terms|calendar|planetary)|you (?:humans|call|would call|term)|upon your|as you (?:say|call it|count))\b")
MEDITATE = re.compile(r"(?i)\b(?:breathe|inhale|exhale|close your eyes|relax|visuali[sz]e|imagine|bring to mind|allow (?:the|your|this)|"
                      r"let(?:'s| us) (?:send|thank|invite|call|bring)|feel the (?:light|energy)|ground(?:ing)? your)\b")
PROMO = re.compile(r"(?i)\b(?:subscribe|membership|sign up|my website|link (?:in|below)|patreon|workshop|course|book a|discount|"
                   r"head on over|like this video|join (?:us|me) (?:for|on|at)|tickets?|livestream event)\b")
BACKCH = re.compile(r"(?:^|(?<=[.!?])\s)(?:Yeah|Yes|Right|Okay|Mm-?hmm|Uh-?huh|Exactly|Wow|Sure|Totally)[.!]")
ANSWER_ONSET = re.compile(r"(?i)^(?:yes|no|well|it is|it's|that is|that's|we would|we will|i would|in a sense|not exactly|not quite|"
                          r"absolutely|of course|indeed|correct|sure|okay|so,? (?:the|what|it)|the answer|to answer|great question|good question)\b")


def speech_kind(text):
    """Rule-based kind of a spoken recording, with the rates that decided it (per 1,000 words)."""
    w = max(1, len(text.split())); k = 1000.0 / w
    r = {"deixis": round(len(DEIXIS.findall(text)) * k, 2), "meditation": round(len(MEDITATE.findall(text)) * k, 2),
         "promo": round(len(PROMO.findall(text)) * k, 2), "backchannel": round(len(BACKCH.findall(text)) * k, 2),
         "questions": round(text.count("?") * k, 2), "words": w}
    sign = bool(doc_meta(text)["entity_from"] in ("sign-on", "sign-off"))
    if w < 260 and r["promo"] >= 4:
        kind = "promo or trailer"
    elif r["meditation"] >= 6 and r["questions"] < 2:
        kind = "guided meditation"
    elif r["deixis"] >= 1.5 or (sign and r["deixis"] >= 0.8):
        kind = "entity-voice channeling"
    elif r["backchannel"] >= 2.5 or r["questions"] >= 9:
        kind = "conversation or interview"
    else:
        kind = "own-voice talk"
    r["kind"] = kind
    return r


def read_units(text, speech=False):
    """Return (layout, [(speaker, text)])."""
    text = trim(text)
    raw = [l.strip() for l in text.replace("\r", "").split("\n")]
    lines = [l for l in raw if l and not BOILER.match(l)]
    # numbered session turns such as "16.48 Questioner Who ...?" and bare "Ra I am Ra." become inline labels
    lines = [NUMBERED.sub(lambda m: m.group(1) + ": ", l) for l in lines]
    lines = [BARE.sub(lambda m: m.group(1) + ": ", l) for l in lines]
    lines = [re.sub(r"^(Questioner|Ra):$", r"\1", l.strip()) for l in lines]
    if not lines:
        return "empty", []
    if speech:                                            # recogniser segments: one stream; ">>" marks a new speaker in captions
        joined = " ".join(lines)
        if joined.count(">>") >= 3:
            return "caption-turns", [("", t.strip()) for t in joined.split(">>") if t.strip()]
        return "single", [("", joined.replace(">>", " "))]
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


# ---- where the opening talk ends and the questions start (added in 3.3) ----
TRANSITION = re.compile(r"(?i)\b(?:(?:is|are) there (?:a|any|another|any further|further) (?:quer(?:y|ies)|questions?)\b|"
                        r"(?:ask|asking) if (?:there (?:are|is|may be|might be)|we (?:may|might)) (?:any |a |further |speak to )?(?:any |another )?(?:quer(?:y|ies)|questions?)|"
                        r"(?:begin|start) with (?:a|the|your|any|the first|your first) (?:quer(?:y|ies)|questions?)\b|"
                        r"open(?:ing)? (?:up )?(?:the floor |it up |this up |this meeting |this session |the meeting |this circle )?(?:to|for) (?:your |any |the |some )?(?:quer(?:y|ies)|questions?)\b|"
                        r"(?:take|taking|go to|move (?:on )?to|proceed (?:to|with)|ready for|invite) (?:your |the |some |any |a few )(?:first )?(?:questions?|quer(?:y|ies))\b|"
                        r"(?:the |our |your |a )?first (?:question|query|questioner)\b|"
                        r"questions? (?:and|&) answers?\b|\bq ?& ?a\b|"
                        r"how (?:may|can|might) (?:i|we) (?:be of (?:service|assistance)|serve|assist)\b|"
                        r"(?:do you|does anyone|does anybody|who) ha(?:ve|s) (?:a|any|the first|some) (?:questions?|quer(?:y|ies))\b|"
                        r"what (?:is|would be|are) your (?:first )?questions?\b|you may (?:begin|proceed|ask)\b|"
                        r"what would you (?:like|wish) to (?:talk|speak|ask|know|discuss) about)")
ASKED = re.compile(r"(?i)(?:\bmy (?:first |next |second |last |other )?question\b|\bi(?: was|'m|’m| am) wondering\b|\bi(?:'d|’d| would) like to (?:ask|know)\b|"
                   r"\bi (?:wanted|want) to (?:ask|know)\b|^(?:and |so |okay,? |yes,? |well,? |um,? )*(?:can|could|would|will) you (?:please |perhaps |kindly |maybe )?"
                   r"(?:tell|speak|talk|explain|comment|elaborate|say|share|give|describe|clarify|help|expand|address)\b|\bthank you (?:so much )?for (?:taking|answering|being)\b)")
REPLY_ONSET = re.compile(r"(?i)^(?:(?:i am|we are) [\w’' ]{2,24},? and (?:i |we )?(?:am|are|believe|feel)\b.{0,40}\b(?:query|question)|"
                         r"(?:thank you|we thank you|i thank you) for (?:your|the|that|this) (?:query|question))")


def structure(layout, units):
    """For a transcript with speaker labels: the word position of the first turn by a second speaker (a listener),
    the words said before it, and the shape of the transcript."""
    words = [len(t.split()) for _, t in units]; total = sum(words) or 1
    by = {}
    for (s, _), w in zip(units, words):
        by[s] = by.get(s, 0) + w
    main = max(by, key=by.get) if by else ""
    off, at, first_reply, others = 0, -1, 0, 0
    for i, ((s, t), w) in enumerate(zip(units, words)):
        if s and s != main and w <= 200:                       # a listener's turn: short, and not the main voice
            if "?" in t:
                others += 1
            if at < 0 and ("?" in t or w >= 8):
                at = off
                first_reply = next((words[j] for j in range(i + 1, len(units)) if units[j][0] == main), 0)
        off += w
    opening = max(at, 0)
    if others < 2:
        kind = "no questions from others"
    elif opening >= 150:
        kind = "monologue, then questions"
    elif first_reply >= 500:
        kind = "question first, long reply, then questions"
    else:
        kind = "questions throughout"
    return {"main": main, "words": total, "transition_at": at, "transition_share": round(opening / total, 3), "opening_words": opening,
            "first_reply_words": first_reply, "other_questions": others, "structure": kind}


def find_transition(text, skip=40):
    """Without speaker labels: the word position where questions from a listener seem to start, or -1.
    A mark is an invitation to ask, a question worded the way a listener asks, or a question whose next sentence
    opens like a reply. One mark alone is not enough: a second one has to follow within 600 words."""
    sents = sentences(text); off = 0; marks = []
    for i, s in enumerate(sents):
        n = len(s.split()); isq = s.rstrip("\"”’) ").endswith("?"); kind = ""
        if TRANSITION.search(s):
            kind = "announcement"
        elif isq and ASKED.search(s) and s[:1] not in "“\"‘'":
            kind = "listener wording"
        elif isq and i + 1 < len(sents) and (ANSWER_ONSET.match(sents[i + 1]) or REPLY_ONSET.match(sents[i + 1])):
            kind = "answered question"
        if kind and off >= skip:
            marks.append((off, kind, off + n))
        off += n
    for j, (o, k, e) in enumerate(marks):
        nxt = [m for m in marks[j + 1:] if m[0] - o <= 600]
        if nxt:
            return {"at": e if k == "announcement" else o, "from": k}
    return {"at": -1, "from": ""}


def sentences(text):
    text = re.sub(r"\s+", " ", text).strip()
    parts = re.split(r"(?<=[.!?…])[\"”’)]*\s+(?=[\"“‘(\[]?[A-Z0-9])", text)
    return [p.strip() for p in parts if p.strip()]


CONJ = r"(?:(?:and|so|but|then|now|well|ok|okay|alright|all right|or|also|again|like|um|uh)[, ]+)*"
PREP = r"(?:(?:in|at|to|for|from|with|on|by|of|about|under|through) )?"
WH_START = re.compile(r"(?i)^" + CONJ + PREP + r"(?:who|whom|what|when|where|why|how|which|whose)\b")
AUX_START = re.compile(r"(?i)^" + CONJ + r"(?:is|are|was|were|do|does|did|can|could|would|will|should|shall|may|might|have|has|had|am|isn't|aren't|don't|doesn't|"
                       r"won't|wouldn't|couldn't|didn't|wasn't|weren't|can't|haven't|hasn't)\b")
LEADIN = re.compile(r"(?i)^.{0,140}?\b(?:(?P<ask>question (?:is|was|would be)|wondering(?: was| is)?|the question|wonder)[,:]?\s+|"
                    r"(?P<said>i said|i asked|(?:he|she|they|you|we|people|someone) (?:said|asked|say|ask)|asking|ask(?:ed)?(?: (?:you|them|him|her|myself|yourself))?)[,:]\s+(?:well,? )?)(?=\S)")
EITHER_OR = re.compile(r"(?i)(?:,\s*or\b|\bor (?:is|are|was|were|do|does|did|will|would|can|could|should|have|has|had|not|just|rather|maybe|perhaps|all of|both|"
                       r"something|what|how|if|whether|they|you|we|he|she|it|that|this|i)\b|\bor\W*$)")
WORD_TAG = re.compile(r"(?i)\s(?:right|remember|ok(?:ay)?|yes|no|yeah|correct|you know|you see|huh)\W*$")
SPEAKER_LEAK = re.compile(r"^(?:Questioner|Question|Q|Interviewer|Host)[:.]?\s+(?=[A-Z])")


def qtype(q, pair_type, prev):
    core = re.sub(r"[\"“”‘]", "", q.replace("’", "'")).strip()
    core = SPEAKER_LEAK.sub("", core)
    lead = re.match(r"^[^:?]{3,90}:\s+(?=\S)", core)                 # "Another question I have: Will ...?"
    if lead and len(core) - lead.end() > 12:
        core = core[lead.end():]
    n = len(core.split())
    if n > 60 and (len(re.findall(r"[,;:.—]", core)) < n / 22 or re.search(r"[a-z]\.+ [a-z]", core)):   # speech-to-text run-on
        return "runon"
    if PROCEDURAL.search(core):
        return "procedural"
    if CONFIRM.search(core) and n <= 8:
        return "confirmation"
    if TAG.match(core):
        return "tag"
    if n <= 3:
        return "short"
    if re.search(r"(?i)\bwhat the (?:heck|hell|fuck)\W*$|\byou know what\W*$|\bguess what\W*$", core):
        return "tag"                                                 # exclamation or filler, not a question
    m = TAG_FINAL.search(core)
    if m and n <= 7 and "," not in core and (WH_START.match(core) or AUX_START.match(core)):
        m = None                                                     # "What problem is that?" is a question, not a statement plus tag
    if m and not ((AUX_START.match(core) or WH_START.match(core)) and WORD_TAG.search(core) and "," not in core[max(0, m.start() - 1):m.start() + 2]):
        return "tag_final"
    if CONFIRM.search(core):
        return "confirmation"
    li = LEADIN.match(core)                                          # "my question is, have we met?" -> judge the embedded question
    if li and len(core) - li.end() > 10 and (WH_START.match(core[li.end():]) or AUX_START.match(core[li.end():])):
        inner = core[li.end():]
    else:
        parts = re.split(r",\s+", core)                              # "So then, in this journey, what is this?" -> last clause that starts a question
        inner = next((", ".join(parts[i:]) for i in range(len(parts) - 1, 0, -1)
                      if len(parts[i].split()) >= 3 and (WH_START.match(parts[i]) or AUX_START.match(parts[i]))), core)
        if WH_START.match(core) or AUX_START.match(core):
            inner = core
        li = None
    if REQUEST.search(inner) and not (li and inner is not core):
        return "request"
    if REPORTED.search(prev[-160:] + " ") or (li and li.group("said")):
        return "reported"
    if REQUEST.search(inner):
        return "request"
    if pair_type in ("self", "adjacent") and RHET.match(inner):
        return "rhetorical"
    if AUX_START.match(inner):
        return "choice" if EITHER_OR.search(re.sub(r"(?i)\bwhether or not\b|\bor (?:not|so|something)\W*$", " ", inner)) else "yes_no"
    if WH_START.match(inner):
        return "open"
    return "declarative"


def is_question(s):
    return s.rstrip("\"”’) ").endswith("?") and len(s) < 700


def pairs_from(layout, units, max_answer_words):
    """Yield dicts for every question found."""
    start = 0
    for ui, (spk, text) in enumerate(units):
        sents = sentences(text)
        ustart = start; start += len(text.split())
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
                if ptype == "adjacent" and ANSWER_ONSET.match(ans):
                    ptype = "adjacent_marked"
            if layout == "caption-turns" and last_block and nxt:
                ptype, ans, aspk = "dialogue", nxt[1], ""
            words = ans.split()
            yield {"speaker": spk, "question": q, "pair_type": ptype, "answer_speaker": aspk,
                   "answer": " ".join(words[:max_answer_words]), "answer_words": len(words),
                   "context": " ".join(sents[max(0, i - 1):i]), "unit": ui, "sent": i,
                   "word_at": ustart + sum(len(x.split()) for x in sents[:i])}


def run(root, out_dir, max_answer_words=250, files=None, speech_all=False):
    os.makedirs(out_dir, exist_ok=True)
    qf = open(os.path.join(out_dir, "questions.csv"), "w", newline="", encoding="utf-8")
    af = open(os.path.join(out_dir, "answers.csv"), "w", newline="", encoding="utf-8")
    ff = open(os.path.join(out_dir, "files.csv"), "w", newline="", encoding="utf-8")
    qw = csv.writer(qf); aw = csv.writer(af); fw = csv.writer(ff)
    qw.writerow(["pair_id", "source", "kind", "file", "layout", "speaker", "question", "q_words", "q_type", "pair_type", "has_answer", "word_at", "segment"])
    aw.writerow(["pair_id", "source", "kind", "file", "answer_speaker", "answer", "answer_words", "truncated"])
    fw.writerow(["source", "kind", "file", "layout", "words", "units", "speakers", "questions", "title", "entity", "entity_from", "family",
                 "speech_kind", "deixis", "meditation", "promo", "backchannel", "structure", "opening_words", "transition_at", "transition_from"])
    if files is None:
        files = sorted(os.path.join(r, n) for r, _, fs in os.walk(root) for n in fs if n.endswith(".txt"))
    n = 0
    for path in files:
        rel = os.path.relpath(path, root)
        parts = rel.split(os.sep)
        source, kind = parts[0], (parts[1] if len(parts) > 2 else "")
        text = open(path, encoding="utf-8", errors="ignore").read()
        speech = kind == "made-here" or speech_all
        layout, units = read_units(text, speech)
        body = trim(text)
        meta = doc_meta(body); sk = speech_kind(body) if speech or layout in ("single", "wrapped") else {}
        nq = 0
        if layout in ("inline", "ownline"):                   # speaker labels say where a listener first speaks
            stc = structure(layout, units); t_at, t_from, shape = stc["transition_at"], ("speaker labels" if stc["transition_at"] >= 0 else ""), stc["structure"]
        else:                                                 # no labels: patterns only (checked against labelled transcripts in the README)
            g = find_transition(" ".join(t for _, t in units)); t_at, t_from = g["at"], g["from"]
            shape = "no start of questions found" if t_at < 0 else ("opening talk, then questions (by pattern)" if t_at >= 150 else "questions from the start (by pattern)")
        for p in pairs_from(layout, units, max_answer_words):
            pid = hashlib.sha1(("%s|%d|%d" % (rel, p["unit"], p["sent"])).encode()).hexdigest()[:12]
            t = qtype(p["question"], p["pair_type"], p["context"])
            has = int(p["answer_words"] >= 5)
            qw.writerow([pid, source, kind, rel, layout, p["speaker"], p["question"], len(p["question"].split()), t, p["pair_type"], has,
                         p["word_at"], ("" if t_at < 0 else "opening" if p["word_at"] < t_at else "exchange")])
            if has:
                aw.writerow([pid, source, kind, rel, p["answer_speaker"], p["answer"], p["answer_words"], int(p["answer_words"] > max_answer_words)])
            nq += 1
        fw.writerow([source, kind, rel, layout, len(text.split()), len(units), len({s for s, _ in units if s}), nq,
                     meta["title"], meta["entity"], meta["entity_from"], meta["family"], sk.get("kind", ""), sk.get("deixis", ""),
                     sk.get("meditation", ""), sk.get("promo", ""), sk.get("backchannel", ""), shape, max(t_at, 0), t_at, t_from])
        n += nq
    for f in (qf, af, ff):
        f.close()
    return n


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--dir", required=True, help="root folder: <source>/<kind>/<file>.txt or <source>/<file>.txt")
    ap.add_argument("--outdir", required=True)
    ap.add_argument("--max-answer-words", type=int, default=250)
    ap.add_argument("--speech", action="store_true", help="every file is speech-to-text or captions (segment lines are joined)")
    a = ap.parse_args()
    print("questions:", run(a.dir, a.outdir, a.max_answer_words, speech_all=a.speech))
