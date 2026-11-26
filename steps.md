# How the job data is fetched

All job data comes from **public, unauthenticated endpoints**: no API keys, no logins. Everything runs locally through `jobs.py` (Python standard library only: `urllib`, `json`, `re`, `concurrent.futures`) when you ask Claude CLI to "update jobs".

## APIs and tools

See `apis.md` for every endpoint and tool used (append-only).

## Steps of one "update jobs" run

1. **Parse `companies.md`**: each `- Name: url` line; the URL pattern picks the platform (table above). Anything unrecognised is a `manual` board.
2. **Fetch** every API board in parallel (`python3 jobs.py fetch`).
3. **Expire**: a tracked job whose ID is no longer returned by its board is removed (or moved to Archive if you applied). LinkedIn keyword-search boards only list the past week, so for them a missing job is expired only when its LinkedIn posting is closed.
4. **Prefilter new jobs** using the `prefilter` block in `criteria.md`:
   - title must match `title_include` and not `title_exclude` (senior, staff, intermediate, II/III, VP/AVP, …)
   - location must match `location_include` (India cities, APAC, worldwide/anywhere)
   - description must not require more than `max_years` (2.5) years. The check reads "N+ years", "N–M years" (uses N), "at least N years", "N years of … experience" and "Exp: N"; it ignores timeframes such as "in the next 2-3 years".
5. **Cache** descriptions of jobs that pass into `.jobs_cache/` and mark them `new`.
6. **Claude reviews** each `new` job (`python3 jobs.py review`) against `criteria.md`: reads the description for seniority signals (mentoring, "proven track record", AVP/VP, Barclays grade sections) and stack fit, then marks it `active` (tier, experience, why it fits) or `skip` (with a reason).
7. **Social posts (Claude, every run)**: X and LinkedIn posts can't be fetched by `jobs.py` (search needs a login; X's API is paid). **X (x.com directly since 2026-11-22; twitterviewer.net is no longer used, user's instruction)**: open `https://x.com/search?q=<query> since:<YYYY-MM-DD 14 days ago>&f=live` in the user's Google Chrome (Claude in Chrome; pick Chrome, not Brave; the user is logged in to X), about 5 queries (e.g. "hiring backend engineer india", "hiring SDE 1 freshers", "\"founding engineer\" india hiring", "hiring java developer freshers", "new grad software engineer india hiring"), scroll and collect posts with page JS while scrolling (see `apis.md`, 2026-11-22). Read-only: never like, reply, repost, follow or DM. Resolve aggregator links (skillcareerhub, jobfound, aarivi, tinyurl) to the real posting; skip posts whose company is hidden behind a sign-up. If the company has a supported board, add the board to `companies.md` instead of a manual job. Always Chrome (user, 2026-11-15); if it isn't connected, ask the user to connect it. **LinkedIn posts (since 2026-11-15)**: in the same Chrome (user is logged in), open `https://www.linkedin.com/search/results/content/?keywords=<query>&datePosted="past-week"&sortBy="date_posted"` for ~5 queries (e.g. "hiring backend engineer freshers india", "hiring SDE 1 0-1 years", "\"founding engineer\" hiring india", "hiring java backend developer freshers 2025 batch"), scroll, extract post text (see `apis.md`), then find each lead's real posting on the company's board. Read-only: never comment, react, connect or message. Old WebSearch method (no longer used; user wants Chrome always): Claude ran about 4 WebSearch queries with `allowed_domains` (`x.com`/`twitter.com`, `linkedin.com`), e.g. "hiring backend engineer India freshers", "SDE 1 hiring 0-1 years India", "hiring java developer India DM resume", "new grad software engineer hiring India". It runs `python3 jobs.py postdate URL ...` on the hits, keeps posts from the last 14 days, checks them against `criteria.md`, and adds relevant ones with `python3 jobs.py add company=.. title=.. loc=.. url=<post url> tier=.. exp=.. salary=.. referral=.. why=..`. A post that only says "DM me" or asks for a fee is skipped as unverifiable.
7b. **LinkedIn job search in Chrome (Claude, every run, since 2026-11-23)**: the keyword searches are no longer `jobs.py` boards (they used up LinkedIn's guest-API rate limit). In the user's logged-in Chrome, open `https://www.linkedin.com/jobs/search-results/?keywords=<query>&geoId=102713980&f_TPR=r604800&sortBy=DD` (past week, India; use `geoId`, since `location=India` gets replaced by Bengaluru; `f_E` is ignored by LinkedIn's new AI search, so put "entry level" in the query) for about 6 queries: "backend engineer", "entry level software engineer", "entry level java backend developer", "SDE 1", "associate software engineer", "software development engineer I 0-2 years". Read the results list with page JS (job ID from `[componentkey^=job-card-component-ref-]`, 25 per page, title, company, location), drop IDs already in `jobs.json` (`grep -c "jobs/view/<id>" jobs.json`) and titles the prefilter would reject, then read each remaining posting and judge it against `criteria.md`. Add relevant ones with `python3 jobs.py add company=<employer> title=.. loc=.. url=https://www.linkedin.com/jobs/view/<id> tier=.. exp=.. salary=.. referral=.. why=..`; `jobs.py fetch` checks these for closure (one request each). Keep it to a human pace: about 6 searches and the postings worth reading, no bulk paging. Read-only: never apply, save, message or connect.
7c. **LinkedIn company boards in Chrome when the guest API is rate-limited (user, 2026-11-24)**: the Chrome LinkedIn account is an alt account, and the user is fine with using it for this. Take the LinkedIn boards whose status is `error`, group 12 company IDs per search, and open `https://www.linkedin.com/jobs/search-results/?keywords=software%20engineer&geoId=102713980&f_TPR=r604800&f_C=<id>%2C<id>...&start=0|25|50|75` (25 cards a page). Keep browser batches to about 4 to 9 page loads (longer ones time out). Stop if LinkedIn shows a warning, CAPTCHA or verification page; never try to get past one. Read-only. This finds new jobs but doesn't detect closed ones.
8. **Render** `output/` from `jobs.json`: `active_jobs_big_tech.md`, `active_jobs_startups.md`, `other.md`.

## Files

| File | Role |
|---|---|
| `companies.md` | Career page / board URLs (input) |
| `criteria.md` | Prefilter rules + review rules |
| `jobs.py` | Fetcher, filters, state, renderer |
| `jobs.json` | State of every tracked job |
| `.jobs_cache/` | Cached descriptions for review |
| `output/` | Generated job lists (big tech, startups, other) |
| `CLAUDE.md` | Run instructions for Claude CLI |
| `steps.md` | This file |
| `apis.md` | Append-only log of every API/tool used for fetching |
