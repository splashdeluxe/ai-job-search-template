# Tracker

The three registers and the exclusion list that the system keeps.
Copy each template, drop the `-template` from the name, and fill it in
as the work happens. Personal copies stay out of git (see `.gitignore`).

## tracker.csv (from tracker-template.csv)

One row per role, from the day it is found to the day the outcome
lands. The columns carry the posting URL, the dates found and applied,
the status, the fit score and the gap from the `/rank` brief, whether
a confirmation page or mail was seen, the reapply limit for the
company, and the next step with its date.

## pool-register.csv (from pool-register-template.csv)

One row per talent pool or community joined (see `07-ats-profile-registry.md`
for when joining is worth it): company, role, platform, pool URL, date
joined, engagement type, the answers given at signup, status, and the
next step.

## profile-register.csv (from profile-register-template.csv)

One row per candidate profile created on an ATS (Teamtailor Connect,
JOIN, Workday and others): company, system, profile URL, date created,
the email used, the pitch as submitted, whether alerts are on, whether
future-opportunities consent was given, and the status.

## exclusions.txt

One line per exclusion, `Company | reason | YYYY-MM-DD`. Reasons:
applied (inside the one-per-week window), dropped by the owner, gate
failed, no truthful form answer, reapply limit. The sourcing runs read
this file first, so a company listed here is never resurfaced by
mistake.
