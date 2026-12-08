# Job Search Harness

A local, Claude Code–driven job search assistant:

1. **Find jobs**: fetches 190+ company career sites (Greenhouse, Lever, Ashby, Workday, Oracle, SmartRecruiters, Eightfold, LinkedIn and more) and filters them against your criteria.
2. **Review**: Claude rates each job (Strong / Good / Stretch / Skip) against your resume and preferences.
3. **Apply**: fills and submits application forms in a real browser, using your saved profile and resume.
4. **Reach recruiters**: finds recruiters on LinkedIn, sends connection requests with a note, and emails them with your resume.

Everything runs on your own machine. Nothing is sent without your confirmation.

## Requirements

- Python 3.10+
- [Claude Code](https://docs.anthropic.com/en/docs/claude-code) (recommended: the harness is designed to be driven from it)
- macOS for email sending (passwords are kept in the macOS Keychain)

## 1. Get the code

```bash
git clone https://github.com/harleash/job-search-harness.git
cd job-search-harness
```

## 2. Make it yours

The repo still contains the original author's personal setup. Replace it with yours:

| File | What to do |
|---|---|
| `NAMAN_RESUME_07_05_26.pdf` | Delete it and add your own resume, e.g. `resume.pdf` |
| `criteria.md` | Your profile, experience, target roles, salary and locations. The `prefilter` block is used by the script |
| `companies.md` | Companies to track, one per line: `- Name: careers-url` |
| `jobs.json` | Delete it to start with no tracked jobs |
| `CLAUDE.md` | Your name and preferences (Claude reads this on every run) |

## 3. Find and review jobs

```bash
python3 jobs.py fetch      # pull jobs from every board in companies.md
python3 jobs.py review     # list new jobs for review
python3 jobs.py render     # write the results to output/
```

Or open Claude Code in the folder and say **"update jobs"**: it fetches, reviews each job against `criteria.md` and marks the relevant ones `active` with a tier.

## 4. Install the apply and outreach tools

```bash
python3 -m venv .venv
.venv/bin/pip install playwright
.venv/bin/python -m playwright install chromium
cp profile.example.json profile.json
```

Fill in `profile.json` with your own details (name, personal email, phone, LinkedIn, notice period, and so on). Only put verified facts there: these answers are sent to employers. Leave a value empty to be asked every time.

Set `blocked_companies` to a regex for companies you must never apply to or contact, for example your current employer:

```json
"blocked_companies": "\\bmy-current-employer\\b"
```

`profile.json` is gitignored and never committed.

## 5. Apply to jobs

```bash
.venv/bin/python apply.py queue          # jobs ready to apply to (active, Strong/Good)
.venv/bin/python apply.py run            # fill each form, then confirm before submitting
.venv/bin/python apply.py run --auto     # submit automatically when every required field was filled
.venv/bin/python apply.py mark JOB_ID    # record an application you submitted yourself
```

- Greenhouse, Lever and Ashby forms are filled and submitted automatically.
- Workday, Oracle and other sites that need a candidate account open in *assisted* mode: known fields are prefilled and you finish.
- Questions it can't answer from `profile.json` are asked in the terminal and can be saved for next time. CAPTCHAs and logins are left to you.

## 6. Contact recruiters

One-time setup:

```bash
python3 outreach.py setup               # Gmail app password, optional Hunter.io / Brave Search keys
.venv/bin/python outreach.py login      # log in to LinkedIn once in the automation browser
```

Create the Gmail app password at <https://myaccount.google.com/apppasswords> (needs 2-step verification). Use a personal email, never a work account.

Then, per company or job:

```bash
.venv/bin/python outreach.py recruiters "Company"             # find recruiters + any emails they published
.venv/bin/python outreach.py linkedin JOB_ID "Name" ...       # preview the LinkedIn note
.venv/bin/python outreach.py linkedin JOB_ID "Name" ... --send  # send connection requests with the note
python3 outreach.py draft JOB_ID                              # write the email for review
python3 outreach.py send JOB_ID                               # confirm, then send with your resume attached
.venv/bin/python outreach.py auto JOB_ID                      # all of the above for one job
```

Edit the message templates with your own highlights:

- `templates/recruiter_email.txt`
- `templates/linkedin_note.txt` (LinkedIn notes are limited to 300 characters)

**Where recruiter emails come from:** emails written in the job post, the company's careers/contact pages, emails recruiters published on their own LinkedIn profile, Hunter.io (optional key), and the company's email format learned from its public GitHub commits. Addresses built from the format are marked *unverified* and flagged before sending. If the format is unclear, it doesn't guess.

More detail: [APPLY_AND_OUTREACH.md](APPLY_AND_OUTREACH.md).

## Good to know

- **LinkedIn:** automated browsing is against LinkedIn's terms and can get an account restricted. The tools are slow and low-volume on purpose; keep it that way. Free accounts get only a few personalized connection notes per month.
- **Long fetches:** a full `jobs.py fetch` can take 30–40 minutes because of LinkedIn throttling. Use `python3 jobs.py fetch --skip-linkedin` for a quick run.
- **Private files** (`profile.json`, `contacts.json`, `.outreach/`, `.browser_profile/`, `.applications/`, `.venv/`) are gitignored. If you fork this, keep your resume, salary details and profile out of a public repo.
