#!/usr/bin/env python3
"""Print `x2llm tweet <ID>` JSON as readable text.

render_search.py handles the SEARCH shape ({"tweets": [...]}); this handles the
TWEET-endpoint shape ({"tweet": {...}, "replies": [...], "cursor": ...}). Running
the search renderer on a tweet pull prints NOTHING — silent, no error — because
there is no "tweets" key; never conclude "empty thread" from that.

Usage: render_tweet.py FILE [FILE...]

Embeds two doctrines from the 2026-10-29 Accord run:
- reply objects may carry "replies" as an INTEGER count, not a nested array
  (isinstance-guarded iteration);
- {"tweet": null} with no error key on a tweet that verifiably exists is the
  silent-death shape: retry once, and log unreadable rather than "no asks".
"""
import json
import sys


def author_str(a):
    if isinstance(a, str):
        return a
    if isinstance(a, dict):
        return a.get("userName") or a.get("screen_name") or str(a)[:60]
    return str(a)[:60]


def walk(nodes, depth=0):
    for n in nodes or []:
        if not isinstance(n, dict):
            continue
        pad = "  " * depth
        txt = (n.get("text") or "").replace("\\n", " | ")
        print(f"{pad}> @{author_str(n.get('author'))} | f={n.get('likes')} | {txt[:300]}")
        reps = n.get("replies")
        if isinstance(reps, list):
            walk(reps, depth + 1)


for p in sys.argv[1:]:
    d = json.load(open(p))
    print("=" * 20, p.split("/")[-1])
    if "error" in d:
        print("ERROR:", str(d.get("error"))[:150])
        continue
    t = d.get("tweet")
    if t is None:
        print("tweet is null (silent-death shape) — retry once;")
        print("if sibling pulls return data, log unreadable, never 'no asks'")
        continue
    print(f"ROOT @{author_str(t.get('author'))} | {t.get('createdAt')} | f={t.get('likes')}")
    print((t.get("text") or "").replace("\\n", "\n"))
    reps = d.get("replies")
    print(f"-- top-level replies: {len(reps) if isinstance(reps, list) else reps}")
    walk(reps, 1)
    print()
