
## Public job boards (reliable)

- hims & hers: https://jobs.ashbyhq.com/hims-and-hers
- UserGems: https://boards.greenhouse.io/usergems
- Workera: https://boards.greenhouse.io/workera
- MissionWired: https://jobs.lever.co/MissionWired
- Contra: https://jobs.ashbyhq.com/contra
- Docker: https://jobs.ashbyhq.com/docker
- LogicGate: https://boards.greenhouse.io/logicgate
- Sorcero: https://www.linkedin.com/jobs/search?f_C=27143444&location=India (Greenhouse board 404 since 2026-10-11)
- Confluent: https://jobs.ashbyhq.com/confluent
- Upstart: https://boards.greenhouse.io/upstart
- Abnormal Security: https://boards.greenhouse.io/abnormalsecurity
- Cash App (Block): https://boards.greenhouse.io/block
- Faire: https://boards.greenhouse.io/faire
- VGS: https://jobs.lever.co/verygoodsecurity
- Patreon: https://jobs.ashbyhq.com/patreon
- Upwork: https://boards.greenhouse.io/upwork
- Cloudflare: https://boards.greenhouse.io/cloudflare
- DigitalOcean: https://boards.greenhouse.io/digitalocean98
- GitLab: https://boards.greenhouse.io/gitlab
- Buffer: https://jobs.ashbyhq.com/buffer
- Constructor: https://jobs.ashbyhq.com/constructor
- Cloudbeds: https://boards.greenhouse.io/cloudbeds
- Funded.club: https://boards.greenhouse.io/fundedclub
- Composio: https://jobs.ashbyhq.com/composio
- Glean: https://boards.greenhouse.io/gleanwork
- Plivo: https://jobs.lever.co/plivo (Lever API 404 since 2026-11-11; plivo.com/jobs JobsPage.js still calls api.lever.co/v0/postings/plivo, so no listings anywhere right now)
- Jar: https://changejar.applytojob.com/apply
- Hacker News Who is hiring: https://news.ycombinator.com/submitted?id=whoishiring
- Tether: https://tether.recruitee.com/api/offers (Recruitee; careers.tether.io/api/offers 404 since 2026-10-31; all roles fully remote worldwide, found via HN Oct 2026)
- Himalayas (remote, India, entry-level): https://himalayas.app/jobs/countries/india
- Remotive (remote software-dev): https://remotive.com/remote-jobs/software-dev

## LinkedIn keyword searches: moved to Chrome on 2026-11-23 (not fetched by jobs.py)

These used to be `jobs.py` boards (added 2026-11-14). They paged ~30 guest-API requests each plus a description request per new job, used up LinkedIn's rate limit and made it skip ~110 company boards on 2026-11-19 and 2026-11-22. Claude now runs filtered LinkedIn job searches in the user's logged-in Chrome instead (steps.md step 7b). The lines below are kept for reference only; they start with a number, not "- ", so the parser ignores them. `jobs.py fetch` still checks whether jobs found by these searches have closed.

1. software engineer: https://www.linkedin.com/jobs/search?keywords=software%20engineer&location=India&f_TPR=r604800
2. backend engineer: https://www.linkedin.com/jobs/search?keywords=backend%20engineer&location=India&f_TPR=r604800
3. java developer: https://www.linkedin.com/jobs/search?keywords=java%20developer&location=India&f_TPR=r604800
4. software development engineer: https://www.linkedin.com/jobs/search?keywords=software%20development%20engineer&location=India&f_TPR=r604800
5. associate software engineer: https://www.linkedin.com/jobs/search?keywords=associate%20software%20engineer&location=India&f_TPR=r604800

## India product / big-tech list (role, CTC in LPA)

