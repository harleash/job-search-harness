#!/usr/bin/env python3
"""Recruiter / HR outreach: find recruiter contacts for a tracked job, draft a templated email with the job ID,
and send it with the resume attached from your personal Gmail. Nothing is sent without a y/N confirmation per email.
Companies matching profile.json "blocked_companies" are never contacted. Never send from a work account.

  python3 outreach.py find ID|COMPANY ...        # look up contacts (job description, company site, Hunter.io)
  python3 outreach.py domain COMPANY example.com # set a company's email domain (needed when jobs are on an ATS)
  python3 outreach.py add company=.. email=.. [name=..] [title=..] source=linkedin|website|referral|...
  python3 outreach.py person COMPANY "First Last"  # recruiter name -> verified email (Hunter)
  .venv/bin/python outreach.py login             # log in to LinkedIn once in the automation browser
  .venv/bin/python outreach.py recruiters COMPANY [--no-linkedin]  # find recruiter names (Brave API, else
                                                 #   read-only LinkedIn search in your logged-in browser) + emails
  .venv/bin/python outreach.py linkedin ID "Name" ... [--send]  # connection request + note (preview without --send)
  .venv/bin/python outreach.py auto ID [--no-linkedin]  # everything for one job, then confirm & send
  python3 outreach.py contacts [COMPANY]       # list saved contacts
  python3 outreach.py lookup COMPANY             # print LinkedIn / Google search links for manual lookup
  python3 outreach.py draft ID [--to EMAIL]      # write the email to .outreach/ for review
  python3 outreach.py send ID [--to EMAIL]       # show the draft, confirm, send with resume attached
  python3 outreach.py setup                      # store the Gmail app password (and optional Hunter key) in Keychain

Contact sources, best first:
  1. emails written in the job description itself (cached in .jobs_cache/)
  2. the company's own careers / contact / jobs pages (careers@, hr@, talent@, recruiting@ ...)
  3. recruiter names (Brave / LinkedIn) + Hunter.io or the GitHub-derived email format
  4. Hunter.io domain search (free tier, 25 searches/month), only HR / recruiting people; needs a key in Keychain
  5. you, manually: LinkedIn recruiter profiles, referrals, Wellfound/Instahyre recruiter pages -> `outreach.py add`
Without Hunter, a recruiter's address is built from the company's email format, learned from
author emails in its public GitHub commits; such addresses are marked unverified and flagged before sending.
"""

import json
import re
import smtplib
import subprocess
import sys
import urllib.parse
import urllib.request
from datetime import date
from email.message import EmailMessage
from pathlib import Path

import jobs

ROOT = Path(__file__).resolve().parent
PROFILE = ROOT / "profile.json"
CONTACTS = ROOT / "contacts.json"
TEMPLATE = ROOT / "templates" / "recruiter_email.txt"
DRAFTS = ROOT / ".outreach"
TODAY = date.today().isoformat()
KC_SMTP, KC_HUNTER, KC_BRAVE = "job-harness-gmail", "job-harness-hunter", "job-harness-brave"
DAILY_CAP = 15

def _blocked():
    """Companies you must never apply to or contact (e.g. your current employer): profile.json "blocked_companies"."""
    try:
        rx = json.loads((Path(__file__).resolve().parent / "profile.json").read_text()).get("blocked_companies")
    except (OSError, ValueError):
        rx = None
    return re.compile(rx or r"(?!)", re.I)


BLOCKED = _blocked()
EMAIL = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
NOISE = re.compile(r"no-?reply|do-?not-?reply|accommodat|security|privacy|legal|abuse|support|help|press|media|"
                   r"invest|sales|billing|firstname|lastname|example\.|sentry|wixpress|\.(png|jpg|svg|gif)$", re.I)
BAD_CONTEXT = re.compile(r"accommodat|disabilit|assistive technology|scam|fraud|phishing|privacy|data protection|"
                         r"unsubscribe|report (?:a|any)", re.I)
HR_HINT =re.compile(r"recruit|talent|career|hiring|hr\b|^hr|people|jobs|campus|ta\b", re.I)
HR_TITLE = re.compile(r"recruit|talent|\bhr\b|human resources|people|hiring|sourc", re.I)
ATS_HOSTS = re.compile(r"greenhouse|lever\.co|ashbyhq|myworkday|oraclecloud|smartrecruiters|workable|eightfold|"
                       r"recruitee|darwinbox|mynexthire|keka|zohorecruit|linkedin|himalayas|remotive|ycombinator|"
                       r"icims|jobvite|applytojob|gem\.com", re.I)


# ---------- storage ----------

def load_contacts():
    return json.loads(CONTACTS.read_text()) if CONTACTS.exists() else {"domains": {}, "contacts": {}, "sent": []}


def save_contacts(c):
    CONTACTS.write_text(json.dumps(c, indent=1, sort_keys=True, ensure_ascii=False) + "\n")


