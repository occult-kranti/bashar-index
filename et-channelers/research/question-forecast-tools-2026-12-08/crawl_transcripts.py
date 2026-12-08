#!/usr/bin/env python3
"""Collect written transcripts and channeled messages from creators' own websites.

Reads a site list (sites.json, one object per site: person_id, site_url, listing_method, listing_url, access, full_text),
lists each site's posts, fetches each post once, and saves the main text with the YouTube video ids the page embeds or links.

Conduct: obeys robots.txt, one request every few seconds per host, identifies itself, never retries a refusal,
skips sites marked paywall or login, and never re-fetches a page it already holds.

Usage:
  python3 crawl_transcripts.py --sites sites.json --out transcripts_from_sites --contact you@example.org --dry-run
  python3 crawl_transcripts.py --sites sites.json --out transcripts_from_sites --contact you@example.org --only some-person-id --limit 20
"""
import argparse, csv, hashlib, html, json, os, re, sys, time, urllib.parse, urllib.request, urllib.robotparser
from datetime import datetime, timezone
from xml.etree import ElementTree as ET

YT = re.compile(r"(?:youtube(?:-nocookie)?\.com/(?:embed/|watch\?(?:[^\"'\s>]*&)?v=|shorts/|live/|v/)|youtu\.be/)([A-Za-z0-9_-]{11})")
DROP = re.compile(r"(?is)<(script|style|noscript|svg|nav|header|footer|form|aside|iframe|button|select|figure)\b.*?</\1>")
BLOCK = re.compile(r"(?i)</?(?:p|div|br|li|ul|ol|h[1-6]|blockquote|tr|section|article)\b[^>]*>")
SKIP_URL = re.compile(r"(?i)/(?:tag|category|author|page|cart|shop|product|checkout|account|login|wp-content|feed|events?|contact|about|privacy|terms)(?:/|$)|\.(?:jpg|jpeg|png|gif|pdf|mp3|mp4|zip|css|js)(?:\?|$)")


class Client:
    def __init__(self, contact, delay):
        self.ua = "channeling-text-research/1.0 (academic text study; contact: %s)" % contact
        self.delay, self.last, self.robots = delay, {}, {}

    def allowed(self, url):
        host = urllib.parse.urlsplit(url).netloc
        if host not in self.robots:
            rp = urllib.robotparser.RobotFileParser()
            try:
                raw = self._get("https://%s/robots.txt" % host, check=False)
                rp.parse(raw.splitlines())
            except Exception:
                rp = None                                   # no robots file: nothing is disallowed
            self.robots[host] = rp
        rp = self.robots[host]
        return True if rp is None else rp.can_fetch(self.ua, url)

    def _get(self, url, check=True):
        host = urllib.parse.urlsplit(url).netloc
        if check and not self.allowed(url):
            raise PermissionError("robots.txt disallows " + url)
        wait = self.delay - (time.time() - self.last.get(host, 0))
        if wait > 0:
            time.sleep(wait)
        self.last[host] = time.time()
        req = urllib.request.Request(url, headers={"User-Agent": self.ua, "Accept": "text/html,application/xhtml+xml,application/xml,application/json;q=0.9,*/*;q=0.5"})
        with urllib.request.urlopen(req, timeout=40) as r:
            raw = r.read(8_000_000)
            enc = r.headers.get_content_charset() or "utf-8"
        return raw.decode(enc, errors="replace")

    get = _get


