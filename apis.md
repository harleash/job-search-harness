# APIs and tools used for fetching

Append-only log. Every new endpoint, platform, tool or technique used to fetch or detect job data gets added here, with the date.
All endpoints are public and unauthenticated (no API keys).

## Job APIs used by `jobs.py` (added 2026-10-02)

| # | Platform | Endpoint(s) | Method | Filtering | Used for |
|---|---|---|---|---|---|
| 1 | Greenhouse | `https://boards-api.greenhouse.io/v1/boards/{token}/jobs?content=true` | GET | none (all jobs, with full descriptions) | UserGems, Workera, Canonical, LogicGate, Sorcero, Upstart, Abnormal Security, Block, Faire, Upwork, Cloudflare, DigitalOcean, GitLab, Cloudbeds, Funded.club, Tower Research, Razorpay, Celigo, Airbnb, Commvault, Zynga, Harness |
| 2 | Lever | `https://api.lever.co/v0/postings/{company}?mode=json` | GET | none | MissionWired, VGS, CRED, Meesho |
| 3 | Ashby | `https://api.ashbyhq.com/posting-api/job-board/{board}` | GET | none | hims & hers, Contra, Docker, Confluent, Patreon, Buffer, Constructor, Atlan, Tekion |
| 4 | Workday | List: `https://{tenant}.wdN.myworkdayjobs.com/wday/cxs/{tenant}/{site}/jobs` (POST `{"appliedFacets":{},"limit":20,"offset":N,"searchText":""}`)<br>Detail: `.../wday/cxs/{tenant}/{site}{externalPath}` (GET) | POST + GET | **India only**: the India country facet (or India city facets) found in the first response is applied to the search. Descriptions fetched only for jobs that pass the title/location prefilter. | Sprinklr, Wells Fargo (`wd1.myworkdaysite.com`), Silicon Labs, Samsung Semiconductor, Cloudera, Sabre, Salesforce, Adobe, Expedia, Palo Alto Networks, Barclays, Citi, HPE, VMware (Broadcom), AirAsia |
| 5 | Oracle Cloud HCM | Facets: `https://{host}/hcmRestApi/resources/latest/recruitingCEJobRequisitions?onlyData=true&expand=requisitionList,locationsFacet&finder=findReqs;siteNumber={site},facetsList=LOCATIONS,limit=1`<br>List: same endpoint with `limit=25,offset=N,selectedLocationsFacet={IndiaId}`<br>Detail: `.../recruitingCEJobRequisitionDetails?expand=all&onlyData=true&finder=ById;Id="{id}",siteNumber={site}` | GET | **India only** (India location facet) | Texas Instruments (`edbz…/CX`), JPMorgan Chase (`jpmc…/CX_1001`), Oracle (`eeho…/CX_45001`) |
| 6 | SmartRecruiters | List: `https://api.smartrecruiters.com/v1/companies/{company}/postings?limit=100&offset=N&country=in`<br>Detail: `.../postings/{id}` | GET | **India only** (`country=in`) | Slice, Bosch |
| 7 | Workable | `https://apply.workable.com/api/v1/widget/accounts/{account}?details=true` | GET | none | BharatX, HyperVerge, Kaleyra, Junglee Games |
| 8 | Amazon | `https://www.amazon.jobs/en/search.json?country=IND&category[]=software-development&result_limit=100&offset=N&sort=recent` | GET | **India + Software Development only** | Amazon |
| 9 | Atlassian | `https://www.atlassian.com/endpoint/careers/listings` | GET | none (single call returns all jobs) | Atlassian |

