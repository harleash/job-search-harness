#!/usr/bin/env python3
"""Application assistant: opens reviewed jobs in a real browser, fills the form from profile.json, uploads the
resume and submits. Companies matching profile.json "blocked_companies" (e.g. your current employer) are never applied to.

Run with the project venv (Playwright lives there):
  .venv/bin/python apply.py queue                 # jobs eligible to apply (active, tier in apply_tiers, not applied)
  .venv/bin/python apply.py run [ID ...]          # fill each form, then ask before submitting
  .venv/bin/python apply.py run --auto [ID ...]   # submit without asking when every required field was filled
                                                  #   from profile.json and no CAPTCHA is shown
  .venv/bin/python apply.py run --limit N         # at most N jobs this run (default 10)
  .venv/bin/python apply.py mark ID               # record an application you submitted yourself

Auto-fill + submit: Greenhouse, Lever, Ashby. Every other platform (Workday, Oracle, SmartRecruiters, Eightfold, ...)
needs a candidate account, so it is 'assisted': the page opens, known fields are prefilled, you finish and confirm.
Unknown required questions are never guessed: you are asked in the terminal and may save the answer to profile.json.
CAPTCHAs, OTPs and logins are left to you in the browser. Do not run this while `jobs.py fetch` is running.
"""

import json
import re
import sys
import time
from datetime import date
from pathlib import Path

import jobs

ROOT = Path(__file__).resolve().parent
PROFILE = ROOT / "profile.json"
BROWSER_DIR = ROOT / ".browser_profile"
EVIDENCE = ROOT / ".applications"
TODAY = date.today().isoformat()

def _blocked():
    """Companies you must never apply to or contact (e.g. your current employer): profile.json "blocked_companies"."""
    try:
        rx = json.loads((Path(__file__).resolve().parent / "profile.json").read_text()).get("blocked_companies")
    except (OSError, ValueError):
        rx = None
    return re.compile(rx or r"(?!)", re.I)


BLOCKED = _blocked()
AUTO_PLATFORMS = ("greenhouse", "lever", "ashby")
DONE = ("applied", "interviewing", "offer", "rejected")
FOREIGN_WORK = re.compile(r"united states|\bu\.?s\.?a?\b|\buk\b|united kingdom|canada|europe|\beu\b|australia|"
                          r"singapore|germany|ireland|netherlands", re.I)

# (label regex, profile key). First match wins; profile "answers" are checked before these.
RULES = [
    (r"\bfirst name|given name", "first_name"),
    (r"\blast name|surname|family name", "last_name"),
    (r"preferred name", "first_name"),
    (r"^\s*(full |legal |your )?name\b", "full_name"),
    (r"e-?mail", "email"),
    (r"phone|mobile|contact number", "phone"),
    (r"linkedin", "linkedin"),
    (r"github", "github"),
    (r"portfolio|personal (web)?site|^website", "website"),
    (r"notice period|earliest start|when can you (start|join)", "notice_period"),
    (r"current (ctc|compensation|salary|pay)|current annual", "current_ctc"),
    (r"expected (ctc|compensation|salary|pay)|salary expectation|desired (salary|compensation)", "expected_ctc"),
    (r"years of (professional |relevant |total |work )?experience|how many years", "years_experience"),
    (r"current (company|employer|organi[sz]ation)|^\s*(company|organi[sz]ation)\s*\*?\s*$", "current_company"),
    (r"current (job )?(title|role|designation|position)", "current_title"),
    (r"(authori[sz]ed|eligible|legally (allowed|able)|right) to work", "work_authorized"),
    (r"sponsor", "needs_sponsorship"),
    (r"relocat", "willing_to_relocate"),
    (r"previously (worked|been employed)|ever (worked|been employed)|former employee", "previously_employed"),
    (r"how did you (hear|find|learn)|referral source|^\s*source\b", "heard_from"),
    (r"gender|\brace\b|ethnic|veteran|disabilit|hispanic|latino|pronoun|sexual orientation", "eeo_answer"),
    (r"university|school|college|institution", "school"),
    (r"degree|qualification", "degree"),
    (r"graduation (year|date)", "graduation_year"),
    (r"current (job )?(city|location)|where are you (based|located)|^\s*(city|location)\b", "location"),
    (r"^\s*country\b", "country"),
    (r"privacy|consent|i agree|acknowledge|terms|accurate", "consent"),
]