def profile():
    if not PROFILE.exists():
        sys.exit("profile.json missing: copy profile.example.json to profile.json and fill it in.")
    p = json.loads(PROFILE.read_text())
    if not p.get("email") or BLOCKED.search(p["email"]):
        sys.exit("Set a personal email in profile.json (not a work address).")
    return p


def add_contact(c, company, email, source, name="", title="", note=""):
    email = email.strip().lower()
    lst = c["contacts"].setdefault(company, [])
    if any(x["email"] == email for x in lst):
        return False
    lst.append(dict(email=email, name=name, title=title, source=source, note=note, added=TODAY))
    return True


def find_job(arg):
    st = jobs.load()
    m = [k for k in st["jobs"] if k == arg or k.endswith(":" + arg)]
    return (st, m[0], st["jobs"][m[0]]) if len(m) == 1 else (st, None, None)


def keychain(service):
    r = subprocess.run(["security", "find-generic-password", "-s", service, "-w"], capture_output=True, text=True)
    return r.stdout.strip() if r.returncode == 0 else None


# ---------- contact discovery ----------

def company_domain(c, company, job=None):
    if d := c["domains"].get(company):
        return d
    if job:
        host = urllib.parse.urlparse(job.get("url", "")).hostname or ""
        if host and not ATS_HOSTS.search(host):
            parts = host.split(".")
            return ".".join(parts[-3:] if parts[-2] in ("co", "com") and len(parts) > 2 else parts[-2:])
    return None


def from_description(jid):
    p = jobs.CACHE / f"{jobs.safe(jid)}.txt"
    text = p.read_text() if p.exists() else ""
    out = set()
    for m in EMAIL.finditer(text):
        ctx = text[max(0, m.start() - 200): m.end() + 60]
        # addresses given only for disability accommodations or scam reports are not recruiter inboxes
        if not NOISE.search(m.group(0)) and not BAD_CONTEXT.search(ctx):
            out.add(m.group(0).lower())
    return sorted(out)


def from_website(domain):
    found = set()
    for path in ("careers", "jobs", "contact", "contact-us", "about", "join-us", ""):
        for host in (domain, "www." + domain):
            try:
                h = jobs.get_html(f"https://{host}/{path}")
            except Exception:  # noqa: BLE001 - missing pages are normal
                continue
            for e in EMAIL.findall(h.replace("%40", "@")):
                if e.lower().endswith(domain) and not NOISE.search(e):
                    found.add(e.lower())
            break
    return sorted(found, key=lambda e: not HR_HINT.search(e.split("@")[0]))


def from_hunter(domain):
    key = keychain(KC_HUNTER)
    if not key:
        return []
    q = urllib.parse.urlencode({"domain": domain, "department": "hr", "limit": 10, "api_key": key})
    try:
        d = jobs.get_json(f"https://api.hunter.io/v2/domain-search?{q}")
    except Exception as e:  # noqa: BLE001
        print(f"   hunter.io error: {e}")
        return []
    out = []
    for e in d.get("data", {}).get("emails", []):
        if e.get("type") == "personal" and not HR_TITLE.search(e.get("position") or "hr"):
            continue
        if (e.get("verification") or {}).get("status") not in ("valid", None) or (e.get("confidence") or 0) < 80:
            continue
        out.append(dict(email=e["value"], name=" ".join(filter(None, [e.get("first_name"), e.get("last_name")])),
                        title=e.get("position") or ""))
    return out


def hunter_person(c, company, name):
    """Recruiter name + company domain -> verified email via Hunter.io Email Finder, or None. Saves on success."""
    domain = company_domain(c, company)
    key = keychain(KC_HUNTER)
    if not domain or not key:
        print(f"   need {'a domain (outreach.py domain ...)' if not domain else 'a Hunter key (outreach.py setup)'}")
        return None
    first, _, last = name.strip().partition(" ")
    if not last:
        return None
    q = urllib.parse.urlencode({"domain": domain, "first_name": first, "last_name": last.split(" ")[-1],
                                "api_key": key})
    try:
        d = jobs.get_json(f"https://api.hunter.io/v2/email-finder?{q}").get("data") or {}
    except Exception as e:  # noqa: BLE001
        print(f"   hunter.io error for {name}: {e}")
        return None
    email, score = d.get("email"), d.get("score") or 0
    status = (d.get("verification") or {}).get("status")
    if not email or score < 80 or status not in ("valid", None):
        print(f"   {name}: no confident email (score {score}, {status}); not saved")
        return None
    add_contact(c, company, email, f"hunter.io finder (score {score})", name, d.get("position") or "")
    print(f"   {name} <{email}>  score {score}, {status}")
    return email


def cmd_person(company, name):
    if BLOCKED.search(company):
        sys.exit("Company is blocked (blocked_companies).")
    c = load_contacts()
    hunter_person(c, company, name)
    save_contacts(c)


# ---------- email pattern from public GitHub commits (no signup needed) ----------

