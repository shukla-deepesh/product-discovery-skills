# Worked example: council waste reminders (fictional)

## Inputs

- D1: Text reminders are in; app push notifications are deferred to phase 2.
- D2: Only the council's own collection calendar may be used as data.
- Guidance: personal data is limited to postcode and phone number; opt-out must be available in every message; accessibility review takes four weeks before launch.
- Target: launch before the winter schedule change.
- Main user: a resident who misses collection days.

## MVP

Scope: S1 subscribe with postcode and phone number; S2 receive a text the evening before collection; S3 stop texts by replying STOP; S4 see which bins are collected on a given day.
Non-goals: push notifications (D1, phase 2); third-party calendars (D2); email reminders (not requested; later phase).
Assumptions: the calendar is accurate a week ahead; residents read texts in the evening.
Open questions: what happens on bank-holiday changes (no decision covers it).

## Epics and proposed scores

| Epic | Covers | Depends on | Value | Time | Risk/opp | Size | Reason |
|---|---|---|---|---|---|---|---|
| E1 Collection calendar service | S4 | none | 5 | 8 | 13 | 5 | Core for E2; removes the main data risk (D2) |
| E2 Reminder sending | S1, S2 | E1 | 13 | 8 | 3 | 8 | The main user's main job |
| E3 Opt-out and consent | S3 | E2 | 5 | 8 | 8 | 2 | Required by guidance; small |
| E4 Accessibility review | none (approval) | E2 | 3 | 13 | 5 | 2 | Four-week lead time before launch |
| E5 Push notifications | none, not in MVP | E1 | 8 | 2 | 2 | 8 | Deferred by D1; shown for comparison |

Code then computes cost of delay and WSJF and ranks the epics; people decide the cut-line.

Note on E4: compliance work with no scope item of its own is still an epic when the guidance requires it, so its lead time is planned. In pipelines that require every MVP epic to cover a scope item, record the approval as a dependency or acceptance outcome of the relevant epic instead.