- Tower Research: https://boards.greenhouse.io/towerresearchcapital (44)
- Microsoft India: https://apply.careers.microsoft.com/careers?domain=microsoft.com (SWE, 46)
- Nutanix: https://www.linkedin.com/jobs/search?f_C=735085&location=India (47.9; careers page https://careers.nutanix.com/en/)
- Uber: https://www.linkedin.com/jobs/search?f_C=1815218&location=India (SDE 1, 61; careers page https://www.uber.com/in/en/careers/list/)
- CRED: https://jobs.lever.co/cred (SDE 1, 46)
- Adobe: https://adobe.wd5.myworkdayjobs.com/external_experienced (MTS, 44)
- Salesforce: https://salesforce.wd12.myworkdayjobs.com/External_Career_Site (MTS, 42)
- Amazon: https://www.amazon.jobs/en (SDE, 45)
- Google: https://www.google.com/about/careers/applications/jobs/results/?location=India&target_level=EARLY (Software Engineer)
- Sprinklr: https://sprinklr.wd1.myworkdayjobs.com/careers (Product Engineer, 30)
- Palo Alto Networks: https://paloaltonetworks.wd5.myworkdayjobs.com/panwexternalcareers (QA/Dev/DevOps, 54.75)
- BNY Mellon: https://www.linkedin.com/jobs/search?f_C=162750&location=India (SDE 1, 21-24; careers page https://bnymellon.eightfold.ai/careers?query=Technology)
- Atlassian: https://www.atlassian.com/company/careers/all-jobs?team=Engineering (83.4)
- BharatX: https://apply.workable.com/bharatx/ (54)
- AppDynamics (Cisco): covered by the Cisco board (Software Engineer, 44.2)
- Expedia Group: https://expedia.wd108.myworkdayjobs.com/search (40)
- Electronic Arts: https://www.linkedin.com/jobs/search?f_C=1449&location=India (38; careers page https://www.ea.com/careers)
- Media.net: https://www.linkedin.com/jobs/search?f_C=862672&location=India (38; careers page https://careers.media.net/)
- Meesho: https://jobs.lever.co/meesho (SDE 1, 37)
- DE Shaw & Co: https://www.linkedin.com/jobs/search?f_C=2408262&location=India (36.5; careers page https://www.deshaw.com/careers)
- Arcesium: https://www.linkedin.com/jobs/search?f_C=9498084&location=India (36; careers page https://careers.arcesium.com/go/All-Jobs/4687610/)

- Airbnb: https://boards.greenhouse.io/airbnb (Software Engineer, 34.8)
- Visa: https://www.linkedin.com/jobs/search?f_C=2190&location=India (34.5; careers page https://www.visa.co.in/en_in/jobs/)
- PayPal: https://paypal.eightfold.ai/careers?domain=paypal.com (34.4)
- Qualcomm: https://careers.qualcomm.com/careers?domain=qualcomm.com (34.35)
- ShareChat: https://www.linkedin.com/jobs/search?f_C=6605974&location=India (SDE 1, 34; careers page https://sharechat.com/careers)
- Texas Instruments: https://edbz.fa.us2.oraclecloud.com/hcmUI/CandidateExperience/en/sites/CX (Digital / Embedded Software Internship, 32.56)
- Commvault: https://boards.greenhouse.io/commvault (31)
- LinkedIn: https://www.linkedin.com/jobs/search?f_C=1337&location=India (31; careers page https://www.linkedin.com/jobs/linkedin-jobs-worldwide?f_C=2587638%2C39939%2C9202023%2C1337)
- Blinkit: https://www.linkedin.com/jobs/search?f_C=3497594&location=India (SDE 1, 31; careers page https://blinkit.com/careers/jobs)
- Pocketpills: https://www.linkedin.com/jobs/search?f_C=18386725&location=India (30; careers page https://pocketpills.bamboohr.com/careers)

- Razorpay: https://job-boards.greenhouse.io/razorpaysoftwareprivatelimited (29)
- Morgan Stanley: https://morganstanley.eightfold.ai/careers?domain=morganstanley.com (Analyst in Technology, 28.33)
- Zynga: https://boards.greenhouse.io/zyngacareers (28)

