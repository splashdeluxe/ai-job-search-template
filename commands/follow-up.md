# /follow-up

Goal: chase silence, politely and once, so a live application is never lost just because nobody wrote back, and no recruiter is ever pestered twice.

This command is only for applications with no reply at all. Rejections and their feedback asks belong to /outcome.

## Rules

- One follow-up per application, ever, unless the owner says otherwise.
- Draft for the owner's approval by default. Auto-send only if the owner turned it on in /setup, with the interval and the closing interval set there.
- Never follow up on a row the tracker shows as rejected, withdrawn or closed.
- No new claims and no new numbers: anything the draft says comes from the facts sheet or the submitted application.

## Steps

1. Find candidates: tracker rows in an applied, no-response state, older than the owner's follow-up interval (default: 10 working days), with no follow-up logged yet.
2. Check mail first (the /gmail-sync signals). A reply, rejection or confirmation may already have landed without the tracker knowing. If it has, run /outcome on it and stop here.
3. Check the posting is still live on the employer's official board. If it has closed, mark the row closed-unanswered and stop: silence plus a closed posting is an answer.
4. Draft in the owner's voice, passing `05-writing-check.md`. Shape: thank them for considering the application, name the role and the date it went in, one line with the strongest matching evidence from the submitted CV, and ask whether the process is still running. Five lines at most.
5. Send in the original application thread where one exists, otherwise to the named recruiter from the process. Automated no-reply senders get no mail.
6. Log it in the tracker: date, route, and the next-step date (the closing interval, default: 10 more working days).
7. If the closing interval passes with no reply, close the row as no-response-final and record it. Do not chase again.
8. Any reply that does arrive goes to /outcome, like every other answer.