def main_text(page):
    """Main text of a post: the <article>, or the main/content block, or the densest run of paragraphs."""
    title = html.unescape(re.sub(r"\s+", " ", (re.search(r"(?is)<title[^>]*>(.*?)</title>", page) or [None, ""])[1])).strip()
    m = re.search(r'(?is)<meta[^>]+property=["\']article:published_time["\'][^>]+content=["\']([^"\']+)', page) or re.search(r'(?is)<time[^>]+datetime=["\']([^"\']+)', page)
    date = m.group(1)[:10] if m else ""
    body = DROP.sub(" ", page)
    for pat in (r"(?is)<article\b[^>]*>(.*)</article>", r"(?is)<main\b[^>]*>(.*)</main>",
                r'(?is)<div[^>]+class="[^"]*(?:entry-content|post-content|post-body|article-content|blog-item-content|sqs-block-content|body markup)[^"]*"[^>]*>(.*)</div>'):
        m = re.search(pat, body)
        if m and len(re.sub(r"<[^>]+>", "", m.group(1)).split()) >= 120:
            body = m.group(1)
            break
    paras = [html.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", p))).strip() for p in BLOCK.split(body)]
    paras = [p for p in paras if len(p.split()) >= 4 or p.endswith("?") or re.match(r"^[A-Z][\w .'’-]{0,30}:$", p)]
    return title, date, "\n\n".join(paras)


def list_wp_json(c, site, limit):
    base = site.get("listing_url") or site["site_url"].rstrip("/") + "/wp-json/wp/v2/posts?per_page=100"
    base = re.sub(r"[?&]page=\d+", "", base)
    out, page = [], 1
    while len(out) < limit:
        try:
            rows = json.loads(c.get(base + ("&" if "?" in base else "?") + "page=%d" % page))
        except Exception:
            break
        if not isinstance(rows, list) or not rows:
            break
        for r in rows:                                      # the API already carries the full post, so no second fetch is needed
            out.append(dict(url=r.get("link", ""), title=html.unescape(re.sub(r"<[^>]+>", "", r.get("title", {}).get("rendered", ""))), date=(r.get("date") or "")[:10],
                            html=r.get("content", {}).get("rendered", "")))
        page += 1
    return out[:limit]


def list_sitemap(c, site, limit, seen=None, depth=0):
    url = site.get("listing_url") or site["site_url"].rstrip("/") + "/sitemap.xml"
    seen = seen or set()
    if url in seen or depth > 2:
        return []
    seen.add(url)
    try:
        root = ET.fromstring(c.get(url).encode("utf-8"))
    except Exception:
        return []
    locs = [e.text.strip() for e in root.iter() if e.tag.endswith("loc") and e.text]
    out = []
    if root.tag.endswith("sitemapindex"):
        for l in locs:
            if re.search(r"(?i)post|blog|transcript|message|article|channel|session", l) or len(locs) <= 4:
                out += list_sitemap(c, dict(site, listing_url=l), limit - len(out), seen, depth + 1)
            if len(out) >= limit:
                break
        return out
    host = urllib.parse.urlsplit(site["site_url"]).netloc.replace("www.", "")
    return [dict(url=l) for l in locs if host in l and not SKIP_URL.search(urllib.parse.urlsplit(l).path) and urllib.parse.urlsplit(l).path.strip("/")][:limit]


def list_rss(c, site, limit):
    try:
        root = ET.fromstring(c.get(site.get("listing_url") or site["site_url"].rstrip("/") + "/feed").encode("utf-8"))
    except Exception:
        return []
    out = []
    for it in root.iter():
        if it.tag.split("}")[-1] not in ("item", "entry"):
            continue
        d = {ch.tag.split("}")[-1]: ch for ch in it}
        link = (d["link"].text or d["link"].get("href", "")) if "link" in d else ""
        body = next((d[k].text for k in ("encoded", "content") if k in d and d[k].text and len(d[k].text) > 800), "")
        out.append(dict(url=(link or "").strip(), title=(d["title"].text or "") if "title" in d else "", html=body or ""))
    return out[:limit]


def list_substack(c, site, limit):
    base, out, off = site["site_url"].rstrip("/"), [], 0
    while len(out) < limit:
        try:
            rows = json.loads(c.get("%s/api/v1/archive?sort=new&limit=50&offset=%d" % (base, off)))
        except Exception:
            break
        if not rows:
            break
        out += [dict(url=r.get("canonical_url", ""), title=r.get("title", ""), date=(r.get("post_date") or "")[:10]) for r in rows if r.get("audience") in (None, "everyone")]
        off += 50
    return out[:limit]


LISTERS = {"wp-json": list_wp_json, "sitemap": list_sitemap, "rss": list_rss, "substack": list_substack}


def run(args):
    sites = json.load(open(args.sites, encoding="utf-8"))
    c = Client(args.contact, args.delay)
    os.makedirs(args.out, exist_ok=True)
    man_path = os.path.join(args.out, "manifest.csv")
    done = {r["url"] for r in csv.DictReader(open(man_path, encoding="utf-8"))} if os.path.exists(man_path) else set()
    new_file = not os.path.exists(man_path) or os.path.getsize(man_path) == 0
    man = open(man_path, "a", newline="", encoding="utf-8")
    w = csv.writer(man)
    if new_file:
        w.writerow(["person_id", "url", "title", "date", "words", "youtube_ids", "sha256", "file", "fetched_at"])
    for s in sites:
        if not s.get("site_url") or (args.only and s["person_id"] not in args.only):
            continue
        if s.get("robots") == "disallows" and not args.include_disallowed:
            print("skip", s["person_id"], s["site_url"], "(robots.txt disallows crawlers; ask the owner first)")
            continue
        if args.usable and s.get("usable") not in args.usable:
            continue
        if s.get("access") in ("paywall", "login") or s.get("full_text") == "no":
            print("skip", s["person_id"], s["site_url"], "(%s, full text %s)" % (s.get("access"), s.get("full_text")))
            continue
        lister = LISTERS.get(s.get("listing_method"), list_sitemap)
        posts = lister(c, s, args.limit)
        if not posts and lister is not list_sitemap:
            posts = list_sitemap(c, dict(s, listing_url=""), args.limit)
        print(s["person_id"], s["site_url"], s.get("listing_method"), len(posts), "posts listed", flush=True)
        if args.dry_run:
            continue
        pdir = os.path.join(args.out, s["person_id"])
        os.makedirs(pdir, exist_ok=True)
        for p in posts:
            if not p.get("url") or p["url"] in done:
                continue
            try:
                page = p.get("html") or c.get(p["url"])
            except PermissionError as e:
                print("  ", e)
                continue
            except Exception as e:
                print("   failed once, not retried:", p["url"], type(e).__name__)
                continue
            title, date, text = main_text("<article>%s</article>" % page if p.get("html") else page)
            title, date = p.get("title") or title, p.get("date") or date
            if len(text.split()) < args.min_words:
                continue
            ids = sorted(set(YT.findall(page)))
            sha = hashlib.sha256(text.encode("utf-8")).hexdigest()
            name = hashlib.sha1(p["url"].encode()).hexdigest()[:16] + ".txt"
            with open(os.path.join(pdir, name), "w", encoding="utf-8") as fh:
                fh.write(title + "\n\n" + text + "\n")
            w.writerow([s["person_id"], p["url"], title, date, len(text.split()), " ".join(ids), sha, os.path.join(s["person_id"], name), datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")])
            man.flush()
            done.add(p["url"])


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--sites", required=True); ap.add_argument("--out", required=True)
    ap.add_argument("--contact", required=True, help="e-mail address put in the User-Agent so a site owner can reach you")
    ap.add_argument("--only", nargs="*", help="person ids to collect; default all")
    ap.add_argument("--limit", type=int, default=100000, help="most posts per site")
    ap.add_argument("--delay", type=float, default=4.0, help="seconds between requests to one host")
    ap.add_argument("--min-words", type=int, default=150)
    ap.add_argument("--usable", nargs="*", default=["yes"], help="which rows of the list to collect: yes, maybe (default: yes)")
    ap.add_argument("--include-disallowed", action="store_true", help="also try sites whose robots.txt was recorded as disallowing crawlers (robots.txt is still obeyed per URL)")
    ap.add_argument("--dry-run", action="store_true", help="list posts per site and fetch nothing else")
    run(ap.parse_args())