- Cure.fit: https://www.linkedin.com/jobs/search?f_C=13188703&location=India (27; careers page https://www.cult.fit/careers)
- JUSPAY: https://www.linkedin.com/jobs/search?f_C=3590874&location=India (Software Developer 27, Product Engineer 21; careers page https://juspay.in/careers)
- Providence: https://www.linkedin.com/jobs/search?f_C=68518009&location=India (SDE 1, 27; careers page https://www.providence.in/careers.html)
- Walmart Global Tech India: https://www.linkedin.com/jobs/search?f_C=9390173&location=India (SDE 2, 26.5; careers page https://careers.walmart.com/results?q=&page=1&jobCareerArea=0000015e-b97d-d143-af5e-bd7da8ca0000)
- OfBusiness: https://www.linkedin.com/jobs/search?f_C=10485930&location=India (25; careers page https://careers.ofbusiness.com/)
- Cisco: https://cisco.wd5.myworkdayjobs.com/Cisco_Careers (Software Engineer 24.73, SRE/Consulting Engineer 17.97)
- SAP Labs: https://www.linkedin.com/jobs/search?f_C=1115&location=India (24.5; careers page https://jobs.sap.com/)
- Wells Fargo: https://wd1.myworkdaysite.com/recruiting/wf/WellsFargoJobs (23.5)
- Steradian Semiconductors (Renesas): https://careers.smartrecruiters.com/RenesasElectronics (23)
- Slice: https://careers.smartrecruiters.com/slice1 (SDE 1, 23)
- Silicon Labs: https://silabs.wd1.myworkdayjobs.com/SiliconlabsCareers (Associate Engineer - Software Design, 22.98)
- BYJU'S: https://www.linkedin.com/jobs/search?f_C=2395365&location=India (22; careers page https://byjus.com/careers-at-byjus/)
- Cashfree: https://www.linkedin.com/jobs/search?f_C=13183020&location=India (22; careers page https://www.cashfree.com/careers/)
- Goldman Sachs: https://www.linkedin.com/jobs/search?f_C=1382&location=India (22; careers page https://www.goldmansachs.com/careers/)
- Harness: https://boards.greenhouse.io/harnessinc (SDE, 22)
- Komprise: https://www.linkedin.com/jobs/search?f_C=6407291&location=India (Software Engineer 22, Test Engineer 20; careers page https://www.linkedin.com/company/komprise)
- MaxLinear: https://www.linkedin.com/jobs/search?f_C=47129&location=India (22; careers page https://www.maxlinear.com/company/careers)
- JPMorgan Chase: https://jpmc.fa.oraclecloud.com/hcmUI/CandidateExperience/en/sites/CX_1001 (21.5)
- Chargebee: https://www.linkedin.com/jobs/search?f_C=2277385&location=India (Software Engineer, 21; careers page https://jobs.chargebee.com/)
- HyperVerge: https://apply.workable.com/hyperverge/ (SDE Intern 17, Deep Learning Intern 21)
- Samsung Semiconductor India Research: https://sec.wd3.myworkdayjobs.com/Samsung_Careers (21)
- Schlumberger (SLB): https://www.linkedin.com/jobs/search?f_C=1468&location=India (21; careers page https://careers.slb.com/job-listing)
- Udaan: https://udaan.darwinbox.in/ms/candidate/careers (21)
- Nykaa: https://www.linkedin.com/jobs/search?f_C=3545422&location=India (SDE1, 21; careers page https://www.nykaafashion.com/lp/careers)

- Kaleyra: https://apply.workable.com/kaleyra/ (20.24)

- Junglee Games: https://apply.workable.com/junglee-games/ (20)
- LetsTransport: https://www.linkedin.com/jobs/search?f_C=6472988&location=India (20; careers page https://hire.auzmor.com/letstransport/careers)

- Siemens EDA: https://www.linkedin.com/jobs/search?f_C=71273635&location=India (Dev, 20; careers page https://jobs.sw.siemens.com/)
- SquadStack: https://www.linkedin.com/jobs/search?f_C=3714258&location=India (Product Engineer, 20; careers page https://www.squadstack.com/careers)

- Atlan: https://jobs.ashbyhq.com/atlan (Backend / SRE / Infra Engineer, 20)
- VMware (Broadcom): https://broadcom.wd1.myworkdayjobs.com/External_Career (19.97)
- Nation with NaMo: https://www.linkedin.com/jobs/search?f_C=13746142&location=India (19; careers page https://gilp.nationwithnamo.com/#openings)
- PayU: https://www.linkedin.com/jobs/search?f_C=2046824&location=India (19; careers page https://corporate.payu.com/job-board/)
- Cloudera: https://cloudera.wd5.myworkdayjobs.com/External_Career (18.99)
- Airoha Technology: https://www.linkedin.com/jobs/search?f_C=110830&location=India (18.8; careers page https://www.airoha.com/recruit/jobs)
- Oracle: https://eeho.fa.us2.oraclecloud.com/hcmUI/CandidateExperience/en/sites/CX_45001 (18.2)
- Citi (CISPL): https://citi.wd5.myworkdayjobs.com/2 (18)
- Jubilant FoodWorks: https://www.linkedin.com/jobs/search?f_C=566952&location=India (18; careers page https://jubilantcareer.jubl.com/)
- MakeMyTrip: https://www.linkedin.com/jobs/search?f_C=35113&location=India (18; careers page https://careers.makemytrip.com/prod/jobs)
- MathWorks India: https://www.linkedin.com/jobs/search?f_C=1194036&location=India (18; careers page https://www.mathworks.com/company/jobs/opportunities.html)
- Voxela: https://www.linkedin.com/jobs/search?f_C=82295043&location=India (18; careers page https://wellfound.com/company/voxela/jobs, Wellfound blocks scripts)
- American Express: https://egug.fa.us2.oraclecloud.com/hcmUI/CandidateExperience/en/sites/CX_1 (17.78)
- Hewlett Packard Enterprise: https://hpe.wd5.myworkdayjobs.com/Jobsathpe (17.5)
- Jio: https://www.linkedin.com/jobs/search?f_C=10173825&location=India (SDE, 17.5; careers page https://careers.jio.com/)
- Amagi Media Labs: https://amagi.mynexthire.com/employer/jobs (Software Engineer, 17)

