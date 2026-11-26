# Job Criteria

Two layers:
1. **Prefilter** (the `prefilter` block below): `jobs.py` applies it automatically. Python regexes, case-insensitive. A job is kept only if it matches `title_include`, does not match `title_exclude`, and its location matches `location_include`. Jobs whose description states a minimum of more than `max_years` years are also dropped.
2. **Judgment** (everything else here): Claude applies it when reviewing new jobs.

```prefilter
max_years: 2.5
title_include: engineer|developer|\bsde\b|software|backend|platform|infrastructure|devops|cloud
title_exclude: sales|solutions|support|account|manager|director|head of|\bvp\b|principal|(?<!technical )staff|lead|architect|senior|\bsr\.?\b|distinguished|designer|hardware|silicon|firmware|embedded|\bios\b|android|professional services|customer|field|recruit|\bhr\b|data scientist|forward deployed|\biii\b|\biv\b|engineer [34]\b|\bintern\b|internship|graduate|new grad|fresher|trainee|apprentice|vice president|\bavp\b|\bsre\b|site reliability|reliability engineer|\btest|\bqa\b|quality (?:assurance|engineer)|\bsdet\b|in test\b|validation|verification
company_exclude: ^(?:canonical|barclays)\b
search_company_exclude: \b(?:infosys|tcs|tata consultancy|wipro|hcl|tech mahindra|cognizant|capgemini|accenture|ltimindtree|mphasis|birlasoft|ust|ntt data|hexaware|persistent systems|zensar|coforge|virtusa|ascendion|artech|edurun|talentrabbit|technogen|huntingcube|scoutit|jobgether|flexiple|crossover|turing|randstad|teksystems|adecco|quess|innovative information|data eminence|madgeek|vayuz|idx|bristlecone|exl|genpact|iris software|sopra steria|nagarro|mindtree|kpit|cyient|sonata|mastek|happiest minds|3i infotech|niit|rarr|recruit\w*|staffing|consult\w*|talent\w*|hiring|jobs|careers|placement\w*|manpower|solutions pvt)\b
location_include: india|bengal|bangalore|pune|mumbai|hyderabad|delhi|gurgaon|gurugram|noida|chennai|apac|asia|anywhere|worldwide|global|^remote$|^remote remote$
```

`search_company_exclude` applies only to the "LinkedIn search: …" keyword boards (matched against the employer name): IT-services firms, staffing agencies and job reposters, which flood keyword searches and pay below the 20 LPA floor. Product companies found there are still reviewed.

## Profile
Source: `NAMAN_RESUME_07_05_26.pdf`.
- Naman Damani, based in Pune, India. B.E. Information Technology, PICT (Jul 2024, CGPA 8.72).
- Software Engineer at UBS (Pune) since Aug 2024 (2 years 4 months full-time as of Nov 2026), FX derivatives / Principal Flow Trading:
  - Java Spring Boot backend features for the PFT FX derivatives system.
  - Monolith (RHEL) → microservices migration of ZFM adapters onto UBS's Kubernetes platform; active-active HA design (50/50 load, automatic failover) for Tier-1 trading.
  - Built monitoring services (ChatService → MS Teams alerts, BigPanda → incident tickets) end to end, including Azure App Service infra via Terraform.
  - Migrated a legacy service from on-prem to Azure App Service with Terraform-provisioned alert rules; migrations cut team cloud cost ~25%.
  - Internal code-intelligence tool on Azure OpenAI (summaries and Q&A over GitLab repos).
- Freelance (Jun 2024): Node.js + Flutter app with Aadhaar registration for 1000+ users.
- Project: GitLab ↔ Microsoft To-Do sync (Node.js, Graph API) with an AI sprint-report bot, adopted by ~100 people.
- Skills: Java, Python, C++, JavaScript; Spring Boot, Kubernetes, Terraform, Azure, DevOps.
- Competitive programming: Codeforces Expert (1740), CodeChef 5* (2012), ICPC Chennai regional 57th.

## Experience rule
Target roles for **~2–2.5 years** of experience (SDE-2 / Software Engineer II / mid-level). The user has 2 years 4 months. Skip roles whose stated minimum is 3 years or more ("3+ yrs", "3–5 yrs", "min 3"), even with a perfect stack match (user, 2026-11-27).
- When no number is stated, skip roles that signal seniority beyond that: "Senior", "Staff", "Lead", "III", "own architecture across teams", "mentor a team", "extensive experience".
- Skip pure new-grad / intern / fresher programs: they are below this level and below the pay floor.

## Tiers
- **Strong**: range that includes 2–3 years (e.g. "2–5 yrs", "2+ yrs", SDE-2 / Engineer II) with Java/Spring Boot backend, distributed systems, cloud/Kubernetes/platform or fintech overlap.
- **Good**: no years stated and no seniority signals, with backend/platform/cloud overlap; or a strong-level role in an adjacent stack (Go, Node.js, Python backend).
- **Stretch**: a different area (frontend-heavy, systems C/C++, data engineering) at the right level.
- **Skip**: minimum of 3 years or more, senior/staff/lead, new-grad/intern only, US/EU-only work authorization, ML research, ops/IT, non-engineering, or estimated pay below 20 LPA.

## Preferences
- Minimum pay (user, 2026-11-26): skip roles whose estimated total comp range tops out below 20 LPA; prefer roles whose range starts at 20 LPA or more. No upper cap.
- Prefer backend (Java/Spring Boot), distributed systems, cloud/platform/DevOps-flavoured backend, fintech/trading, and AI tooling roles.
- Excluded companies (inherited, 2026-10-06): Barclays, Canonical. Their boards are under "Excluded by user" in companies.md and aren't fetched; jobs from aggregators (HN, Himalayas, Remotive) are titled "Company: Role" and dropped by `company_exclude`. Never add their jobs.
- No testing roles (inherited, 2026-10-09): QA, SDET, test/automation-test, quality, validation and verification titles are excluded by the title prefilter; also skip in review when the description is mainly testing.
- No SRE / site-reliability roles (inherited, 2026-10-07); excluded by the title prefilter.
- Google jobs are fetched at Google's own "Early" level and tagged `[Early]` (Software Engineer II/III at Google fit ~2 years).
- Remote-worldwide roles must actually allow India (check the description for country restrictions).