COLLECT_JS = r"""() => {
  const out = []; let i = 0;
  const txt = e => (e ? (e.innerText || e.textContent || '') : '').replace(/\s+/g, ' ').trim();
  for (const el of document.querySelectorAll('input, textarea, select')) {
    const t = (el.type || '').toLowerCase();
    if (['hidden', 'submit', 'button', 'image', 'reset', 'search'].includes(t)) continue;
    const r = el.getBoundingClientRect();
    if (t !== 'file' && t !== 'radio' && t !== 'checkbox' && (r.width === 0 || r.height === 0)) continue;
    if (el.disabled) continue;
    if (el.tabIndex === -1 && el.getAttribute('aria-hidden') === 'true') continue;  // react-select shadow input
    let label = '';
    if (el.id) label = txt(document.querySelector(`label[for="${CSS.escape(el.id)}"]`));
    if (!label && el.getAttribute('aria-labelledby'))
      label = el.getAttribute('aria-labelledby').split(' ').map(id => txt(document.getElementById(id))).join(' ');
    if (!label && el.closest('label')) label = txt(el.closest('label'));
    if (!label) label = el.getAttribute('aria-label') || '';
    let group = '';
    const fs = el.closest('fieldset');
    if (fs) group = txt(fs.querySelector('legend'));
    if (!group) {
      // try containers outermost-meaningful first: a bare closest() over all selectors would stop at the option's <li>
      for (const sel of ['.application-question', '[class*="question"]', '[class*="Field"]', '[class*="field"]', 'li']) {
        const c = el.closest(sel);
        const l = c && txt(c.querySelector('legend, .application-label, label, [class*="label"], [class*="Label"]'));
        if (l && l !== txt(el.closest('label'))) { group = l; break; }
      }
    }
    if (!label) label = group || el.placeholder || el.name || '';
    const q = (t === 'radio' || t === 'checkbox') && group ? group : label;
    const required = el.required || el.getAttribute("aria-required") === "true" || /[*✱]/.test(q);
    el.setAttribute('data-ja', String(i));
    const combo = el.getAttribute('role') === 'combobox';
    let value = el.value || '';
    if (combo && !value) {  // react-select: chosen value lives in a sibling element, not the input
      const inner = el.closest('[class*="input-container"]');
      const box = el.closest('[class*="value-container"], [class*="ValueContainer"]') || (inner && inner.parentElement);
      value = txt(box);
      if (/^(select|choose|search|type)\b[^]*$/i.test(value) && value.length < 40) value = '';  // placeholder
    }
    out.push({i, tag: el.tagName.toLowerCase(), type: t, name: el.name || '', label: label.slice(0, 300),
              q: q.slice(0, 300), required, value, checked: !!el.checked, combo,
              options: el.tagName === 'SELECT' ? [...el.options].map(o => o.text.trim()).filter(Boolean) : []});
    i++;
  }
  return out;
}"""

CAPTCHA_SEL = ('iframe[src*="recaptcha/api2/bframe"]:visible, iframe[src*="hcaptcha.com"][title*="challenge"]:visible, '
               'iframe[src*="challenges.cloudflare.com"]:visible')
SUBMIT_SEL = ('button:has-text("Submit application"), button:has-text("Submit Application"), '
              'button[type=submit]:has-text("Submit"), input[type=submit], button:has-text("Apply")')
CONFIRM = re.compile(r"thank you for (applying|your application|your interest)|application (has been |was )?"
                     r"(received|submitted)|we('ve| have) received your application|successfully submitted", re.I)


# ---------- profile & queue ----------

def load_profile():
    if not PROFILE.exists():
        sys.exit("profile.json missing: copy profile.example.json to profile.json and fill it in.")
    p = json.loads(PROFILE.read_text())
    p.setdefault("full_name", f"{p.get('first_name', '')} {p.get('last_name', '')}".strip())
    resume = ROOT / p.get("resume", "resume.pdf")
    if not resume.exists():
        sys.exit(f"resume not found: {resume}")
    p["_resume"] = str(resume)
    return p


def save_answer(question, answer):
    p = json.loads(PROFILE.read_text())
    key = re.sub(r"\s+", " ", question.replace("*", "")).strip()
    p.setdefault("answers", []).append({"match": re.escape(key), "answer": answer})
    PROFILE.write_text(json.dumps(p, indent=2, ensure_ascii=False) + "\n")


def is_blocked(jid, j):
    return bool(BLOCKED.search(" ".join([jid, j.get("company", ""), j.get("url", ""), j.get("board", "")])))