PATTERNS = {
    "first.last": lambda f, l: f"{f}.{l}", "flast": lambda f, l: f"{f[0]}{l}", "first": lambda f, l: f,
    "firstlast": lambda f, l: f"{f}{l}", "f.last": lambda f, l: f"{f[0]}.{l}", "first_last": lambda f, l: f"{f}_{l}",
    "firstl": lambda f, l: f"{f}{l[0]}", "last.first": lambda f, l: f"{l}.{f}", "lastf": lambda f, l: f"{l}{f[0]}",
    "last": lambda f, l: l,
}


def name_parts(name):
    import unicodedata
    n = unicodedata.normalize("NFKD", name).encode("ascii", "ignore").decode().lower()
    w = [x for x in re.split(r"[^a-z]+", n) if x]
    return (w[0], w[-1]) if len(w) >= 2 else None


def gh_json(path):
    r = subprocess.run(["gh", "api", path], capture_output=True, text=True)
    if r.returncode == 0:
        return json.loads(r.stdout)
    return jobs.get_json("https://api.github.com/" + path)  # unauthenticated fallback (60 requests/hour)


def infer_pattern(c, company, domain):
    """Company email format from author emails in the company's public GitHub commits. Cached in contacts.json."""
    if hit := c.setdefault("patterns", {}).get(domain):
        return hit
    samples = []
    try:
        orgs = [o["login"] for o in gh_json(f"search/users?q={urllib.parse.quote(company)}+type:org")["items"][:3]]
        for org in orgs:
            for repo in gh_json(f"orgs/{org}/repos?sort=pushed&per_page=4"):
                for cm in gh_json(f"repos/{org}/{repo['name']}/commits?per_page=100"):
                    a = cm["commit"]["author"]
                    if a["email"].lower().endswith("@" + domain) and (np := name_parts(a["name"])):
                        samples.append((np, a["email"].lower().split("@")[0]))
            if len(samples) >= 20:
                break
    except Exception as e:  # noqa: BLE001
        print(f"   github lookup error: {e}")
    samples = list(set(samples))
    counts = {p: sum(fn(*np) == local for np, local in samples) for p, fn in PATTERNS.items()}
    best = max(counts, key=counts.get) if samples else None
    res = dict(pattern=best, matches=counts.get(best, 0), samples=len(samples), checked=TODAY)
    c["patterns"][domain] = res
    print(f"   email format for {domain}: {best} ({res['matches']}/{len(samples)} people in public GitHub commits)")
    return res


def pattern_email(c, company, name):
    domain = company_domain(c, company)
    np = name_parts(name)
    if not domain or not np:
        return None
    pat = infer_pattern(c, company, domain)
    if not pat["pattern"] or pat["matches"] < 3 or pat["matches"] < 0.5 * pat["samples"]:
        print(f"   {name}: email format for {domain} not clear enough; not guessing")
        return None
    email = f"{PATTERNS[pat['pattern']](*np)}@{domain}"
    add_contact(c, company, email, f"pattern {pat['pattern']} ({pat['matches']}/{pat['samples']} GitHub) - unverified",
                name)
    print(f"   {name} <{email}>  from format {pat['pattern']} (unverified)")
    return email


# ---------- recruiter discovery (names) ----------

def parse_profile_title(t, company):
    """'Priya Sharma - Technical Recruiter - Cloudflare | LinkedIn' -> (name, headline) if a recruiter at company."""
    t = re.sub(r"\s*[|·]\s*LinkedIn.*$", "", t).strip()
    parts = [x.strip() for x in re.split(r"\s+[-–—]\s+", t) if x.strip()]
    if len(parts) < 2:
        return None
    name, headline = parts[0], " - ".join(parts[1:])
    if not HR_TITLE.search(headline) or company.lower().split()[0] not in t.lower():
        return None
    name = re.sub(r"\s*\(.*?\)|,.*$", "", name).strip()
    return (name, headline) if 1 < len(name.split()) <= 4 else None


def recruiters_brave(company):
    """Public LinkedIn profiles via the Brave Search API (official, free tier); no LinkedIn login involved."""
    key = keychain(KC_BRAVE)
    if not key:
        return []
    out = []
    for q in (f'site:linkedin.com/in "{company}" ("technical recruiter" OR "talent acquisition") India',
              f'site:linkedin.com/in "{company}" recruiter engineering India'):
        req = urllib.request.Request("https://api.search.brave.com/res/v1/web/search?" +
                                     urllib.parse.urlencode({"q": q, "count": 20}),
                                     headers={"X-Subscription-Token": key, "Accept": "application/json"})
        try:
            with urllib.request.urlopen(req, timeout=30) as r:
                res = json.loads(r.read()).get("web", {}).get("results", [])
        except Exception as e:  # noqa: BLE001
            print(f"   brave search error: {e}")
            continue
        for x in res:
            if "linkedin.com/in/" in x.get("url", "") and (p := parse_profile_title(x.get("title", ""), company)):
                out.append(dict(name=p[0], headline=p[1], url=x["url"], via="brave"))
    return out


