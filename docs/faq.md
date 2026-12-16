# Frequently asked questions

Short answers to the questions most people ask when they first use this template. For setup, see [SETUP.md](../SETUP.md); for the full workflow, see the [README](../README.md).

## Do I need a paid Muse plan?

No. The template is designed for Muse's free plan. The free plan's usage limits still apply, so large sourcing runs may need to be split across sessions. Keep the repository state (the tracker and the generated CVs) between sessions so work is not repeated.

## Does the system apply to jobs for me?

No. The agent drafts and checks the application, but you submit it yourself. The `/submit` command runs the verification gate first: it confirms the application exists, is the newest CV, is targeted to this role, and is a single application for the role. It cannot submit it for you.

## What happens if I reach a CAPTCHA or a login wall?

Stop there. Do not try to bypass a CAPTCHA, a login wall, or any other access control. Record the role as blocked in the tracker, note what blocked it, and move on to the next role. The rejection feedback loop is for honest rejections, not for working around a site's protections.

## Why did a role score below 7?

A score below 7 means the role does not fit the candidate profile closely enough to justify a tailored CV. Check the scorecard in the tracker: it breaks the score down by track fit, seniority, location and requirements. Do not lower the threshold to force a fit; instead, adjust the candidate profile if it no longer reflects what you want.

## Can I apply to the same role twice?

No. One verified submit per role is a hard rule. If a role is already in `tracker/tracker.csv` with a submitted status, do not create a second application for it, even if the job is reposted. Update the existing row instead.

## Where do I put a new job board or source?

Add it to `04-sources.md` first, with its coverage and limits, then add the matching feed or tooling. Sources are the single place that defines where roles come from; the dispatcher and the tracker should not invent sources on their own.

## How do I keep my personal data private?

Keep the repository private. Your candidate profile, CVs and tracker contain personal information. The template's `.gitignore` excludes local state, but do not commit real CVs, tracker rows or application drafts to a public fork.

## What should I do after a rejection?

Run `/rejection-feedback` with the rejection text and the role. It records what the employer said, updates the relevant guidance, and feeds the lesson back into the next CV — without changing the facts in the master facts sheet.