def platform(jid, j):
    parts = jid.split(":")
    kind = parts[0]
    if kind == "greenhouse" and len(parts) >= 3:
        return "greenhouse", f"https://boards.greenhouse.io/embed/job_app?for={parts[1]}&token={parts[2]}"
    url = j["url"].split("?")[0].rstrip("/")
    if kind == "lever" or "jobs.lever.co" in url:
        return "lever", url if url.endswith("/apply") else url + "/apply"
    if kind == "ashby" or "jobs.ashbyhq.com" in url:
        return "ashby", url if url.endswith("/application") else url + "/application"
    if g := re.search(r"greenhouse\.io/(?:embed/job_app\?for=)?([\w-]+)/jobs/(\d+)", j["url"]):
        return "greenhouse", f"https://boards.greenhouse.io/embed/job_app?for={g.group(1)}&token={g.group(2)}"
    return "assisted", j["url"]


def eligible(st, profile, ids=None):
    tiers = set(profile.get("apply_tiers", ["Strong", "Good"]))
    rows = []
    for jid, j in st["jobs"].items():
        if ids and not any(jid == i or jid.endswith(":" + i) for i in ids):
            continue
        if is_blocked(jid, j) or j["status"] in DONE or j.get("applied_on"):
            continue
        if not ids and (j["status"] != "active" or j.get("tier") not in tiers):
            continue
        rows.append((jid, j))
    order = {"Strong": 0, "Good": 1, "Stretch": 2}
    return sorted(rows, key=lambda r: (platform(*r)[0] not in AUTO_PLATFORMS, order.get(r[1].get("tier"), 9)))


def record(jid, plat, how):
    st = jobs.load()  # reload: never overwrite changes made since the run started
    j = st["jobs"][jid]
    j.update(status="applied", applied_on=TODAY)
    j["notes"] = (j.get("notes", "") + f" | applied {TODAY} via apply.py ({plat}, {how})").strip(" |")
    jobs.save(st)
    jobs.render(st)
    print(f"   recorded as applied: {jid}")


# ---------- form filling ----------

YES = {"yes", "y", "true"}
NO = {"no", "n", "false"}


def answer_for(field, p):
    q = field["q"] or field["label"]
    for a in p.get("answers", []):
        if re.search(a["match"], q, re.I):
            return a["answer"]
    for pat, key in RULES:
        if re.search(pat, q, re.I):
            if key in ("work_authorized", "needs_sponsorship") and FOREIGN_WORK.search(q):
                return None  # e.g. "authorized to work in the US": job-specific, ask
            if key == "consent":
                return "yes" if p.get("auto_consent") else None
            v = p.get(key)
            return None if v in (None, "") else str(v)
    return None


def pick_option(options, value):
    v = value.strip().lower()
    norm = lambda s: re.sub(r"[^a-z0-9]+", " ", s.lower()).strip()  # noqa: E731
    for o in options:  # "Decline to self-identify" == "Decline To Self Identify"
        if norm(o) == norm(v):
            return o
    if v in YES | NO:
        for o in options:
            if o.strip().lower().startswith("yes" if v in YES else "no"):
                return o
    for o in options:  # "India" -> "India +91" before "British Indian Ocean Territory"
        if v and o.strip().lower().startswith(v):
            return o
    for o in options:
        if v and re.search(r"\b" + re.escape(v) + r"\b", o, re.I):
            return o
    if "decline" in v:  # EEO wording varies: "Prefer not to say", "I don't wish to answer", ...
        for o in options:
            if re.search(r"decline|prefer not|do ?n.?t (wish|want)|not to (say|answer|disclose)", o, re.I):
                return o
    return None


def fill_field(page, f, value, p):
    loc = page.locator(f'[data-ja="{f["i"]}"]')
    t = f["type"]
    try:
        if t == "file":
            if re.search(r"cover", f["q"], re.I):
                if not p.get("cover_letter"):
                    return False
                loc.set_input_files(str(ROOT / p["cover_letter"]))
            else:
                loc.set_input_files(p["_resume"])
            return True
        if f["tag"] == "select":
            opt = pick_option(f["options"], value)
            if not opt:
                return False
            loc.select_option(label=opt)
            return True
        if t in ("radio", "checkbox"):
            if t == "checkbox" and value.lower() in YES and not f["checked"]:
                loc.check(force=True)
                return True
            if t == "radio" and pick_option([f["label"]], value):
                loc.check(force=True)
                return True
            return False
        if f["combo"]:
            page.keyboard.press("Escape")  # close any menu left open by the previous field
            loc.scroll_into_view_if_needed()
            loc.click(force=True)
            loc.press_sequentially(value, delay=40)
            page.wait_for_timeout(2000)  # async options (e.g. city autocomplete)
            opts = page.locator('[role="listbox"]:visible [role="option"], .select__option:visible')
            texts = [opts.nth(k).inner_text().strip() for k in range(min(opts.count(), 50))]
            opt = pick_option(texts, value)
            if not opt:  # never pick an arbitrary option
                page.keyboard.press("Escape")
                loc.fill("")
                return False
            opts.nth(texts.index(opt)).click(force=True)
            page.wait_for_timeout(300)
            return True
        if f["value"]:
            return True
        loc.fill(value)
        return True
    except Exception as e:  # noqa: BLE001 - one bad field must not abort the application
        print(f"   ! could not fill {f['q'][:60]!r}: {str(e).splitlines()[0][:100]}")
        return False