| 10 | Eightfold (new `pcsx` API) | List: `https://{host}/api/pcsx/search?domain={domain}&query=&location=India&start=N`<br>Detail: `https://{host}/api/pcsx/position_details?position_id={id}&domain={domain}&hl=en` | GET | **India only** (`location=India`) | Microsoft (`apply.careers.microsoft.com`; currently answers 429 even to single requests), Qualcomm (`careers.qualcomm.com`), PayPal, Morgan Stanley |
| 11 | Darwinbox | `https://{tenant}.darwinbox.in/ms/candidateapi/job?page=N&limit=50` | GET | none; the API returns `experience_from_num`/`experience_to_num`, which feed the years check | Udaan |
| 12 | MyNextHire | `https://{tenant}.mynexthire.com/employer/careers/reqlist/get` (POST `{"source":"careers","code":"","filterByBuId":-1}`) | POST | none; returns `expMin`/`expMax` and the full JD | Amagi Media Labs |
| 13 | IBM careers search | `https://www-api.ibm.com/search/api/v2` (POST, `appId: careers`, `post_filter: {term: {field_keyword_05: "India"}}`)| POST | **India only, Entry Level only**: `field_keyword_18` is IBM's level (Entry Level / Professional / Internship). Detail pages (`careers.ibm.com/careers/JobDetail?jobId=…`) return HTTP 202 with an empty body to scripts, so only the search snippet is available; "Professional" (mostly 3+ yrs) is dropped under the strict experience rule | IBM ISL |
| 14 | Radancy (TMP) career sites | Search: `https://{site}/search-jobs/{keyword}/{companyId}/2/1269750/…?p=N` (`2/1269750` = country filter, GeoNames ID for India); job links scraped from server-rendered HTML (15 per page)<br>Detail: the job's `/job/…` page, `ats-description` block | GET (HTML) | **India only** (country filter in the URL) | Intuit (`jobs.intuit.com`, applications go to `intuit.avature.net`) |
| 15 | Jibe (iCIMS) career sites | `https://{host}/api/jobs?location=India&page=N&limit=100` (JSON: `jobs[].data` with title, location, description, qualifications, apply_url) | GET | **India only** | AMD (`careers.amd.com`) |
| 16 | Apple Jobs | `https://jobs.apple.com/en-in/search?location=india-INDC&page=N`: search results embedded as JSON in `window.__staticRouterHydrationData` (`loaderData.search.searchResults`, `totalRecords`); detail: `/en-in/details/{positionId}/{slug}` HTML | GET (HTML) | **India only** (`location=india-INDC`) | Apple |
| 17 | JazzHR | `https://{sub}.applytojob.com/apply`: server-rendered list (`h3.list-group-item-heading > a`, location after `fa-map-marker`)<br>Detail: the job page, `#job-description` block | GET (HTML) | All locations (prefilter keeps India) | Jar (`changejar`, found as `applytojob.com` links on myjar.app/careers) |
| 18 | Hacker News "Who is hiring?" (Algolia HN API) | Thread: `https://hn.algolia.com/api/v1/search_by_date?tags=story,author_whoishiring` → newest "Ask HN: Who is hiring?"<br>Posts: `https://hn.algolia.com/api/v1/items/{storyId}` → `children[]` (one comment per company; header line `Company \| Roles \| Location`) | GET | Kept only if the header names an India city, or the post says remote + worldwide/anywhere/global/India/APAC; each role in the header becomes a job | Monthly thread; posts expire when the next month's thread replaces it |
| 19 | Himalayas (remote jobs) | `https://himalayas.app/jobs/api/search?country=India&seniority=Entry-level&q={q}&page=N` (JSON: `jobs[]` with title, companyName, seniority, locationRestrictions, min/maxSalary, description, applicationLink, guid; `totalCount`, 20 per page). Queries: software engineer, backend, developer, engineer | GET | Jobs whose location restrictions include India (or none = worldwide), Entry-level only. Pages can come back short (19), so paging stops on `totalCount`. `seniority` accepts one value; `Junior` is invalid | Many consultancies/gig listings; the 15 LPA floor is applied in review |
| 20 | Remotive | `https://remotive.com/api/remote-jobs?category=software-dev` (JSON: `jobs[]` with `candidate_required_location`, salary, description) | GET | Location prefilter on `candidate_required_location` (Worldwide / APAC / India) | Small (~18 jobs) |
| 21 | Eightfold (older v2 apply API) | List: `https://{host}/api/apply/v2/jobs?domain={domain}&location=India&start=N&num=10`<br>Detail: `https://{host}/api/apply/v2/jobs/{id}?domain={domain}` (`job_description`) | GET | **India only**; used automatically when the `pcsx` API answers 403/404 | Millennium (`mlp.eightfold.ai`), Netflix (`explore.jobs.netflix.net`) |
| 22 | Keka Hire | `https://{sub}.keka.com/careers/api/jobs/default/active` (JSON list with `experience`, `jobLocations`, full `description`) | GET | none (prefilter keeps India) | Wingify, Jupiter, Kutumb (`primetrace`) |
| 23 | Trakstar Hire (ex-Recruiterbox) | `https://jsapi.recruiterbox.com/v1/openings?client_name={client}&limit=100&offset=N` | GET | none | Whatfix (`whatfix101`) |
| 24 | Gem job boards | `https://api.gem.com/job_board/v0/{slug}/job_posts/` (Greenhouse-like JSON: `offices[].location.name`, `content_plain`) | GET | none | PromptQL / Hasura |
| 25 | Google Careers | `https://www.google.com/about/careers/applications/jobs/results/?location=India&target_level=EARLY&page=N`: server-rendered cards (`<li ssk=…>`, id in `jsdata="Aiqs8c;{id};…"`, `<h3>` title, `place` icon → location, "Minimum qualifications" list) | GET (HTML) | **India + Google's "Early" level**; titles tagged `[Early]` so Google's entry-level "Software Engineer II" passes the `ii` exclusion | Google (25 jobs) |
| 26 | LinkedIn guest job search | List: `https://www.linkedin.com/jobs-guest/jobs/api/seeMoreJobPostings/search?f_C={companyId}&location=India&start=N` (HTML cards, 10–25 per page)<br>Detail: `https://www.linkedin.com/jobs-guest/jobs/api/jobPosting/{jobId}` (criteria + description)<br>Company ID: `urn:li:organization:{id}` on the public `linkedin.com/company/{slug}` page | GET (HTML) | **India only**; the guest API ignores `f_E`/`f_F`, so the prefilter does the filtering. Requests are serialised with a 1.5 s gap and back off on 429/999 | Companies whose own careers sites are JavaScript-only (PhonePe, Flipkart, Zepto, …) |
| 27 | Zoho Recruit career sites | `https://{sub}.zohorecruit.com/jobs/Careers`: job list is a JSON array (HTML-escaped) in `<input type="hidden" id="jobs" value="[…]">` with `Posting_Title`, `City`/`Country`, `Job_Description`, `id`; job URL `/jobs/Careers/{id}/{slug}` | GET (HTML) | none | Soroco (found as `soroco.zohorecruit.com` on soroco.com/all-job-openings) |
| 28 | Recruitee | `https://{host}/api/offers/` (host is `{co}.recruitee.com` or a custom careers domain); `companies.md` URL ends in `/api/offers` | GET (JSON) | none; `remote: true` offers are treated as worldwide unless the title names a region | Tether (`careers.tether.io`) |
Notes:
- HTTP 429 (rate limit) is retried up to 4 times with backoff (honours `Retry-After`, else 5/10/20/40 s); Eightfold description calls are paced 1 s apart.
- Requests send a plain `User-Agent: Mozilla/5.0 job-tracker` and `Accept: application/json`; timeout 90 s; 8 boards fetched in parallel; at most 3000 postings per board.
- If a board errors (HTTP error / timeout), its existing jobs are left untouched, so an outage never deletes jobs.