- Fastenal: https://www.linkedin.com/jobs/search?f_C=111836107&location=India (17; careers page https://careers.fastenal.com/jobs)
- IBM ISL: https://www.ibm.com/careers/search (17)
- SWYM: https://www.linkedin.com/jobs/search?f_C=3116089&location=India (Associate Software Engineer, 17; careers page https://wellfound.com/company/swym/jobs)
- Tekion: https://jobs.ashbyhq.com/tekion (17)
- Sabre: https://sabre.wd1.myworkdayjobs.com/SabreJobs (16.84)
- Cradlepoint: https://jobs.ericsson.com/careers?domain=ericsson.com (16.63)
- Enphase Energy: https://www.linkedin.com/jobs/search?f_C=491089&location=India (16.6; careers page https://enphase.com/en-in/careers)
- Publicis Sapient: https://www.linkedin.com/jobs/search?f_C=10801655&location=India (16.6; careers page https://careers.publicissapient.com/job-search?&country=India)
- AirAsia: https://airasia.wd3.myworkdayjobs.com/careers (16)
- Bosch Global Software Technologies: https://careers.smartrecruiters.com/BoschGroup (16)
- Celigo: https://boards.greenhouse.io/celigo (16)
- Intuit: https://jobs.intuit.com/search-jobs/India/27595/2/1269750/22/79/50/2
- Netomi: https://jobs.lever.co/netomi
- YipitData: https://job-boards.greenhouse.io/yipitdata
- AMD: https://careers.amd.com/careers-home/jobs
- Akamai: https://www.linkedin.com/jobs/search?f_C=3925&location=India (careers page https://jobs.akamai.com/en/sites/CX_1/jobs)

## Discovered 2026-10-06 (site: searches + board-slug probes)

- ValGenesis: https://jobs.lever.co/valgenesis
- SAFE Security: https://jobs.lever.co/safe
- Mindtickle: https://jobs.lever.co/mindtickle
- JumpCloud: https://jobs.lever.co/jumpcloud
- Hevo Data: https://jobs.lever.co/hevodata
- Gushwork: https://jobs.lever.co/gushwork
- Acceldata: https://jobs.lever.co/acceldata
- Paytm: https://jobs.lever.co/paytm
- Zeta: https://jobs.lever.co/zeta
- Porter: https://jobs.lever.co/porter
- Twilio: https://boards.greenhouse.io/twilio
- Stripe: https://boards.greenhouse.io/stripe
- Sigmoid: https://job-boards.greenhouse.io/sigmoid
- Rubrik: https://boards.greenhouse.io/rubrik
- Okta: https://boards.greenhouse.io/okta
- Observe.AI: https://boards.greenhouse.io/observeai
- MongoDB: https://boards.greenhouse.io/mongodb
- HighRadius: https://boards.greenhouse.io/highradius
- HackerRank: https://boards.greenhouse.io/hackerrank
- Elastic: https://boards.greenhouse.io/elastic
- DoorDash India: https://job-boards.greenhouse.io/doordashindia
- Coinbase: https://boards.greenhouse.io/coinbase
- Databricks: https://boards.greenhouse.io/databricks
- InMobi: https://boards.greenhouse.io/inmobi
- Groww: https://boards.greenhouse.io/groww
- Sarvam AI: https://jobs.ashbyhq.com/sarvam
- SigNoz: https://jobs.ashbyhq.com/signoz
- OpenAI: https://jobs.ashbyhq.com/openai
- Notion: https://jobs.ashbyhq.com/notion
- Snowflake: https://jobs.ashbyhq.com/snowflake
- Postman: https://postman.wd108.myworkdayjobs.com/careers (SDE 1, 25–30)
- Cohesity: https://cohesity.wd5.myworkdayjobs.com/Cohesity_Careers (MTS, 25–35)
- Pure Storage (Everpure): https://job-boards.greenhouse.io/purestorage
- Emergent: https://job-boards.greenhouse.io/emergentlabsinc

## systemcraft.in SDE-1 list (band ≥ 18 LPA) + user additions, added 2026-10-08

