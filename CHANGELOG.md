# Changelog

All notable changes to this template, newest first. The format follows Keep a Changelog, and versions match the GitHub releases.

## Unreleased

- Docs catch-up: the `/talent-pool` command (joining talent pools cheaply and tracking them until a live seat opens) is now listed in the README command table and recorded here; the command file itself shipped earlier without either entry.

- Follow-up: new `/follow-up` command — one polite nudge for applications with no reply, after checking mail and the live posting first; listed in the README command table.
- Tools: `tools/check-links.py`, a relative-link checker for the repo's markdown, so a renamed file cannot silently break the references between README, commands and standards.
- Examples: a worked `/outcome` example (Alex Rivera) under `examples/`, showing three applications after the replies land.

- Apply: after a confirmed submit, the agent checks for a candidate profile on the system (Teamtailor Connect, JOIN, Workday and others) and completes it with a pitch written for the role: new guide `07-ats-profile-registry.md`, step 12 in `commands/apply.md`, and a profile register template under `tracker/`.

- Sources: regional boards added to `04-sources.md` (Arbeitsagentur, MyCareersFuture, Jobstreet / SEEK with the bare-host note, Welcome to the Jungle, JustJoin.it, Landing.jobs), plus a note that Glints cannot be used as a feed.
- Apply: on Lever, the agent now attempts the submit itself. The owner steps in only when a human-verification check genuinely blocks it.

- Docs for agents: `llms.txt` at the repo root (and a copy under `docs/`) summarises the whole system for coding agents; the README links it next to the one-pager.
- Demo: film posters for the three demo runs under `assets/posters/`, linked from the README walkthrough table.
- Funding: `.github/FUNDING.yml` points GitHub Sponsors at the author and Ko-fi at nils_effmert, matching the Support section in the README.

## v1.0 - 2026-11-02

First public release.

- The full loop as commands: /setup, /scrape, /rank, /apply, /interview, /outcome, /gmail-sync, /upskill, /html-report.
- The integrity rules in `AGENTS.md`: official careers boards only, submit exactly once, never invent a fact or a number.
- The CV standard (`03-cv-standard.md`), the writing check (`05-writing-check.md`) and the dispatcher (`06-dispatcher.md`).
- A fictional worked example (Alex Rivera) under `examples/`, a dashboard spec, and a one-page site under `docs/`.