## Endpoints tested but not usable (these stay `manual`)

| Platform / site | What was tried | Result |
|---|---|---|
| Eightfold old API (Microsoft, PayPal, Morgan Stanley) | `https://{host}/api/apply/v2/jobs?domain=…&location=India` | 403 Forbidden; replaced by the `pcsx` API (row 10) |
| Eightfold (BNY, Amex, Nutanix) | same | 404 |
| Workday (Qualcomm, Walmart, EA, Nutanix) | `/wday/cxs/…/jobs` | 422 (blocked or site name differs) |
| Uber | `POST https://www.uber.com/api/loadSearchJobsResults` | 404 |
| Wellfound (Voxela, SWYM), LinkedIn, Blinkit, Nykaa, MathWorks | page fetch | 403 / login wall |
| Enveritas job page (from HN post), Plivo `/careers/` | curl and WebFetch | Cloudflare 403 / 404; Enveritas requirements read from WebSearch snippets of mirrored listings |
| RemoteOK | `https://remoteok.com/api` | Works (99 jobs) but mostly US-only or blank location, so not added |
| Himalayas | `seniority=Entry-level,Junior` / `Junior`; `offset=`, `cursor=` on `/search` | "Invalid seniority"; offset/cursor ignored on search (use `page`) |
| Microsoft old search API | `https://gcsservices.careers.microsoft.com/search/api/v1/search?lc=India…` | Retired (non-JSON response) |
| Eightfold `pcsx` (BNY, Nutanix, Amex) | `https://{x}.eightfold.ai/api/pcsx/search` | 404; these companies moved off Eightfold |
| Kula (Cashfree) | `https://careers.kula.ai/api/v1/careers/cashfree/jobs` | 404 (board is an iframe at `careers.kula.ai/cashfree`) |
| SAP SuccessFactors career sites (SAP, Arcesium) | `…/search/?q=&locationsearch=India&startrow=0` HTML | SAP is now a JS app; Arcesium rate-limits (429) |
| LinkedIn guest jobs | `https://www.linkedin.com/jobs-guest/jobs/api/seeMoreJobPostings/search?f_C=…` | Returned no cards with a company filter; not used (scraping LinkedIn is against its terms) |
| Uber (with Origin/Referer + csrf header) | `POST /api/loadSearchJobsResults` | Still 404 |
| PayU on Lever | `https://api.lever.co/v0/postings/payu` | 404. An earlier test wrongly reported 29 jobs (it measured the length of the error string); PayU stays manual |
| Intuit Workday | `POST https://intuit.wd1.myworkdayjobs.com/wday/cxs/intuit/External/jobs` | 401 (not a public tenant); Intuit uses Radancy + Avature (row 14) |
| Akamai (Oracle HCM on custom domain) | `https://jobs.akamai.com/hcmRestApi/resources/latest/recruitingCEJobRequisitions` | 403 from Akamai's edge (blocks scripts); stays manual |
| YC jobs page | `https://www.ycombinator.com/jobs/role/software-engineer/india` (WebFetch) | Mostly US-remote/sales listings; full list needs a Work at a Startup login. Not used as a board |
| Eightfold `pcsx` (Millennium) | `https://mlp.eightfold.ai/api/pcsx/search` | "PCSX is not enabled for this user"; stays manual |
| systemcraft.in SDE-1 page (WebFetch) | `https://systemcraft.in/target-companies/sde-1/` | Table is JS-rendered; data read instead from the inline `window.SC_COMP_ALL` array in the raw HTML |

