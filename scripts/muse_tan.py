#!/usr/bin/env python3
"""muse-tan: read a public X post without login, API key, or browser.

Three read-only layers, tried in order:
  1. FxTwitter  https://api.fxtwitter.com/status/<id>
  2. vxTwitter  https://api.vxtwitter.com/status/<id>
  3. oEmbed     https://publish.twitter.com/oembed?url=<status url>

Usage: muse_tan.py <status-url | post-id> [--json]
Exit codes: 0 ok, 2 bad target, 3 unavailable on all layers.
"""
import json, re, sys, urllib.request, urllib.error, html

UA = {"User-Agent": "muse-tan/1.0 (+https://github.com)"}
STATUS = re.compile(r"(?:x|twitter)\.com/([^/]+)/status(?:es)?/(\d+)")


def fetch(url):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=20) as r:
        return json.loads(r.read().decode("utf-8", "replace"))


def from_fx(pid):
    d = fetch(f"https://api.fxtwitter.com/status/{pid}")
    t = d.get("tweet") or {}
    if not t.get("text"):
        raise ValueError("empty")
    a = t.get("author") or {}
    return {"source": "fxtwitter", "id": t.get("id", pid),
            "author": a.get("screen_name"), "name": a.get("name"),
            "text": t["text"], "likes": t.get("likes"),
            "retweets": t.get("retweets"), "replies": t.get("replies"),
            "created_at": t.get("created_at"), "url": t.get("url"),
            "media": [m.get("url") for m in (t.get("media") or {}).get("all", []) if m.get("url")]}


def from_vx(pid):
    d = fetch(f"https://api.vxtwitter.com/status/{pid}")
    if not d.get("text"):
        raise ValueError("empty")
    return {"source": "vxtwitter", "id": str(d.get("tweetID", pid)),
            "author": d.get("user_screen_name"), "name": d.get("user_name"),
            "text": d["text"], "likes": d.get("likes"),
            "retweets": d.get("retweets"), "replies": d.get("replies"),
            "created_at": d.get("date"), "url": d.get("tweetURL"),
            "media": d.get("mediaURLs") or []}


def from_oembed(user, pid):
    url = f"https://x.com/{user or 'i'}/status/{pid}"
    d = fetch("https://publish.twitter.com/oembed?url=" + urllib.request.quote(url, safe=""))
    text = html.unescape(re.sub(r"<[^>]+>", " ", d.get("html", "")))
    text = re.sub(r"\s+", " ", text).strip()
    if not text:
        raise ValueError("empty")
    return {"source": "oembed", "id": pid, "author": d.get("author_name"),
            "name": d.get("author_name"), "text": text, "likes": None,
            "retweets": None, "replies": None, "created_at": None,
            "url": url, "media": []}


def main():
    args = [a for a in sys.argv[1:] if a != "--json"]
    if not args:
        print(__doc__); return 2
    target = args[0]
    m = STATUS.search(target)
    if m:
        user, pid = m.group(1), m.group(2)
    elif re.fullmatch(r"\d{5,25}", target.strip()):
        user, pid = None, target.strip()
    else:
        print(f"bad target: {target}", file=sys.stderr); return 2
    errors = []
    for name, fn in (("fxtwitter", lambda: from_fx(pid)),
                     ("vxtwitter", lambda: from_vx(pid)),
                     ("oembed", lambda: from_oembed(user, pid))):
        try:
            post = fn(); break
        except Exception as e:
            errors.append(f"{name}: {e}")
    else:
        print("unavailable on all layers: " + "; ".join(errors), file=sys.stderr)
        return 3
    if "--json" in sys.argv:
        print(json.dumps(post, ensure_ascii=False, indent=2))
    else:
        print(f"@{post['author']} ({post['name']}) via {post['source']}")
        print(post["text"])
        if post["likes"] is not None:
            print(f"\nlikes={post['likes']} retweets={post['retweets']} replies={post['replies']}")
        print(post["url"])
    return 0


if __name__ == "__main__":
    sys.exit(main())
