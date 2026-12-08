# Job Hunt Harness

The user (Naman) runs this manually from Claude CLI. There is no cron, no headless `claude -p`, and no API keys.

## Files
- `companies.md`: career page URLs, one per line as `- Name: url`. The user adds these.
- `NAMAN_RESUME_07_05_26.pdf`: resume (current version, added 2026-11-26; replace it when the user says they updated their resume). Judge fit against this file and the profile in `criteria.md`.
- `criteria.md`: the `prefilter` block (used by the script) plus the profile, tiers and preferences (used for Claude's judgment).
- `jobs.py`: fetches public job APIs (Greenhouse, Lever, Ashby, Workday, Oracle Cloud HCM, SmartRecruiters, Workable, Eightfold, Darwinbox, MyNextHire, Radancy, Amazon, Atlassian, IBM, JazzHR, Keka, Trakstar, Gem, Recruitee, Google Careers, LinkedIn guest search, Hacker News "Who is hiring?", Himalayas, Remotive), tracks state, renders the output. Run `python3 jobs.py` for usage. A full fetch takes about 30–40 minutes, almost all of it the LinkedIn queue (one request every ~2 s, LinkedIn paging capped at 150 results per board since 2026-11-23); it prints one line per finished board plus a `NEW` line per new job as it goes, and saves after every board, so run it in the background (`python3 -u jobs.py fetch > log`) and watch the log. Don't run `jobs.py set` while a fetch is running (the fetch rewrites `jobs.json` after each board and would overwrite it): prepare decisions and apply them after it exits. `python3 jobs.py fetch NAME ...` refetches only the named boards; `--skip-linkedin` runs every other board (~5 min); `--only-linkedin` re-runs the LinkedIn boards, e.g. after LinkedIn rate-limited a run (once a request still gets 429 after ~2.5 min of backoff, the remaining LinkedIn boards report an error and keep their jobs).
- `steps.md`: how a run works, step by step.
- `apis.md`: append-only log of every API, endpoint, tool or technique used for fetching or detecting jobs. **Whenever anything new is used (new platform adapter, endpoint, WebFetch of a manual site, probing trick), append it there: to the relevant table and as a dated row in the Log.**
- `jobs.json`: state. Never hand-edit job records when a `jobs.py set` will do.
- `.jobs_cache/`: job descriptions for review.
- `output/`: generated. Never edit by hand; run `python3 jobs.py render`. `active_jobs_big_tech.md` (big tech, large MNCs, banks), `active_jobs_startups.md` (startups and mid-size), `other.md` (applied/interviewing, archive, boards needing attention). The split is guessed from the `referral` text; override a job with `jobs.py set <id> size=big|startup` (user, 2026-11-20).

Statuses: `new` (needs review), `active`, `skip`, `applied`, `interviewing`, `offer`, `rejected`, `archived` (applied, posting closed).

## "update jobs"
1. `python3 jobs.py fetch`. It removes expired jobs, archives expired jobs the user applied to, and adds prefiltered new jobs as `new`. A board that errors keeps its jobs untouched.
2. `python3 jobs.py review` (add `--all` for full descriptions, or read `.jobs_cache/<id>.txt`). Judge each `new` job against `criteria.md`:
   - Relevant: `python3 jobs.py set <id> status=active tier=Strong|Good|Stretch exp="..." salary="..." why="..."`
     (`salary` = total comp in LPA for ~2–3 yrs experience in India, e.g. `"12–18"`. Use the posting's figure if it states one; otherwise look it up with WebSearch on AmbitionBox / Glassdoor / Levels.fyi for that company + role (+ city) and put the source in the value, e.g. `"12–18 (AmbitionBox fresher ₹11.8L)"`. Never copy a crowdsourced company-wide band (e.g. systemcraft.in) without checking it: NETSCOUT was listed 18–30 but Glassdoor shows ₹5–10L.)
     Also set `referral="High|Medium|Low|Very high: <one-line reason>"`: how much a referral helps at that company (big tech / large MNC → High; mid-size → Medium; small startup where founders read applications → Low).
   - Not relevant: `python3 jobs.py set <id> status=skip`
   - IDs can be the numeric/uuid suffix only.
3. Boards with status `manual` (no supported platform, about 45 of them; see `output/other.md` → Boards needing attention): read the page in Chrome (Claude in Chrome) only when the user asks, since many are JavaScript apps or block scripts (see `steps.md`). Before treating a new URL as manual, curl it and grep for an embedded supported platform; if one is found, rewrite the URL in `companies.md`.
   - Add relevant jobs: `python3 jobs.py add company=.. title=.. loc=.. url=.. tier=.. exp=.. why=..`
   - Re-check existing `manual:` jobs' URLs; if a posting is gone, set `status=skip` (or `archived` if applied).
4. Boards with status `error`/`empty`: if it's a 404, look for the company's new board URL and fix `companies.md`.
4b. **X and LinkedIn posts + jobs (every run, user 2026-11-14, reaffirmed 2026-11-15)**: every "update jobs"/"check new jobs" run covers, besides the job portals: (1) LinkedIn job listings: `jobs.py fetch` (company boards) + LinkedIn job searches in Chrome (keyword searches, India + past week, steps.md step 7b; moved out of `jobs.py` on 2026-11-23 because they used up the guest-API rate limit); (2) X hiring posts: x.com search (`x.com/search?q=<query> since:<date 14 days ago>&f=live`) in the user's logged-in Google Chrome (Claude in Chrome; Chrome, not Brave), ~5 queries, read-only (never like, reply, repost, follow or DM). Do not use twitterviewer.net (user, 2026-11-22: "dont use this website, use x.com directly"); (3) LinkedIn hiring posts: linkedin.com content search (past week, latest) in the same logged-in Chrome, read-only (never comment, react, connect or message). Details in `steps.md` step 7. Resolve each lead to the real posting; if the company has a supported board add the board to `companies.md`, otherwise `jobs.py add` (url = the posting, or the post if that is all there is). Keep posts ≤ 14 days old (`python3 jobs.py postdate URL ...` for X links), judge against `criteria.md`. **Always use Chrome (user, 2026-11-15: "use chrome always")**: for X/LinkedIn posts and for any web page the harness needs (manual boards, career pages, resolving aggregator links), use the user's Google Chrome via Claude in Chrome instead of WebSearch/WebFetch. If Chrome isn't connected, ask the user to connect it rather than falling back.
5. Report briefly: new relevant jobs (with tier), expired/archived, and board problems.

## Other requests
- "add <url>": detect the job platform, append to `companies.md` under the right name, then run the update flow.
- "applied to X", "skip X", "interviewing at X": `set status=...` (`notes="..."` is optional).
- Changing what counts as relevant: edit `criteria.md` (prefilter regexes or judgment rules).

## Git
After every change to the repo (fetch, review, set, edits to any file), commit everything with the current timestamp as the message: `git add -A && git commit -m "$(date '+%Y-%m-%d %H:%M:%S')"` (user, 2026-10-10), then push: `git push` (`main` tracks remote `naman` = github.com/namandamani3112/job-search-harness, the user's own account since 2026-12-08; the old `origin` = github.com/admiralpunk/job-search-harness is kept but rejects pushes).