def fill_form(page, p):
    """Fill every field we can. Returns required questions still unanswered: [(question, [fields])]."""
    page.set_default_timeout(8000)  # a stuck widget must not stall the run for 30s per field
    for _ in range(2):  # second pass catches fields revealed by earlier answers
        fields = page.evaluate(COLLECT_JS)
        groups = {}
        for f in fields:
            key = (f["name"] or f["q"]) if f["type"] in ("radio", "checkbox") else f"#{f['i']}"
            groups.setdefault(key, []).append(f)
        for fs in groups.values():
            f0 = fs[0]
            if f0["type"] == "file":
                if f0["value"]:
                    continue  # already uploaded on the first pass
                if re.search(r"resume|cv", f0["q"] + f0["name"], re.I) or not any(
                        re.search(r"resume|cv", g["q"], re.I) for g in fields if g["type"] == "file"):
                    fill_field(page, f0, "", p)
                elif re.search(r"cover", f0["q"], re.I):
                    fill_field(page, f0, "", p)
                continue
            if f0["type"] in ("radio", "checkbox") and any(g["checked"] for g in fs):
                continue
            if f0["type"] not in ("radio", "checkbox") and f0["value"]:
                continue
            v = answer_for(f0, p)
            if v is None:
                continue
            if f0["type"] == "radio":
                for g in fs:
                    if pick_option([g["label"]], v) and fill_field(page, g, v, p):
                        break
            else:
                fill_field(page, f0, v, p)
        page.wait_for_timeout(500)
    return unanswered(page)


def unanswered(page):
    fields = page.evaluate(COLLECT_JS)
    out, seen = [], set()
    for f in fields:
        if not f["required"] or f["type"] == "file" and re.search(r"cover", f["q"], re.I):
            continue
        key = (f["name"] or f["q"]) if f["type"] in ("radio", "checkbox") else f"#{f['i']}"
        group = [g for g in fields if ((g["name"] or g["q"]) if g["type"] in ("radio", "checkbox")
                                       else f"#{g['i']}") == key]
        filled = any(g["checked"] for g in group) if f["type"] in ("radio", "checkbox") else bool(f["value"])
        if not filled and key not in seen:
            seen.add(key)
            out.append((f["q"] or f["label"] or f["name"], group))
    return out


def ask_user(page, missing, p):
    """Ask in the terminal for each unanswered required question. Returns False if the user skips the job."""
    for q, group in missing:
        f0 = group[0]
        opts = f0["options"] or ([g["label"] for g in group] if f0["type"] in ("radio", "checkbox") else [])
        print(f"\n   ? required: {q[:200]}")
        if opts:
            print("     options: " + " | ".join(o[:50] for o in opts[:15]))
        ans = input("     answer (blank = I'll fill it in the browser, 's' = skip this job): ").strip()
        if ans.lower() == "s":
            return False
        if not ans:
            continue
        if f0["type"] in ("radio", "checkbox"):
            ok = any(pick_option([g["label"]], ans) and fill_field(page, g, ans, p) for g in group)
        else:
            ok = fill_field(page, f0, ans, p)
        if ok and input("     save this answer for future applications? [Y/n] ").strip().lower() != "n":
            save_answer(q, ans)
            p.setdefault("answers", []).append({"match": re.escape(re.sub(r"\s+", " ", q.replace("*", "")).strip()),
                                                "answer": ans})
    return True


def wait_captcha(page):
    if page.locator(CAPTCHA_SEL).count():
        input("   CAPTCHA shown: solve it in the browser, then press Enter here... ")


def submit(page):
    btn = page.locator(SUBMIT_SEL).last
    btn.scroll_into_view_if_needed()
    btn.click()
    for _ in range(30):
        page.wait_for_timeout(1000)
        if page.locator(CAPTCHA_SEL).count():
            wait_captcha(page)
        body = page.inner_text("body")[:20000]
        if CONFIRM.search(body) or re.search(r"confirm|thank|success", page.url, re.I):
            return True
    return False


