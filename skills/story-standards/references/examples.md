# Worked examples

All services, people and evidence below are fictional.

## A spike

Epic: "Collection calendar service". Evidence E-7: "The calendar is published as a monthly PDF." The team cannot size an import until it knows whether a machine-readable version exists.

- S4 (spike) Question: Can the collection calendar be obtained in a machine-readable format, and how often does it change? Timebox: 2 days.
- AC1: Given the spike is complete, when the team reviews it, then the format, update frequency and owner of the calendar data are recorded, with a recommendation.

## Splitting an oversized story

"As a resident I want to manage all my reminder settings" (13 points, maximum 5) splits into:

1. Choose which bin types to be reminded about (3).
2. Change the reminder time (2).
3. Pause reminders for a holiday period (3).

Each slice is still something the resident would notice.

## A customer-facing number

Story: "See the charge for an extra garden-waste collection." Evidence E-9: "Extra collection charge listed in the council fees schedule, reviewed each April."

- customer_facing_numbers: what "extra collection charge"; source "E-9 fees schedule"; refresh_rule "updated when the fees schedule is reviewed each April, by the service team".
- AC3 (unhappy): Given the fees schedule has no current charge, when the resident opens the page, then the page says the charge is being updated and shows how to ask for a quote, with no figure shown.

## A repaired story

Failed checks: "no unhappy path", "outcome restates capability".

Before: "As a resident I want a reminder text so that I get a reminder." AC1 happy only.
After: "As Priya, a shift worker who loses track of the week, I want a reminder text the evening before collection so that I do not miss a collection." Adds AC2 (calendar missing an entry) and AC3 (opted out).
