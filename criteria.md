# Job Criteria

Two layers:
1. **Prefilter** (the `prefilter` block below): `jobs.py` applies it automatically. Python regexes, case-insensitive. A job is kept only if it matches `title_include`, does not match `title_exclude`, and its location matches `location_include`. Jobs whose description states a minimum of more than `max_years` years are also dropped.
2. **Judgment** (everything else here): Claude applies it when reviewing new jobs.

```prefilter
max_years: 1.5
title_include: engineer|developer|\bsde\b|software|backend|platform|infrastructure|graduate|\bintern\b
title_exclude: sales|solutions|support|account|manager|director|head of|\bvp\b|principal|(?<!technical )staff|lead|architect|senior|\bsr\.?\b|distinguished|designer|hardware|silicon|firmware|embedded|\bios\b|android|professional services|customer|field|recruit|\bhr\b|data scientist|forward deployed|intermediate|mid.level|\bii\b(?!.*\[early\])|\biii\b|\biv\b|engineer [234]\b|vice president|\bavp\b|\bsre\b|site reliability|reliability engineer|\btest|\bqa\b|quality (?:assurance|engineer)|\bsdet\b|in test\b|validation|verification
company_exclude: ^(?:canonical|barclays)\b
search_company_exclude: \b(?:infosys|tcs|tata consultancy|wipro|hcl|tech mahindra|cognizant|capgemini|accenture|ltimindtree|mphasis|birlasoft|ust|ntt data|hexaware|persistent systems|zensar|coforge|virtusa|ascendion|artech|edurun|talentrabbit|technogen|huntingcube|scoutit|jobgether|flexiple|crossover|turing|randstad|teksystems|adecco|quess|innovative information|data eminence|madgeek|vayuz|idx|bristlecone|exl|genpact|iris software|sopra steria|nagarro|mindtree|kpit|cyient|sonata|mastek|happiest minds|3i infotech|niit|rarr|recruit\w*|staffing|consult\w*|talent\w*|hiring|jobs|careers|placement\w*|manpower|solutions pvt)\b
location_include: india|bengal|bangalore|pune|mumbai|hyderabad|delhi|gurgaon|gurugram|noida|chennai|apac|asia|anywhere|worldwide|global|^remote$|^remote remote$
```

`search_company_exclude` applies only to the "LinkedIn search: …" keyword boards (matched against the employer name): IT-services firms, staffing agencies and job reposters, which flood keyword searches and pay below the 15 LPA floor. Product companies found there are still reviewed.

## Profile
- Based in Pune, India. 2025 B.E. Computer Engineering grad.
- Associate Software Developer at Finarkein (fintech, Account Aggregator data platform) since Sep 2025 (~14 months full-time): Spring WebFlux APIs, Kafka event-driven microservices, Doc Parser service (3 vendors behind one API), UUIDv7 partitioning, Liquibase migrations.
- Internships: PayU (Jul–Aug 2025, PHP→Spring Boot migration), Harmony (Feb–Jun 2025, Kubernetes/AWS/CI/CD, Redis), ZenStudy (Dec 2024–Jan 2025, REST APIs + DRM for video streaming).
- Projects: Provena (MCP memory layer for AI agents: FastAPI, Postgres/pgvector, Docker), CollabBoard (WebRTC, WebSockets).
- Competitive programming: ICPC regionalist x2, Codeforces Expert, CodeChef 5*.

## Experience rule (strict)
Only jobs open to **≤ 1–1.5 years** of experience. Skip anything asking 2+ years, even with a perfect stack match.
- When no number is stated, skip it if the role signals seniority: "Intermediate"/"II"/mid-level titles, "mentor junior engineers", "lead technical projects", "proven track record", "extensive experience". Read the whole description, since requirements like "Exp: 5 - 10yrs" can sit in the header.

## Tiers
- **Strong**: explicitly new-grad, junior or early-career (or a range starting at 0–1 years), with backend/platform/infra/AI-agents stack overlap.
- **Good**: no years stated and no seniority signals, with backend/platform/infra overlap.
- **Stretch**: new-grad friendly but a different area (kernel, systems C/C++, frontend-heavy).
- **Skip**: 2+ years asked, seniority signals, US/EU-only work authorization, ML research, ops/IT, non-engineering.

## Preferences
- Excluded companies (user, 2026-10-06): Barclays, Canonical. Their boards are under "Excluded by user" in companies.md and aren't fetched; jobs from aggregators (HN, Himalayas, Remotive) are titled "Company: Role" and dropped by `company_exclude`. Never add their jobs.
- No testing roles (user, 2026-10-09): QA, SDET, test/automation-test, quality, validation and verification titles are excluded by the title prefilter; also skip in review when the description is mainly testing.
- No SRE / site-reliability roles (user, 2026-10-07); excluded by the title prefilter.
- Google jobs are fetched at Google's own "Early" level and tagged `[Early]`; the `ii` exclusion skips tagged titles because Google's "Software Engineer II" is its entry level (min. 1 year).
- Minimum pay (user, 2026-10-06): skip roles whose estimated salary range starts below 15 LPA.
- Prefer backend, distributed systems, platform, and AI-agent/MCP tooling roles.
- Remote-worldwide roles must actually allow India (check the description for country restrictions).
