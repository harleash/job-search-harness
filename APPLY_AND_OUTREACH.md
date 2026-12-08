# Auto-apply and recruiter outreach

Two add-ons on top of `jobs.py`. They work on jobs you have reviewed (`status=active`, tier Strong/Good).

## Setup

```bash
python3 -m venv .venv && .venv/bin/pip install playwright && .venv/bin/python -m playwright install chromium
cp profile.example.json profile.json   # fill in verified facts only; gitignored
```

Set `blocked_companies` in `profile.json` to a regex for companies you must never apply to or contact (for example your current employer).

## apply.py: fill and submit applications

```bash
.venv/bin/python apply.py queue              # eligible jobs
.venv/bin/python apply.py run [ID ...]       # fill each form, confirm before submit
.venv/bin/python apply.py run --auto         # submit when every required field came from profile.json
.venv/bin/python apply.py mark ID            # record an application you submitted yourself
```

Greenhouse (embed form), Lever and Ashby are filled automatically. Other ATSs open in "assisted" mode. Unknown required questions are asked in the terminal (and can be saved to `profile.json`); CAPTCHAs and logins are left to you. Applied jobs are recorded in `jobs.json` with a screenshot in `.applications/`.

## outreach.py: find recruiters, email them, LinkedIn notes

```bash
python3 outreach.py setup                         # Gmail app password (+ optional Hunter / Brave keys) in macOS Keychain
.venv/bin/python outreach.py login                # log in to LinkedIn once in the automation browser
.venv/bin/python outreach.py recruiters COMPANY   # recruiter names (LinkedIn search / Brave) + emails
.venv/bin/python outreach.py linkedin ID "Name" ... [--send]   # connection request with note (preview without --send)
python3 outreach.py draft ID [--to EMAIL]         # write the email to .outreach/
python3 outreach.py send ID                       # confirm, then send with resume attached
.venv/bin/python outreach.py auto ID              # everything for one job
```

Contact sources: emails in the job description (accommodation/scam-report addresses skipped), the company's careers/contact pages, emails people published on their own LinkedIn profile, Hunter.io (needs a key), and the company's email format learned from author emails in its public GitHub commits (marked unverified; refused when the format is ambiguous). Every email and LinkedIn note needs a y/N or `--send`; daily caps apply.

Automated LinkedIn browsing is against LinkedIn's terms and can get an account restricted. Keep volume low.

Templates: `templates/recruiter_email.txt`, `templates/linkedin_note.txt`.
