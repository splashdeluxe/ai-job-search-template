# Talent pool example (fictional)

Three pool postings from Alex Rivera's scrape, run through `commands/talent-pool.md`. A pool join is not an application, and none of these rows touches the one-application-per-company-per-week slot.

## 1. Joined: the pool passes all three checks

- **Posting:** "People Operations talent community", Berlin SaaS company (Greenhouse Connect).
- **Checks:** engagement type permanent, which the profile accepts. Geography Berlin, a named base. Field and level match Track A.
- **Record:** one row in `tracker/profile-register-template.csv`'s register shape: company, pool name, date joined, the pitch used. Status POOL, not Applied.
- **Cost:** the signup form only. No CV build, no tailored text beyond the short pitch.

## 2. Dropped: geography fails, recorded with the reason

- **Posting:** "Future openings: support team", US-only pool, US work authorisation required (Ashby).
- **Checks:** engagement type and field pass. Geography fails: the facts sheet has no US authorisation, and the pool states no sponsorship or remote-from-EU route.
- **Record:** dropped, one line in `tracker/exclusions.txt` with the reason, like any other role. Not joined "just in case": a pool he can never truthfully take a seat from is noise, not pipeline.

## 3. Converted: a live seat opens in a joined pool

- **Posting:** the Berlin company from case 1 posts a seated People Operations Lead role, four weeks after the pool join.
- **What happens:** the pool row closes as CONVERTED. The seated role leaves /talent-pool entirely and runs the normal route: /rank for the gap brief, then /apply with a tailored CV and one verified submit.
- **Why it matters:** the pool did its one job. It put a tracked, truthful profile in front of the company before the seat existed, and the conversion is a normal application, not a shortcut around the gates.