# ---------- commands ----------

def cmd_queue():
    p = load_profile()
    rows = eligible(jobs.load(), p)
    print(f"{len(rows)} jobs eligible (status=active, tier in {p.get('apply_tiers', ['Strong', 'Good'])}, blocked companies excluded)\n")
    for jid, j in rows:
        print(f"{platform(jid, j)[0]:11} {j.get('tier', ''):8} {j['company'][:20]:20} {j['title'][:55]:55} {jid}")


def cmd_mark(jid):
    st = jobs.load()
    m = [k for k in st["jobs"] if k == jid or k.endswith(":" + jid)]
    if len(m) != 1:
        sys.exit(f"ID {jid!r} matched {len(m)} jobs")
    if is_blocked(m[0], st["jobs"][m[0]]):
        sys.exit("Job is blocked (blocked_companies).")
    record(m[0], platform(m[0], st["jobs"][m[0]])[0], "manual")


def cmd_run(ids, auto, limit):
    from playwright.sync_api import sync_playwright

    p = load_profile()
    st = jobs.load()
    if ids:
        for i in ids:
            for jid, j in st["jobs"].items():
                if (jid == i or jid.endswith(":" + i)) and is_blocked(jid, j):
                    print(f"BLOCKED: {jid} - will not apply")
    rows = eligible(st, p, ids)[:limit]
    if not rows:
        sys.exit("Nothing to apply to. Review jobs first (jobs.py review / set status=active tier=...), "
                 "or run `apply.py queue`.")
    EVIDENCE.mkdir(exist_ok=True)
    print(f"{len(rows)} application(s) this run; mode: {'AUTO-SUBMIT' if auto else 'confirm each submit'}")
    with sync_playwright() as pw:
        ctx = pw.chromium.launch_persistent_context(str(BROWSER_DIR), headless=False, accept_downloads=False,
                                                    viewport={"width": 1280, "height": 900})
        page = ctx.pages[0] if ctx.pages else ctx.new_page()
        for n, (jid, j) in enumerate(rows, 1):
            if is_blocked(jid, j):  # defence in depth
                continue
            plat, url = platform(jid, j)
            print(f"\n[{n}/{len(rows)}] {j['company']} | {j['title']} | {j.get('tier')} | {plat}\n   {url}")
            try:
                page.goto(url, wait_until="domcontentloaded", timeout=45000)
                page.wait_for_timeout(2500)
                if plat == "assisted":
                    input("   Assisted: open the application in the browser (log in / start applying), "
                          "then press Enter to prefill... ")
                missing = fill_form(page, p)
            except Exception as e:  # noqa: BLE001
                print(f"   ! page error: {str(e).splitlines()[0][:150]}")
                missing = None
            shot = EVIDENCE / f"{jobs.safe(jid)}.png"
            if plat != "assisted" and missing is not None and not missing and auto:
                wait_captcha(page)
                page.screenshot(path=str(shot), full_page=True)
                ok = submit(page)
                if ok:
                    record(jid, plat, "auto")
                    continue
                print("   ! submit not confirmed")
            elif missing:
                if not ask_user(page, missing, p):
                    print("   skipped")
                    continue
            prompt = ("   Check the browser. [Enter]=submit now  m=I submitted it myself  s=skip  q=quit: "
                      if plat != "assisted" else "   Finish in the browser. m=I submitted it  s=skip  q=quit: ")
            c = input(prompt).strip().lower()
            if c == "q":
                break
            if c == "m":
                record(jid, plat, "manual")
            elif c == "" and plat != "assisted":
                try:
                    page.screenshot(path=str(shot), full_page=True)
                    if submit(page) or input("   Confirmation not detected. Did it submit? [y/N] ").lower() == "y":
                        record(jid, plat, "confirmed")
                except Exception as e:  # noqa: BLE001
                    print(f"   ! submit error: {str(e).splitlines()[0][:150]}")
            time.sleep(3)
        ctx.close()


if __name__ == "__main__":
    a = sys.argv[1:]
    if not a:
        sys.exit(__doc__)
    cmd, rest = a[0], a[1:]
    if cmd == "queue":
        cmd_queue()
    elif cmd == "run":
        lim = 10
        if "--limit" in rest:
            i = rest.index("--limit")
            lim = int(rest[i + 1])
            rest = rest[:i] + rest[i + 2:]
        cmd_run([r for r in rest if not r.startswith("--")], "--auto" in rest, lim)
    elif cmd == "mark":
        cmd_mark(rest[0])
    else:
        sys.exit(__doc__)