- Apple: https://jobs.apple.com/en-in/search?location=india-INDC (SDE-1 30–48)
- Jane Street: https://boards.greenhouse.io/janestreet (SDE-1 60–95)
- Figma: https://boards.greenhouse.io/figma (SDE-1 40–62)
- Vercel: https://boards.greenhouse.io/vercel (SDE-1 35–58)
- WorldQuant: https://boards.greenhouse.io/worldquant (SDE-1 30–52)
- Canva: https://careers.smartrecruiters.com/canva (SDE-1 35–55)
- Datadog: https://boards.greenhouse.io/datadog (SDE-1 35–55)
- Coupang: https://boards.greenhouse.io/coupang (SDE-1 30–50)
- CrowdStrike: https://crowdstrike.wd5.myworkdayjobs.com/crowdstrikecareers (SDE-1 28–45)
- SingleStore: https://boards.greenhouse.io/singlestore (SDE-1 26–43)
- Zscaler: https://boards.greenhouse.io/zscaler (SDE-1 26–42)
- BrowserStack: https://browserstack.wd3.myworkdayjobs.com/External (SDE-1 22–40)
- BlackRock: https://careers.blackrock.com/search-jobs/India/45831/2/1269750/22/79/50/2 (SDE-1 22–38)
- JFrog: https://boards.greenhouse.io/jfrog (SDE-1 22–38)
- Bloomreach: https://boards.greenhouse.io/bloomreach (SDE-1 22–38)
- Druva: https://boards.greenhouse.io/druva (SDE-1 20–36)
- Micron: https://micron.eightfold.ai/careers?domain=micron.com (SDE-1 20–35)
- Gainsight: https://jobs.ashbyhq.com/gainsight (SDE-1 20–35)
- Fi Money: https://jobs.lever.co/epifi (SDE-1 20–36)
- Arista Networks: https://careers.smartrecruiters.com/aristanetworks (SDE-1 28–47)
- Freshworks: https://careers.smartrecruiters.com/freshworks (SDE-1 18–32)
- Agoda: https://boards.greenhouse.io/agoda (SDE-1 24–34)
- Western Digital: https://careers.smartrecruiters.com/westerndigital (SDE-1 20–34)
- Uniphore: https://uniphore.wd503.myworkdayjobs.com/Uniphore (SDE-1 18–34)
- Swiggy: https://careers.smartrecruiters.com/swiggy (SDE-1 22–36)
- Qualys: https://qualys.wd5.myworkdayjobs.com/Careers (SDE-1 18–32)
- Smarsh: https://jobs.lever.co/smarsh (SDE-1 18–30)
- NETSCOUT: https://netscout.wd108.myworkdayjobs.com/Careers (SDE-1 18–30)
- ServiceNow: https://careers.smartrecruiters.com/servicenow (SDE-1 26–41)
- New Relic: https://boards.greenhouse.io/newrelic (SDE-1 19–26)
- Anthropic: https://boards.greenhouse.io/anthropic (from 2026 venture ranking; has India roles)
- Scale AI: https://boards.greenhouse.io/scaleai (from 2026 venture ranking; has India roles)

### Same list, no public job API found (manual)

