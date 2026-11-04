# Fetch fallbacks — getting page contents when direct fetch fails

Use when the session needs web page contents but direct fetching is blocked: no web toolset in the current session, browser tool unavailable or timing out, or a raw fetch command was denied. Read before delegating page fetches.

## Zero-cost pre-checks (30 seconds)

1. `session_search` for the URL/topic — past sessions may already have read the content.
2. `search_files` on `~/.obsidian/` — the vault may hold a copy or notes on it.

## Primary pattern: delegated fetch via delegate_task

The parent CLI session often runs WITHOUT the web toolset; a child agent can have it even when the parent cannot.

```
delegate_task(
  goal = fully self-contained (child sees no parent context):
         - exact URLs, one target file per URL (/tmp/<slug>.md)
         - "save the FULL body text — no summary, no truncation"
         - read-only: no logins, no account creation, no interaction
         - may search for a mirror/cached copy if a URL is blocked
         - report per URL: file path, title, approx char count, success/blocked
  toolsets = ["web", "search", "file"]
)
```

Key details:
- Keep the child's return SMALL (paths + status). The parent reads the files itself with `read_file` — cheaper and cleaner than a giant summary in the child's return.
- Works for server-rendered pages (blogs, newsletters, docs). JS-walled or login-walled pages (e.g. x.com long-form articles) still fail — the child's web tools get no further than the parent's would.
- After the child returns (or times out), `read_file` each output; verify non-empty before citing.

## A timed-out child often finished the job

Children have a 600s hard timeout and DO time out on slow fetches. Observed 2026-10-27: child reported timeout after 9 API calls, both target files already fully written. ALWAYS `ls`/check the target files before retrying a timed-out fetch child — side-effect files survive the timeout.

## X/Twitter specifics

- X long-form ARTICLES are not tweets. The twitterapi MCP `get_tweet_by_id` returns HTTP 400 on article IDs. `x2llm tweet <article-id>` (or any tweet-endpoint read of the ID) returns the SHARE tweet instead: author, engagement stats (views/likes/reposts/bookmarks), and the full reply thread.
- That metadata is a usable proxy when the body is unfetchable: bookmark:like ratio > ~2 signals reference material; reply threads quote the article's core ideas back (people summarize the thesis in replies).
- Check the author's other channels (newsletter, blog, company site) — the same system is usually written up somewhere fetchable.

## If a fetch command gets denied

A denied terminal fetch means STOP that path. Do not retry variations, do not silently route around it. Ask via `clarify` with the sanctioned options in preference order:

1. A plain single fetch per URL, no pipes (see the piped-curl pitfall in the main SKILL.md)
2. The user pastes the content
3. Skip the sources and answer from local knowledge, clearly flagged as such

Then honor the pick exactly. Denial → clarify → user choice is the trusted loop; silent workarounds burn it.
