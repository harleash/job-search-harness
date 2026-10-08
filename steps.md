# How the job data is fetched

All job data comes from **public, unauthenticated endpoints**: no API keys, no logins. Everything runs locally through `jobs.py` (Python standard library only: `urllib`, `json`, `re`, `concurrent.futures`) when you ask Claude CLI to "update jobs".

## APIs and tools

See `apis.md` for every endpoint and tool used (append-only).

## Steps of one "update jobs" run

1. **Parse `companies.md`**: each `- Name: url` line; the URL pattern picks the platform (table above). Anything unrecognised is a `manual` board.
2. **Fetch** every API board in parallel (`python3 jobs.py fetch`).
3. **Expire**: a tracked job whose ID is no longer returned by its board is removed (or moved to Archive if you applied).
4. **Prefilter new jobs** using the `prefilter` block in `criteria.md`:
   - title must match `title_include` and not `title_exclude` (senior, staff, intermediate, II/III, VP/AVP, …)
   - location must match `location_include` (India cities, APAC, worldwide/anywhere)
   - description must not require more than `max_years` (1.5) years. The check reads "N+ years", "N–M years" (uses N), "at least N years", "N years of … experience" and "Exp: N"; it ignores timeframes such as "in the next 2-3 years".
5. **Cache** descriptions of jobs that pass into `.jobs_cache/` and mark them `new`.
6. **Claude reviews** each `new` job (`python3 jobs.py review`) against `criteria.md`: reads the description for seniority signals (mentoring, "proven track record", AVP/VP, Barclays grade sections) and stack fit, then marks it `active` (tier, experience, why it fits) or `skip` (with a reason).
7. **Render** `output.md` from `jobs.json`.

## Files

| File | Role |
|---|---|
| `companies.md` | Career page / board URLs (input) |
| `criteria.md` | Prefilter rules + review rules |
| `jobs.py` | Fetcher, filters, state, renderer |
| `jobs.json` | State of every tracked job |
| `.jobs_cache/` | Cached descriptions for review |
| `output.md` | Generated job list |
| `CLAUDE.md` | Run instructions for Claude CLI |
| `steps.md` | This file |
| `apis.md` | Append-only log of every API/tool used for fetching |