- Citadel: https://www.linkedin.com/jobs/search?f_C=163056&location=India (SDE-1 55–90; careers page https://citadel.com/careers)
- Citadel Securities: https://www.linkedin.com/jobs/search?f_C=15259345&location=India (same list as Citadel)
- Hudson River Trading: https://boards.greenhouse.io/wehrtyou (SDE-1 50–85; found 2026-10-13, has Mumbai roles)
- Two Sigma: https://www.linkedin.com/jobs/search?f_C=27915&location=India (SDE-1 45–75; careers page https://twosigma.com/careers)
- Optiver: https://www.linkedin.com/jobs/search?f_C=13216&location=India (SDE-1 40–70; careers page https://optiver.com/careers)
- Millennium: https://mlp.eightfold.ai/careers?domain=mlp.com (SDE-1 40–65)
- Susquehanna (SIG): https://www.linkedin.com/jobs/search?f_C=214840&location=India (SDE-1 40–68; careers page https://sig.com/careers)
- Netflix: https://explore.jobs.netflix.net/careers?domain=netflix.com (SDE-1 40–60)
- Graviton Research: https://www.linkedin.com/jobs/search?f_C=9329182&location=India (SDE-1 35–60; careers page https://gravitontrading.com)
- Squarepoint: https://boards.greenhouse.io/squarepointcapital (SDE-1 38–62; found 2026-10-13, has Bangalore roles)
- Quadeye: https://www.linkedin.com/jobs/search?f_C=10167707&location=India (SDE-1 35–60; careers page https://quadeye.com/careers)
- NK Securities: https://www.linkedin.com/jobs/search?f_C=28820226&location=India (SDE-1 35–60; careers page https://nksecurities.com)
- AlphaGrep: https://www.linkedin.com/jobs/search?f_C=2282504&location=India (SDE-1 30–55; careers page https://alpha-grep.com)
- Meta: https://www.linkedin.com/jobs/search?f_C=10667&location=India (SDE-1 35–55; careers page https://metacareers.com)
- Wayfair: https://www.linkedin.com/jobs/search?f_C=19857&location=India (SDE-1 46–62; careers page https://wayfair.com/careers)
- HashiCorp: https://www.linkedin.com/jobs/search?f_C=2830763&location=India (SDE-1 32–50; careers page https://hashicorp.com/careers)
- Nvidia: https://nvidia.wd5.myworkdayjobs.com/NVIDIAExternalCareerSite (SDE-1 30–48)
- Bloomberg: https://www.linkedin.com/jobs/search?f_C=2494&location=India (SDE-1 30–48; careers page https://bloomberg.com/careers)
- Booking.com: https://www.linkedin.com/jobs/search?f_C=10198247&location=India (SDE-1 28–45; careers page https://careers.booking.com)
- Dream11: https://www.linkedin.com/jobs/search?f_C=264559&location=India (SDE-1 28–45; careers page https://dream11.com/careers)
- Kotak Mahindra Bank: https://www.linkedin.com/jobs/search?f_C=5632&location=India (SDE-1 32–44; careers page https://kotak.com/careers)
- Disney+ Hotstar: https://www.linkedin.com/jobs/search?f_C=105490663&location=India (SDE-1 24–42; careers page https://hotstar.com/careers)
- HubSpot: https://www.linkedin.com/jobs/search?f_C=68529&location=India (SDE-1 26–42; careers page https://hubspot.com/careers)
- Games24x7: https://www.linkedin.com/jobs/search?f_C=640119&location=India (SDE-1 24–42; careers page https://games24x7.com/careers)
- ThoughtSpot: https://www.linkedin.com/jobs/search?f_C=2647843&location=India (SDE-1 25–42; careers page https://thoughtspot.com/careers)
- Zoom: https://zoom.wd5.myworkdayjobs.com/Zoom (SDE-1 26–42)
- Gameskraft: https://www.linkedin.com/jobs/search?f_C=14522920&location=India (SDE-1 24–42; careers page https://gameskraft.com/careers)
- Autodesk: https://autodesk.wd1.myworkdayjobs.com/Ext (SDE-1 24–40)
- Rippling: https://www.linkedin.com/jobs/search?f_C=17988315&location=India (SDE-1 31–39; careers page https://rippling.com/careers)
- Hasura (PromptQL): https://jobs.gem.com/promptql (SDE-1 22–40)
- Fortinet: https://www.linkedin.com/jobs/search?f_C=6460&location=India (SDE-1 22–38; careers page https://fortinet.com/careers)
- Marvell: https://marvell.wd1.myworkdayjobs.com/MarvellCareers (SDE-1 22–38)
- Wingify: https://wingify.keka.com/careers (SDE-1 22–40)
- Dynatrace: https://www.linkedin.com/jobs/search?f_C=125999&location=India (SDE-1 22–38; careers page https://careers.dynatrace.com)
- Intel: https://intel.wd1.myworkdayjobs.com/External (SDE-1 22–38)
- Fidelity Investments: https://fmr.wd1.myworkdayjobs.com/FidelityCareers (SDE-1 20–35)
- Zerodha: https://www.linkedin.com/jobs/search?f_C=2160857&location=India (SDE-1 20–35; careers page https://zerodha.com/careers)
- Navi: https://www.linkedin.com/jobs/search?f_C=40662386&location=India (SDE-1 20–36; careers page https://navi.com/careers)
- Urban Company: https://www.linkedin.com/jobs/search?f_C=31274049&location=India (SDE-1 20–36; careers page https://urbancompany.com/careers)
- Upstox: https://www.linkedin.com/jobs/search?f_C=15091079&location=India (SDE-1 20–36; careers page https://upstox.com/careers)
- Trellix: https://www.linkedin.com/jobs/search?f_C=80443373&location=India (SDE-1 20–35; careers page https://trellix.com/careers)
- PhonePe: https://www.linkedin.com/jobs/search?f_C=10479149&location=India (SDE-1 27–39; careers page https://phonepe.com/careers)
- Zepto: https://www.linkedin.com/jobs/search?f_C=76108196&location=India (SDE-1 24–39; careers page https://zeptonow.com/careers)
- smallcase: https://www.linkedin.com/jobs/search?f_C=10045202&location=India (SDE-1 20–36; careers page https://smallcase.com/careers)
- Setu: https://www.linkedin.com/jobs/search?f_C=14601155&location=India (SDE-1 20–36; careers page https://setu.co/careers)
- Target: https://target.wd5.myworkdayjobs.com/targetcareers (SDE-1 20–34)
- Ola: https://www.linkedin.com/jobs/search?f_C=101205678&location=India (SDE-1 18–34; careers page https://olacabs.com/careers)
- Innovaccer: https://www.linkedin.com/jobs/search?f_C=2414538&location=India (SDE-1 18–34; careers page https://innovaccer.com/careers)
- Whatfix: https://whatfix101.recruiterbox.com (SDE-1 18–34)
- Jupiter: https://jupiter.keka.com/careers (SDE-1 20–36)
- MediaTek: https://www.linkedin.com/jobs/search?f_C=17763&location=India (SDE-1 20–34; careers page https://mediatek.com/careers)
- Nomura: https://www.linkedin.com/jobs/search?f_C=4440&location=India (SDE-1 18–32; careers page https://nomura.com/careers)
- Rapido: https://www.linkedin.com/jobs/search?f_C=10449749&location=India (SDE-1 18–34; careers page https://rapido.bike/careers)
- Angel One: https://www.linkedin.com/jobs/search?f_C=62215&location=India (SDE-1 18–34; careers page https://angelone.in/careers)
- INDmoney: https://www.linkedin.com/jobs/search?f_C=14406593&location=India (SDE-1 18–34; careers page https://indmoney.com/careers)
- Acko: https://www.linkedin.com/jobs/search?f_C=13250135&location=India (SDE-1 18–34; careers page https://acko.com/careers)
- Soroco: https://soroco.zohorecruit.com/jobs/Careers (SDE-1 20–34)
- UBS: https://www.linkedin.com/jobs/search?f_C=1214&location=India (SDE-1 18–32; careers page https://ubs.com/careers)
- Pine Labs: https://www.linkedin.com/jobs/search?f_C=554421&location=India (SDE-1 18–32; careers page https://pinelabs.com/careers)
- MSCI: https://www.linkedin.com/jobs/search?f_C=6387&location=India (SDE-1 18–32; careers page https://msci.com/careers)
- MoEngage: https://www.linkedin.com/jobs/search?f_C=4800048&location=India (SDE-1 18–32; careers page https://moengage.com/careers)
- CleverTap: https://www.linkedin.com/jobs/search?f_C=6611801&location=India (SDE-1 18–32; careers page https://clevertap.com/careers)
- Sprinto: https://www.linkedin.com/jobs/search?f_C=31215334&location=India (SDE-1 18–32; careers page https://sprinto.com/careers)
- Yellow.ai: https://www.linkedin.com/jobs/search?f_C=3882691&location=India (SDE-1 18–32; careers page https://yellow.ai/careers)
- BharatPe: https://www.linkedin.com/jobs/search?f_C=14510217&location=India (SDE-1 18–32; careers page https://bharatpe.com/careers)
- ClearTax: https://www.linkedin.com/jobs/search?f_C=75615949&location=India (SDE-1 18–32; careers page https://cleartax.in/careers)
- Kutumb: https://primetrace.keka.com/careers (SDE-1 18–30)
- CoinDCX: https://www.linkedin.com/jobs/search?f_C=28154426&location=India (SDE-1 23–28; careers page https://coindcx.com/careers)
- Mastercard: https://mastercard.wd1.myworkdayjobs.com/CorporateCareers (SDE-1 22–36)
- Flipkart: https://www.linkedin.com/jobs/search?f_C=321062&location=India (SDE-1 19–32; careers page https://flipkartcareers.com)
- ByteDance: https://www.linkedin.com/jobs/search?f_C=6575553&location=India (user list; no public board found; careers page https://jobs.bytedance.com/en)
- Capital One: https://capitalone.wd12.myworkdayjobs.com/Capital_One (user list; no public board found)