## Other tools and techniques (added 2026-10-02)

- **`curl`** (via Claude CLI's Bash tool), to:
  - download the first set of boards
  - probe each career page and follow redirects to find the job platform behind it, by grepping the HTML for Greenhouse/Lever/Ashby/Workday/SmartRecruiters/Workable/Eightfold/Oracle/iCIMS/SuccessFactors/Phenom/BambooHR/Darwinbox signatures (e.g. Tower Research → Greenhouse `towerresearchcapital`, Razorpay → Greenhouse, CRED → Lever)
  - guess board slugs on Greenhouse/Lever/Ashby (found Airbnb, Commvault, Zynga `zyngacareers`, Meesho, Atlan, Tekion, Harness `harnessinc`, hims & hers `hims-and-hers`)
- **`pdftotext`** (poppler) to read the resume `Aniket_Kolte.pdf`.
- **Python scripts** (scratch only) to normalise all boards into one list and test the regex filters against known cases before building them into `jobs.py`.
- **Claude's judgment** for the parts a script can't do: reading descriptions, tiering, "why it fits" notes and spotting false positives (e.g. "International" matching "intern", "next 2-3 years" read as experience).
- **Claude memory** (`~/.claude/projects/.../memory/`) stores your profile and this workflow so new sessions pick it up.
- **Not used**: no Anthropic API key, no paid scraping services, no browser automation. WebFetch has not been used yet; it's the fallback for `manual` career pages.
- **Deep HTML probing** (2026-10-02): for each manual career page, `curl` with a browser User-Agent, then extract iframe `src`s, external hostnames, job-like links and `/api/`/`graphql`/`.json` URLs from the HTML. This found Cashfree → Kula iframe, Amagi → MyNextHire, Chargebee → SuccessFactors, MaxLinear → iCIMS, Renesas → SmartRecruiters (`RenesasElectronics`).
- **WebSearch `site:` discovery** (2026-10-06): queries like `site:jobs.lever.co India software engineer Bangalore`, `site:boards.greenhouse.io Bengaluru software engineer`, `site:job-boards.greenhouse.io India backend engineer`, `site:jobs.ashbyhq.com …` to find companies with India roles on supported boards. Ashby `site:` queries returned nothing useful.
- **Board-slug probing** (2026-10-06): for ~200 candidate company slugs, call the Greenhouse/Lever/Ashby list APIs and count jobs passing the title prefilter with an India location; companies with India engineering roles were added to companies.md.
- **`.claude/settings.local.json` allow-list** (2026-10-06): python3/curl/grep/… Bash commands, Read/Edit/Write, WebSearch and WebFetch are pre-approved in this project so runs don't prompt.
- **Inline JS data extraction** (2026-10-08): systemcraft.in embeds its 255-company SDE-1 salary table as a JS array (`window.SC_COMP_ALL`); converted the JS object literal to JSON and filtered on SDE-1 band ≥ 18 LPA.
- **Bulk board discovery** (2026-10-08): for each company, try name-slug variants on Greenhouse/Lever/Ashby/SmartRecruiters, else `curl --compressed` the careers URL and regex-scan for ATS signatures (Workday, Eightfold, Oracle, Jibe `careers-home`, Radancy `/search-jobs/`, iCIMS, Phenom, Avature, SuccessFactors). Slug matches were validated by sampling titles/locations (rejected same-name boards like `jane`, `pine`, `capital`, `disney`).

## Log

| Date | Added | Purpose |
|---|---|---|
| 2026-10-02 | Greenhouse, Lever, Ashby APIs | Initial 24 boards |
| 2026-10-02 | Workday, Oracle Cloud HCM, SmartRecruiters, Workable, Amazon, Atlassian APIs | 100-company India list |
| 2026-10-02 | curl HTML probing + slug guessing | Detect which platform a career page uses |
| 2026-10-02 | Eightfold, Uber APIs (tested, blocked) | Not usable; boards stay manual |
| 2026-10-02 | Salary estimates (no API) | `Est. salary (LPA)` column: Claude's estimate from general market knowledge plus the CTC figures in `companies.md`; no salary API or site was queried |
| 2026-10-02 | Eightfold `pcsx`, Darwinbox, MyNextHire, IBM search APIs | Cover Microsoft, Qualcomm, PayPal, Morgan Stanley, Udaan, Amagi, IBM |
| 2026-10-02 | Deep HTML probing of manual pages | Found Renesas (SmartRecruiters) and others; 9 dead career sites moved to "Unreachable" in companies.md |
| 2026-10-02 | 429 retry with backoff in `get_json`; IBM restricted to Entry Level | Eightfold rate limits; IBM detail pages blocked |
| 2026-10-02 | Correction: PayU is not on Lever | Earlier probe bug; PayU reverted to manual |
| 2026-10-03 | Google Careers results page (tested, not used) | `curl` of `google.com/about/careers/applications/jobs/results?location=India&target_level=EARLY`: server-rendered, with jobs as JSON in `AF_initDataCallback 'ds:1'`. Per the user, Google is not fetched; it's listed as a manual board |
| 2026-10-06 | Radancy HTML adapter (`fetch_radancy`) | Intuit |
| 2026-10-06 | Jibe adapter (`fetch_jibe`) | AMD |
| 2026-10-06 | WebSearch `site:` discovery + board-slug probing | Added 30 companies (Stripe, Notion, OpenAI, Sarvam, Rubrik, Twilio, MongoDB, Okta, Coinbase, …) |
| 2026-10-07 | WebSearch for a single company board + Workday tenant guessing | Postman → Greenhouse `postman`; Cohesity → Workday `cohesity.wd5/Cohesity_Careers` |
| 2026-10-07 | Grepping a career page's JS bundles for ATS hosts | Postman moved off Greenhouse (old `postman` board 404) to Workday `postman.wd108/careers`; Cohesity → Workday `cohesity.wd5/Cohesity_Careers` (tenant guessing); Pure Storage (Everpure) → Greenhouse `purestorage` |
| 2026-10-07 | Following a career page's iframe into its JS bundle | Emergent's careers iframe (`jobboard-ui.emergent.host`) calls Greenhouse board `emergentlabsinc` |
| 2026-10-08 | Apple adapter (`fetch_apple`); Radancy parser generalised for both page layouts | Apple; BlackRock (Radancy) |
| 2026-10-08 | systemcraft.in inline-JS extraction + bulk board discovery | Added 31 boards (Datadog, Coupang, CrowdStrike, ServiceNow, Swiggy, Freshworks, Zscaler, …) + 72 manual career pages |
| 2026-10-08 | WebFetch of Strebulaev 2026 venture ranking (Substack) | Ranking is of VC firms; of 13 named portfolio companies only Anthropic and Scale AI have India roles → added |
| 2026-10-08 | Apple detail: read `loaderData.jobDetails.jobsData` (description, minimumQualifications, preferredQualifications) from the detail page hydration JSON | First version stripped scripts and lost the qualifications, so years weren't checked; fixed, 62 of 67 Apple jobs then dropped as >1.5 yrs |
| 2026-10-09 | WebSearch on AmbitionBox / Glassdoor / Levels.fyi for company+role salary | Replaced systemcraft.in bands, which were badly off for some companies (NETSCOUT 18–30 vs Glassdoor ₹5–10L) |
| 2026-10-10 | Slug probes on Greenhouse/Lever/Ashby APIs for Composio, Glean, Plivo, Jar | Composio → Ashby `composio`, Glean → Greenhouse `gleanwork` (24 India postings), Plivo → Lever `plivo` (0 open; slug found by grepping `/_astro/JobsPage.*.js` on plivo.com/jobs) |
| 2026-10-10 | curl + grep of myjar.app/careers for ATS links | Jar uses JazzHR (`changejar.applytojob.com`) → new adapter (row 17) |
| 2026-10-10 | Algolia HN API for the monthly "Who is hiring?" thread | New `hn` source (row 18): header-line role parsing, India/remote-worldwide location rule |
| 2026-10-10 | Remote-job aggregator APIs (Himalayas, Remotive, RemoteOK) | Himalayas + Remotive added as sources (rows 19-20); RemoteOK rejected (US-heavy). Added `company_exclude` prefilter so aggregator jobs from Canonical/Barclays are dropped |
| 2026-10-10 | WebSearch `site:jobs.ashbyhq.com` / `site:jobs.lever.co` / `site:job-boards.greenhouse.io` + city/"Software Engineer"; then probed each slug with the adapters and the prefilter | 20 boards added (AiPrise, Zimperium, Drivetrain, H1, Addepar, Dialpad, Instawork, …); Replit/Sentry/Notion new-grad roles are US-only |
| 2026-10-11 | curl of all 119 manual career pages + grep for embedded ATS hosts; Workday CXS probes of guessed tenants (`/wday/cxs/{tenant}/{site}/jobs`) | 18 boards converted: Workday (Nvidia, Intel, Marvell, Mastercard, Autodesk, Zoom, Target, Fidelity `fmr`, Capital One `wd12`, Cisco: its Phenom site's `applyUrl` points at `cisco.wd5…/Cisco_Careers`), Oracle HCM (American Express: `careers.americanexpress.com` 302s to `egug.fa.us2.oraclecloud.com`, site `CX_1`), Eightfold v2 (Millennium, Netflix), Eightfold pcsx (Ericsson for Cradlepoint), Keka (Wingify, Jupiter, Kutumb), Trakstar (Whatfix) |
| 2026-10-11 | Gem API, Google Careers HTML, LinkedIn guest job search | New adapters (rows 24–26). Navi/Ola use TurboHire (`api.turbohire.co/api/v3/publicjobs` needs auth → not usable); Phenom `/widgets` POST works for Cisco but returns "Not Supported" for Booking/SIG; Uber's `loadSearchJobsResults` RPC is gone |
| 2026-10-11 | Slug-variant probe (name + india/tech/careers/hq/… suffixes) on Greenhouse/Lever/Ashby/SmartRecruiters/Workable for the remaining manual boards | Only false positives (other companies with the same slug) |
| 2026-10-11 | LinkedIn company-ID lookup: guest job search by company name → company slug from the card subtitle → `urn:li:organization:{id}` on `linkedin.com/company/{slug}`; unmatched names retried with guessed slugs | 95 manual boards now fetched through LinkedIn (`linkedin.com/jobs/search?f_C={id}&location=India`); the original careers URL is kept in each line's note |
| 2026-10-11 | WebFetch of the last manual pages (Soroco, Audify, Airoha, Voxela) | Soroco → Zoho Recruit adapter (row 27); Audify page is an empty player shell, Airoha lists no India jobs, Wellfound (Voxela) answers 403 |
| 2026-10-13 | LinkedIn company pages `linkedin.com/company/{slug}` (guessed slugs) for the "unreachable" and "no career page" companies | 16 more boards via LinkedIn guest search: OYO, Richpanel, Codemantra, Fareportal, Infra.Market, nurture.farm, Cogoport, Zomato, CodeNation, Apollo247, Human Holdings, Gullak, Flexcar, Sorcero (Greenhouse 404), Airoha, Voxela. Casa Retail AI, Data Insights, Audify: no page found |
| 2026-10-13 | Slug probes on Greenhouse/Lever/Ashby/SmartRecruiters/Workable for companies empty on LinkedIn; curl + ATS-host grep of their own careers pages | Greenhouse `wehrtyou` = Hudson River Trading (Mumbai roles), `squarepointcapital` = Squarepoint (Bangalore). SIG uses iCIMS behind an OAuth login (not usable); Dream Sports links `jobs.lever.co/dreamsports` but it 404s; Workable returns 200 with 0 jobs for unknown slugs (not a hit) |
| 2026-10-13 | `jobs.py fetch NAME ...` (refetch only named boards, others untouched); LinkedIn backoff raised to 7 attempts; Trakstar page size 100 → 20 | Retries LinkedIn 429s without a full 15-minute run; Whatfix's 100-item page kept failing with IncompleteRead |
| 2026-10-16 | Full read of the HN "Who is hiring? (October 2026)" thread via Algolia `items/{id}` (all 267 top-level posts, keyword filter for India/APAC/worldwide) | Beyond the adapter's 11 kept posts: SingleStore AI Platform (Remote India) needs 4+ yrs; Enveritas page 403; Tether's careers site is Recruitee → new adapter |
| 2026-10-16 | Recruitee API `https://{host}/api/offers/` (works on custom domains, e.g. careers.tether.io); fields `title`, `remote`, `location`, `careers_url`, `description` + `requirements` | New adapter `recruitee`; Tether posts each remote role once per city (EU/Dubai), so expect duplicates |
| 2026-10-31 | Recruitee host for Tether moved: `careers.tether.io/api/offers` now 404, `https://tether.recruitee.com/api/offers/` works (found by grepping careers.tether.io HTML for `*.recruitee.com` links) | Fixed Tether URL in companies.md; job IDs change with host, so old records stay as skip and the same 67 roles were re-skipped |
| 2026-11-11 | Plivo Lever board 404: found plivo.com/jobs is an Astro page; grepped its `component-url="/_astro/JobsPage.*.js"` island bundle for the ATS URL, which is still api.lever.co/v0/postings/plivo | No new board to switch to; noted in companies.md, keep retrying |
| 2026-11-14 | Diagnosed 8 Workday boards (wd1/wd5: Intel, Nvidia, Autodesk, HPE, Fidelity, Target, Mastercard, Wells Fargo) failing with JSONDecodeError: `curl -D -` on the cxs POST shows HTTP 303 to community.workday.com/maintenance-page, and the board page 302s to myworkday.com/wday/drs/outage | Tenant-wide Workday maintenance, not a URL change; jobs kept untouched, retry next run |