PROFILE_VISITS = 5  # LinkedIn profiles opened per company; keep low to protect the account


def linkedin_profile_emails(page, url):
    """Emails a person published on their own LinkedIn profile (Contact info overlay, About, headline) and on
    websites they list there. Read-only."""
    found, sites = set(), []
    try:
        page.goto(url.rstrip("/") + "/overlay/contact-info/", wait_until="domcontentloaded", timeout=45000)
        page.wait_for_timeout(3500)
        text = page.inner_text("body")
        for a in page.locator('a[href^="mailto:"]').all():
            found.add(a.get_attribute("href")[7:].split("?")[0])
        sites = [h for h in page.eval_on_selector_all('section a[href^="http"]', "els => els.map(e => e.href)")
                 if "linkedin.com" not in h][:3]
        page.keyboard.press("Escape")
        page.wait_for_timeout(1500)
        text += "\n" + page.inner_text("body")  # profile page behind the overlay: headline, About
        found |= set(EMAIL.findall(text.replace(" [at] ", "@").replace("(at)", "@").replace(" at ", "@")
                                   if "[at]" in text or "(at)" in text else text))
    except Exception as e:  # noqa: BLE001
        print(f"   profile read error {url}: {str(e).splitlines()[0][:100]}")
    for site in sites:  # personal site / portfolio the person linked
        try:
            found |= set(EMAIL.findall(jobs.get_html(site)[:300000]))
        except Exception:  # noqa: BLE001
            pass
    return sorted(e.lower() for e in found if not NOISE.search(e))