## Discovered 2026-10-10 (site: searches on Ashby/Lever/Greenhouse + Himalayas listings)
- AiPrise: https://jobs.ashbyhq.com/aiprise
- Zimperium: https://jobs.lever.co/zimperium
- Drivetrain: https://jobs.lever.co/drivetrain
- H1: https://jobs.lever.co/h1
- Spector.ai: https://jobs.ashbyhq.com/spector-ai
- Articul8: https://jobs.ashbyhq.com/articul8
- Bolna AI: https://jobs.ashbyhq.com/bolna
- Broccoli AI: https://jobs.ashbyhq.com/broccoli
- Genera: https://jobs.ashbyhq.com/genera
- Supa Health: https://jobs.ashbyhq.com/supa
- Secfix: https://jobs.ashbyhq.com/secfix
- Pluang: https://pluanghrms.darwinbox.com/ms/candidate/careers (Darwinbox on .com behind Cloudflare: scripts get a challenge, read in Chrome via /ms/candidateapi/job?page=1&limit=50; SDE-1 drive Nov 2026 closed early)
- Revefi: https://jobs.lever.co/revefi
- Bolster: https://jobs.lever.co/bolster
- Warner Music Group: https://jobs.lever.co/wmg
- GHX: https://boards.greenhouse.io/globalhealthcareexchangeinc
- Addepar: https://boards.greenhouse.io/addepar1
- Dialpad: https://boards.greenhouse.io/dialpad
- Instawork: https://boards.greenhouse.io/instawork
- EarnIn: https://boards.greenhouse.io/earnin
- ConnectWise: https://boards.greenhouse.io/connectwise
- Strata Information Group: https://boards.greenhouse.io/stratainformationgroup

