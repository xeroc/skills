# x-reply-scout runbook

Operational knowledge for the reply-target scout job. Renamed from
`germes-x-reply-scout` and reworked on 2026-11-04.

Identity: job id `37ff50512e32`, schedule `0 8,10,12,14 * * 1-6`
(Mon–Sat 08/10/12/14 CET), deliver → Fabian's Telegram DM (`origin`),
toolsets terminal+file. The full playbook (timeline scan, categories A–H,
queries, ranking rules) lives in the job prompt itself — read it from
`~/.hermes/cron/jobs.json` (name `x-reply-scout`) before editing anything.

## Output contract (Fabian, explicit, 2026-11-04 — do not regress)

The delivered message contains ONLY: one `##` headline per category that has
hits, and under each, full `https://x.com/<author>/status/<id>` links with
the tweet text verbatim (cut >300-char tweets at a word boundary with …).
Tweet text renders in a fenced code block (3 backticks) directly under its
link — one open/close fence pair per tweet, line breaks preserved, links and
headlines never fenced. (Format history: bare text → `> ` blockquote
2026-11-05 → fenced code block 2026-11-06, Fabian's call.)
NO metrics, follower counts, age, category letters, angles, recommendations,
context notes, run stats, or intro/outro text. He rejected the old
annotation-rich format outright: "No recommendations, no category, no Angle…
just the pure links and the content." Sorting/grouping per category with a
simple headline IS wanted. Any edit to the job prompt must preserve this.

## Job structure (v2 2026-11-04; v3 sources 2026-11-11)

- Sources since v3 (2026-11-11): BOTH home timelines + searches. Job-prompt
  step 2 runs BEFORE any searches: `x2llm home --limit 40 --tab for_you`
  first, then `x2llm home --limit 40 --tab following`. Timeline tweets are
  candidates for any category on equal footing with search hits (dedupe
  tweet IDs across sources). Skip-and-continue per tab on error/HTTP 226.
- Why for_you is the priority tab: it surfaces authors Fabian does NOT yet
  follow — the expansion exists so he can reply to people outside his follow
  graph. Never reject a candidate just because he doesn't follow the author.
- Ranking delta for timeline-sourced tweets: exempt from the search
  min_faves floors (the timeline already filtered for relevance); age
  windows, H debate signal (likes ≥10 AND replies ≥3), and the saturation
  skip (>1000 likes + 500 replies) apply unchanged.
- Budget since v3: ~30 x2llm calls/run (2 timeline fetches + ~28 searches).
- `x2llm home --tab for_you|following` interface verified via `--help`.
  After any source change like this, the first scheduled run is the live
  verification — check the delivered report actually gains authors outside
  the follow graph, not just the usual watchlist handles.
- Categories A (Direct Mentions), B (Problem Spaces), C (Big Accounts),
  D (Community & Events), E (Heritage), F (Self-Custody & Security),
  G (Systems & Engineering), H (Controversial Web3 & Solana Takes).
- H = Inveigo prospecting: people posting arguable web3/Solana theses who
  could earn money on Inveigo (AI Bounty Court — stake capital behind a
  controversial thesis; challengers bond + try to flip it). Filter: real
  arguable claim (not news/price/memes), likes ≥10 AND replies ≥3, age <48h;
  conviction beats follower count. Context: `~/projects/Accord/inveigo/PROJECT.md`.
- Max 10 tweets/run, ≤3 per category; Category A exempt (include all finds).
- Dedupe ledger: `~/.hermes/x_reply_targets_seen.md`, lines
  `<tweet_id> <YYYY-MM-DD> <category letter>`, prune entries >14 days,
  keep the file header when rewriting.
- Read-only job: timeline reads + search + user lookups only — never
  post/like/repost/follow.

## Manual run + verification recipe

1. Trigger: cronjob tool `action='run'` (fires on the next scheduler tick,
   ~15s later) or `hermes cron run 37ff50512e32`.
2. A run takes 5–15 min (~30 x2llm calls: 2 timeline fetches + ~28
   searches). Watch for completion:
   `ls -t ~/.hermes/cron/output/37ff50512e32/` — a new
   `<YYYY-MM-DD_HH-MM-SS>.md` appears when the session ends.
3. Verify: `hermes cron list` → `last_status: ok`, `last_delivery_error:
   null`, `last_run_at` updated to the manual run time.
4. The output .md = job metadata + full prompt + final response under
   `## Response` — read that section to see exactly what was delivered.

## Forensics when a run misbehaves

- Session id: `cron_37ff50512e32_<YYYYMMDD_HHMMSS>`; grep it in
  `~/.hermes/logs/agent.log` (tool completions, API calls, turn end) and
  `~/.hermes/logs/errors.log` (tool failures).
- Logged commands in errors.log truncate at ~120 chars — do not reason from
  the truncated tail. Full tool-call args are in state.db
  (`~/.hermes/state.db`, table `messages`, session row in `sessions`) but
  messages flush only AFTER the session ends.
- Terminal approval blocks look like:
  `WARNING ... Tool terminal returned error ... "status": "pending_approval"`.

## Cron approval-guard pitfall (diagnosed 2026-11-04)

- `approvals.cron_mode: deny` (default) → commands flagged by the
  dangerous-pattern detector are blocked in cron jobs; tirith +
  pattern detection both run for these sessions.
- Verified: a plain `x2llm search "<query>" --limit 20 [--product Latest]`
  does NOT trip `detect_dangerous_command` nor tirith (tested by importing
  both from `tools.approval` / `tools.tirith_security` in the site-packages
  the gateway runs). Bursts therefore come from the agent's combined/
  chained command forms, not the queries themselves.
- Job prompt already says skip-and-continue on error; the agent self-recovers
  by rephrasing. A burst can still eat a whole category for that run
  (2026-11-04: 7-call first batch incl. Category A blocked; Direct Mentions
  absent from that report).
- Interpretation guide: sporadic single `pending_approval` entries across
  runs = normal (one query skipped). Bursts within seconds = a batch was
  blocked — check which category's queries went missing from the delivery.
- Fix if recurring: `hermes config set approvals.cron_mode approve`
  (auto-approves flagged-but-approvable commands in cron; hardline
  catastrophic patterns like `rm -rf /` stay blocked unconditionally).
  Security tradeoff — offered to Fabian 2026-11-04, his call; undecided.