def web_person_emails(name, company, domain):
    """Public web mentions of the person with an email at the company domain (Brave Search API)."""
    key = keychain(KC_BRAVE)
    if not key or not domain:
        return []
    q = f'"{name}" "{company}" ("@{domain}" OR email)'
    req = urllib.request.Request("https://api.search.brave.com/res/v1/web/search?" +
                                 urllib.parse.urlencode({"q": q, "count": 10, "extra_snippets": 1}),
                                 headers={"X-Subscription-Token": key, "Accept": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            res = json.loads(r.read()).get("web", {}).get("results", [])
    except Exception:  # noqa: BLE001
        return []
    first = (name_parts(name) or ("",))[0]
    blob = " ".join(x.get("description", "") + " " + " ".join(x.get("extra_snippets") or []) for x in res)
    return sorted({e.lower() for e in EMAIL.findall(blob)
                   if e.lower().endswith("@" + domain) and first and first in e.lower() and not NOISE.search(e)})


def parse_people_page(text, cards, company):
    """LinkedIn people-search text: each result is 'Name • 2nd / headline / location / ... / summary'."""
    urls = {re.sub(r"\s+", " ", c["name"]).strip(): c["url"] for c in cards}
    lines = [ln.strip() for ln in text.splitlines() if ln.strip()]
    out = []
    for i, ln in enumerate(lines):
        if not re.fullmatch(r"•\s*(1st|2nd|3rd\+?)", ln) or i == 0:
            continue
        name = lines[i - 1].strip()
        block = lines[i + 1: i + 7]
        block = block[:next((k for k, b in enumerate(block) if re.fullmatch(r"•\s*(1st|2nd|3rd\+?)", b)), len(block))]
        headline = block[0] if block else ""
        loc = block[1] if len(block) > 1 else ""
        blob = " ".join(block)
        co = company.lower().split()[0]
        if name in urls and HR_TITLE.search(blob) and co in blob.lower() \
                and not re.search(r"\b(ex|former|formerly)[-: ]+" + re.escape(co), blob, re.I):
            clean_name = re.sub(r"\s*\(.*?\)|,.*$", "", name).strip()
            if 1 < len(clean_name.split()) <= 4:
                out.append(dict(name=clean_name, headline=headline[:120], location=loc[:60], url=urls[name],
                                via="linkedin"))
    # India-based, engineering-focused recruiters first
    out.sort(key=lambda p: (not re.search(r"india|bengaluru|bangalore|pune|mumbai|hyderabad|gurgaon|noida|chennai",
                                         p["location"], re.I),
                            not re.search(r"tech|engineer|r&d|software|gcc", p["headline"], re.I)))
    return out


def recruiters_linkedin(company, pages=1):
    """Read-only LinkedIn people search in your own logged-in browser (.browser_profile). Never connects/messages."""
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        print("   LinkedIn search needs Playwright: run with .venv/bin/python outreach.py ...")
        return []
    out = []
    kw = urllib.parse.quote(f"{company} recruiter")
    with sync_playwright() as pw:
        ctx = pw.chromium.launch_persistent_context(str(ROOT / ".browser_profile"), headless=False,
                                                    viewport={"width": 1280, "height": 900})
        page = ctx.pages[0] if ctx.pages else ctx.new_page()
        for n in range(1, pages + 1):
            page.goto(f"https://www.linkedin.com/search/results/people/?keywords={kw}&page={n}",
                      wait_until="domcontentloaded", timeout=45000)
            page.wait_for_timeout(4000)
            if re.search(r"/login|/authwall|/checkpoint", page.url):
                print("   Log in to LinkedIn in the opened browser (once; it is remembered). Waiting up to 10 min...")
                for _ in range(300):
                    page.wait_for_timeout(2000)
                    if any(k["name"] == "li_at" for k in ctx.cookies("https://www.linkedin.com")):
                        page.wait_for_timeout(3000)
                        break
                else:
                    print("   LinkedIn login not completed; skipping LinkedIn.")
                    break
                page.goto(f"https://www.linkedin.com/search/results/people/?keywords={kw}&page={n}",
                          wait_until="domcontentloaded", timeout=45000)
                page.wait_for_timeout(4000)
            if re.search(r"/checkpoint|captcha", page.url, re.I):
                print("   LinkedIn asked for verification: stopping (solve it in the browser and retry later).")
                break
            cards = page.evaluate("""() => {
              const seen = new Set(), out = [];
              for (const a of document.querySelectorAll('a[href*="/in/"]')) {
                const url = a.href.split('?')[0];
                if (seen.has(url)) continue;
                const card = a.closest('li') || a.closest('[data-chameleon-result-urn]') || a.parentElement;
                const lines = (card ? card.innerText : '').split('\\n').map(s => s.trim()).filter(Boolean);
                const name = (a.querySelector('span[aria-hidden="true"]') || a).innerText.trim();
                if (!name || name.length > 60) continue;
                seen.add(url);
                out.push({url, name, lines: lines.slice(0, 8)});
              }
              return out;
            }""")
            DRAFTS.mkdir(exist_ok=True)
            (DRAFTS / "linkedin_debug.json").write_text(json.dumps(
                {"url": page.url, "cards": cards[:15], "main": page.inner_text("body")[:4000]}, indent=1))
            out += parse_people_page(page.inner_text("body"), cards, company)
            page.wait_for_timeout(5000)  # be gentle: one page every few seconds, a handful per run
        # open the top few recruiter profiles and read what they published themselves (Contact info + About)
        india = [p for p in out if re.search(r"india|bengaluru|bangalore|pune|mumbai|hyderabad|gurgaon|gurugram|noida|"
                                              r"chennai|delhi", p.get("location", ""), re.I)]
        for p in india[:PROFILE_VISITS]:
            p["emails"] = linkedin_profile_emails(page, p["url"])
            page.wait_for_timeout(6000)
        ctx.close()
    return out


def cmd_recruiters(company, use_linkedin=True, max_lookups=2):
    """Names from Brave/LinkedIn -> verified emails from Hunter (at most max_lookups Hunter credits)."""
    if BLOCKED.search(company):
        sys.exit("Company is blocked (blocked_companies).")
    c = load_contacts()
    print(f"== recruiters at {company}")
    people = (recruiters_linkedin(company) if use_linkedin else []) + recruiters_brave(company)
    uniq = {}
    for p in people:
        uniq.setdefault(p["name"].lower(), p)
    people = sorted(uniq.values(), key=lambda p: not re.search(r"tech|engineer|software|india", p["headline"], re.I))
    for p in people:
        print(f"   {p['name']:28} {p['headline'][:70]:70} ({p['via']}) {p['url']}")
    c.setdefault("people", {})[company] = people
    known = {x.get("name", "").lower() for x in c["contacts"].get(company, [])}
    found = [x["email"] for x in c["contacts"].get(company, []) if x.get("name", "").lower() in uniq]
    domain = company_domain(c, company)
    for p in people:  # 1) emails people published themselves (LinkedIn profile, their sites, public web)
        for e in p.get("emails", []) + web_person_emails(p["name"], company, domain):
            if add_contact(c, company, e, f"published ({p['via']} profile / web)", p["name"], p["headline"], p["url"]):
                print(f"   published email: {p['name']} <{e}>")
            found.append(e)
            known.add(p["name"].lower())
    for p in [p for p in people if p["name"].lower() not in known][:max_lookups]:  # 2) Hunter or email format
        e = hunter_person(c, company, p["name"]) if keychain(KC_HUNTER) else pattern_email(c, company, p["name"])
        if e:
            found.append(e)
    save_contacts(c)
    if not people:
        print("   no recruiter names found; try `outreach.py lookup` and `outreach.py person`")
    return found


NOTE_TEMPLATE = ROOT / "templates" / "linkedin_note.txt"


def li_note(first, job, jid, p):
    t = NOTE_TEMPLATE.read_text().strip().format(first=first, title=job["title"], company=job["company"],
                                                 job_id=jid.split(":")[-1], my_first=p.get("first_name", ""))
    if len(t) > 300:  # LinkedIn's connection-note limit
        t = t.replace(f"the {job['title']} role", "a backend role")[:300]
    return t


def cmd_li_connect(arg, names, really_send):
    """Send a LinkedIn connection request with a note to named recruiters saved by `recruiters`."""
    from playwright.sync_api import sync_playwright
    p = profile()
    st, jid, job = find_job(arg)
    if not jid or BLOCKED.search(job["company"]):
        sys.exit("Unknown or blocked job.")
    c = load_contacts()
    people = [x for x in c.get("people", {}).get(job["company"], []) if x["name"] in names]
    sent = c.setdefault("li_sent", [])
    people = [x for x in people if x["url"] not in {s["url"] for s in sent}]
    for x in people:
        print(f"--- {x['name']} ({x['url']})\n{li_note(x['name'].split()[0], job, jid, p)}\n")
    if not really_send or not people:
        print("(preview only; add --send to send)" if people else "nothing to send")
        return
    with sync_playwright() as pw:
        ctx = pw.chromium.launch_persistent_context(str(ROOT / ".browser_profile"), headless=False,
                                                    viewport={"width": 1280, "height": 900})
        page = ctx.pages[0] if ctx.pages else ctx.new_page()
        page.goto("https://www.linkedin.com/feed/", wait_until="domcontentloaded")
        for _ in range(300):
            if any(k["name"] == "li_at" for k in ctx.cookies("https://www.linkedin.com")):
                break
            if _ == 0:
                print("Log in to LinkedIn in the opened browser; waiting up to 10 min...")
            page.wait_for_timeout(2000)
        for x in people:
            note = li_note(x["name"].split()[0], job, jid, p)
            print(f"== {x['name']}")
            try:
                page.goto(x["url"], wait_until="domcontentloaded", timeout=45000)
                page.wait_for_timeout(4000)
                top = page.locator("main section").first
                btn = top.locator('button[aria-label*="to connect"], a[aria-label*="to connect"]')
                if not btn.count():
                    top.locator('button[aria-label="More actions"], button:has-text("More")').first.click()
                    page.wait_for_timeout(1200)
                    btn = page.locator('[role="menu"] [aria-label*="to connect"], div[aria-label*="to connect"]')
                if not btn.count():
                    print("   no Connect option (already connected / pending?); skipped")
                    continue
                btn.first.click()
                page.wait_for_timeout(1500)
                page.get_by_role("button", name=re.compile("Add a note", re.I)).click()
                page.wait_for_timeout(800)
                box = page.locator('textarea[name="message"], textarea#custom-message')
                box.fill(note)
                page.wait_for_timeout(800)
                page.get_by_role("button", name=re.compile(r"^Send", re.I)).click()
                page.wait_for_timeout(2500)
                if page.get_by_text(re.compile("personali[sz]ed invitations|upgrade to premium", re.I)).count():
                    print("   LinkedIn's free note limit reached; stopping (send the rest without a note or by InMail).")
                    break
                sent.append(dict(url=x["url"], name=x["name"], job=jid, date=TODAY, note=note))
                save_contacts(c)
                print("   invitation with note sent")
            except Exception as e:  # noqa: BLE001
                print(f"   could not send automatically ({str(e).splitlines()[0][:100]}); left for you to do by hand")
            page.wait_for_timeout(8000)
        ctx.close()


def cmd_auto(arg, args):
    """Whole pipeline for one job: contacts -> recruiter names -> verified email -> draft -> confirm & send."""
    st, jid, job = find_job(arg)
    if not jid:
        sys.exit(f"ID {arg!r} did not match exactly one job")
    if BLOCKED.search(" ".join([jid, job["company"], job["url"]])):
        sys.exit("Job is blocked (blocked_companies).")
    cmd_find([arg])
    if not any(HR_TITLE.search(x.get("title", "")) or x["source"].startswith("hunter")
               for x in load_contacts()["contacts"].get(job["company"], [])):
        cmd_recruiters(job["company"], "--no-linkedin" not in args)
    if not load_contacts()["contacts"].get(job["company"]):
        sys.exit("No verified contact found; nothing to send.")
    cmd_send(arg, args)


def cmd_find(args):
    c = load_contacts()
    for arg in args:
        st, jid, job = find_job(arg)
        company = job["company"] if job else arg
        if BLOCKED.search(company):
            print(f"{company}: blocked")
            continue
        print(f"== {company}" + (f"  ({jid})" if jid else ""))
        new = 0
        if jid:
            for e in from_description(jid):
                new += add_contact(c, company, e, "job description", note=jid)
                print(f"   job description: {e}")
        domain = company_domain(c, company, job)
        if not domain:
            print(f"   no company domain known (job is on an ATS): run `outreach.py domain \"{company}\" example.com`")
        else:
            for e in from_website(domain):
                new += add_contact(c, company, e, f"website ({domain})")
                print(f"   website: {e}")
            for h in from_hunter(domain):
                new += add_contact(c, company, h["email"], "hunter.io", h["name"], h["title"])
                print(f"   hunter.io: {h['email']}  {h['name']}  {h['title']}")
        print(f"   {new} new contact(s); see also `outreach.py lookup \"{company}\"` for manual LinkedIn search")
    save_contacts(c)


def cmd_lookup(company):
    q = urllib.parse.quote
    print(f"Manual lookup for {company} (read-only: do not connect/message from automation):")
    print(f"  LinkedIn people: https://www.linkedin.com/search/results/people/?keywords="
          f"{q(company + ' recruiter India')}")
    print(f"  LinkedIn people: https://www.linkedin.com/search/results/people/?keywords="
          f"{q(company + ' talent acquisition engineering India')}")
    print(f"  Google: https://www.google.com/search?q={q(f'site:linkedin.com/in \"{company}\" (recruiter OR \"talent acquisition\") India')}")
    print(f"  Google (emails): https://www.google.com/search?q={q(f'\"{company}\" (careers OR hr OR recruiting) email India')}")
    print(f"  Wellfound: https://wellfound.com/company/{q(company.lower().replace(' ', '-'))}")
    print("Then save what you verify:  outreach.py add company=\"...\" email=... name=... title=... source=linkedin")


# ---------- drafting & sending ----------

def build(jid, job, to, p):
    contact = next((x for x in load_contacts()["contacts"].get(job["company"], []) if x["email"] == to), {})
    first = (contact.get("name") or "").split(" ")[0] or "Hiring Team"
    job_id = jid.split(":")[-1]
    fields = dict(recruiter=first, company=job["company"], title=job["title"], job_id=job_id, job_url=job["url"],
                  location=job.get("loc", ""), my_name=f"{p.get('first_name', '')} {p.get('last_name', '')}".strip(),
                  years=p.get("years_experience", ""), notice=p.get("notice_period") or "negotiable",
                  phone=p.get("phone", ""), email=p["email"], linkedin=p.get("linkedin", ""))
    text = TEMPLATE.read_text().format(**fields)
    subject, body = text.split("\n", 1)
    return subject.removeprefix("Subject:").strip(), body.strip() + "\n"


def pick_to(jid, job, args):
    if "--to" in args:
        return args[args.index("--to") + 1].lower()
    lst = load_contacts()["contacts"].get(job["company"], [])
    if not lst:
        sys.exit(f"No contacts for {job['company']}: run `outreach.py find {jid.split(':')[-1]}` or `outreach.py add`.")
    rank = lambda x: (x["source"] == "job description" and x.get("note") != jid, not HR_HINT.search(x["email"]))
    return sorted(lst, key=rank)[0]["email"]


def cmd_draft(arg, args, quiet=False):
    p = profile()
    st, jid, job = find_job(arg)
    if not jid:
        sys.exit(f"ID {arg!r} did not match exactly one job")
    if BLOCKED.search(" ".join([jid, job["company"], job["url"]])):
        sys.exit("Job is blocked (blocked_companies).")
    to = pick_to(jid, job, args)
    subject, body = build(jid, job, to, p)
    DRAFTS.mkdir(exist_ok=True)
    path = DRAFTS / f"{jobs.safe(jid)}.txt"
    path.write_text(f"To: {to}\nSubject: {subject}\nAttachment: {p.get('resume', 'resume.pdf')}\n\n{body}")
    if not quiet:
        print(path.read_text())
        print(f"(saved to {path.relative_to(ROOT)}; edit the body there before `send` if you like)")
    return p, st, jid, job, to, path


def cmd_send(arg, args):
    p, st, jid, job, to, path = cmd_draft(arg, args, quiet=True)
    c = load_contacts()
    if any(s["job"] == jid and s["to"] == to for s in c["sent"]):
        sys.exit(f"Already emailed {to} about {jid}.")
    if sum(s["date"] == TODAY for s in c["sent"]) >= DAILY_CAP:
        sys.exit(f"Daily cap of {DAILY_CAP} emails reached.")
    raw = path.read_text()  # honour manual edits of the draft
    head, body = raw.split("\n\n", 1)
    hdr = dict(line.split(": ", 1) for line in head.splitlines())
    to = hdr["To"].strip()
    if BLOCKED.search(to):
        sys.exit("Refusing to email a blocked company address.")
    print(raw)
    src = next((x["source"] for x in c["contacts"].get(job["company"], []) if x["email"] == to), "")
    if "unverified" in src:
        print(f"NOTE: {to} was built from the company's email format ({src}); it may bounce.")
    if input(f"Send this to {to} from {p['email']} with resume attached? [y/N] ").strip().lower() != "y":
        sys.exit("Not sent.")
    pw = keychain(KC_SMTP)
    if not pw:
        sys.exit("No Gmail app password in Keychain: run `outreach.py setup`.")
    msg = EmailMessage()
    msg["From"] = f"{p.get('first_name', '')} {p.get('last_name', '')} <{p['email']}>"
    msg["To"], msg["Subject"] = to, hdr["Subject"]
    msg.set_content(body)
    resume = ROOT / p.get("resume", "resume.pdf")
    msg.add_attachment(resume.read_bytes(), maintype="application", subtype="pdf", filename=resume.name)
    with smtplib.SMTP_SSL(p.get("smtp_host", "smtp.gmail.com"), 465) as s:
        s.login(p["email"], pw)
        s.send_message(msg)
    c["sent"].append(dict(job=jid, to=to, date=TODAY, subject=hdr["Subject"]))
    save_contacts(c)
    st = jobs.load()
    j = st["jobs"][jid]
    j["notes"] = (j.get("notes", "") + f" | emailed {to} {TODAY}").strip(" |")
    jobs.save(st)
    jobs.render(st)
    print(f"Sent to {to}; logged in contacts.json and jobs.json notes.")


def cmd_setup():
    import getpass
    p = profile()
    print("Create a Gmail app password: https://myaccount.google.com/apppasswords (needs 2-step verification).")
    pw = getpass.getpass(f"App password for {p['email']} (input hidden): ").replace(" ", "")
    if pw:
        subprocess.run(["security", "add-generic-password", "-U", "-s", KC_SMTP, "-a", p["email"], "-w", pw], check=True)
        print("Saved to macOS Keychain.")
    key = getpass.getpass("Optional Hunter.io API key (https://hunter.io/api-keys), blank to skip: ").strip()
    if key:
        subprocess.run(["security", "add-generic-password", "-U", "-s", KC_HUNTER, "-a", "hunter", "-w", key], check=True)
        print("Saved Hunter key to Keychain.")
    key = getpass.getpass("Optional Brave Search API key (https://brave.com/search/api/, free tier), blank to skip: ").strip()
    if key:
        subprocess.run(["security", "add-generic-password", "-U", "-s", KC_BRAVE, "-a", "brave", "-w", key], check=True)
        print("Saved Brave key to Keychain.")


def cmd_contacts(company=None):
    c = load_contacts()
    for co, lst in sorted(c["contacts"].items()):
        if company and co.lower() != company.lower():
            continue
        for x in lst:
            print(f"{co[:22]:22} {x['email']:40} {x.get('name', '')[:20]:20} {x['source']}")
    print(f"\n{len(c['sent'])} emails sent so far")


if __name__ == "__main__":
    a = sys.argv[1:]
    if not a:
        sys.exit(__doc__)
    cmd, rest = a[0], a[1:]
    if cmd == "find" and rest:
        cmd_find(rest)
    elif cmd == "domain" and len(rest) == 2:
        c = load_contacts()
        c["domains"][rest[0]] = rest[1].lower().removeprefix("www.")
        save_contacts(c)
        print(f"{rest[0]} -> {rest[1]}")
    elif cmd == "add":
        kv = jobs.parse_kv(rest)
        if not {"company", "email", "source"} <= kv.keys() or not EMAIL.fullmatch(kv["email"]):
            sys.exit("need company=, a valid email= and source=")
        if BLOCKED.search(kv["company"] + kv["email"]):
            sys.exit("Company is blocked (blocked_companies).")
        c = load_contacts()
        print("added" if add_contact(c, kv["company"], kv["email"], kv["source"], kv.get("name", ""),
                                     kv.get("title", ""), kv.get("note", "")) else "already saved")
        save_contacts(c)
    elif cmd == "person" and len(rest) >= 2:
        cmd_person(rest[0], rest[1])
    elif cmd == "login":
        from playwright.sync_api import sync_playwright
        with sync_playwright() as pw:
            ctx = pw.chromium.launch_persistent_context(str(ROOT / ".browser_profile"), headless=False)
            pg = ctx.pages[0] if ctx.pages else ctx.new_page()
            pg.goto("https://www.linkedin.com/login")
            input("Log in to LinkedIn in the browser window, then press Enter here... ")
            ok = any(k["name"] == "li_at" for k in ctx.cookies("https://www.linkedin.com"))
            ctx.close()
        print("LinkedIn login saved." if ok else "Not logged in yet - try again.")
    elif cmd == "recruiters" and rest:
        cmd_recruiters(rest[0], "--no-linkedin" not in rest)
    elif cmd == "linkedin" and len(rest) >= 2:
        cmd_li_connect(rest[0], [r for r in rest[1:] if not r.startswith("--")], "--send" in rest)
    elif cmd == "auto" and rest:
        cmd_auto(rest[0], rest[1:])
    elif cmd == "contacts":
        cmd_contacts(rest[0] if rest else None)
    elif cmd == "lookup" and rest:
        cmd_lookup(" ".join(rest))
    elif cmd == "draft" and rest:
        cmd_draft(rest[0], rest[1:])
    elif cmd == "send" and rest:
        cmd_send(rest[0], rest[1:])
    elif cmd == "setup":
        cmd_setup()
    else:
        sys.exit(__doc__)