## Excluded by user (2026-10-06, not fetched)

- Canonical — https://job-boards.greenhouse.io/canonical
- Barclays — https://barclays.wd3.myworkdayjobs.com/External_Career_Site_Barclays (17)

## Unreachable career pages: read via LinkedIn instead (2026-10-13)

- OYO: https://www.linkedin.com/jobs/search?f_C=3716484&location=India (SDE 1, 20; careers domain parked)
- Richpanel: https://www.linkedin.com/jobs/search?f_C=13686962&location=India (20; JazzHR board removed)
- Codemantra: https://www.linkedin.com/jobs/search?f_C=125472&location=India (16; careers page 404)
- Fareportal: https://www.linkedin.com/jobs/search?f_C=89938&location=India (20; careers page 404)
- Infra.Market: https://www.linkedin.com/jobs/search?f_C=85663012&location=India (27.5; PeopleStrong board 404)
- nurture.farm: https://www.linkedin.com/jobs/search?f_C=35932757&location=India (29.8; Skillate board unreachable)
- Cogoport: https://www.linkedin.com/jobs/search?f_C=13184718&location=India (17; Freshteam board returns 500)
- Zomato: https://www.linkedin.com/jobs/search?f_C=422813&location=India (SDE 1, 45; mostly referral hiring)
- Trilogy Innovations / CodeNation: https://www.linkedin.com/jobs/search?f_C=3855736&location=India (36)
- Apollo247: https://www.linkedin.com/jobs/search?f_C=31175966&location=India (Software Engineer, 30)
- Human Holdings: https://www.linkedin.com/jobs/search?f_C=11781429&location=India (Software Engineer, 25.36)
- Gullak Money: https://www.linkedin.com/jobs/search?f_C=81619019&location=India (Software Engineer, 25)
- Flexcar IDC: https://www.linkedin.com/jobs/search?f_C=19632&location=India (SDE 1, 24.15)

## Still unreachable (checked 2026-10-13)

- Casa Retail AI — https://casaretail.ai/careers (60) — careers page 404, no matching LinkedIn page
- Data Insights — https://datainsights.de/careers/openings/ (36) — site unreachable, no LinkedIn page found
- Audify Tech — https://www.audifytech.com/Jobs (18) — page has no listings, no LinkedIn page found

## No career page (not fetched)

- Sembly (Data Scientist, 24): no URL given, LinkedIn page ambiguous
- Aftershoot: https://careers.aftershoot.com/api/offers (Recruitee on custom domain; found via LinkedIn post 2026-11-19)
- Toast: https://job-boards.greenhouse.io/toast (found via LinkedIn post 2026-11-25 advertising SE I Bengaluru, not on the board that day)
- RED Health: https://redhealth.darwinbox.in/ms/candidate/careers (Darwinbox; found via LinkedIn post 2026-11-19)
- Transak: https://careers.transak.com (Breezy HR, no JSON feed: read in Chrome; found via LinkedIn post 2026-11-19)
- Vahan: https://www.vahan.ai/careers (custom site, read in Chrome; found via X post 2026-11-19)
