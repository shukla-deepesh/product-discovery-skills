# Story checklists

## INVEST

| Letter | Question | Fails when |
|---|---|---|
| I | Can it be built and released on its own? | It waits on another story with no reason given |
| N | Does it leave the how open? | It names frameworks, tables, endpoints or screens' layout in detail |
| V | Would the persona notice it? | The value is only to the team |
| E | Can the team size it? | A question blocks the estimate (make it a spike) |
| S | Is it within the maximum points? | It is over the maximum (split it) |
| T | Can every criterion pass or fail? | A "Then" uses words with no measure |

## Default Definition of Ready

Used only when the team supplies none. A team's own Definition of Ready replaces this one.

1. The story belongs to exactly one epic and does not fall under the epic's non-goals.
2. A supplied persona is named, with the situation that matters.
3. "So that" states an outcome, not the capability.
4. At least one happy and one unhappy acceptance criterion, each in Given / When / Then form with an observable "Then".
5. Every customer-facing number has a source (evidence ID) and a refresh rule, plus a criterion for a missing or stale value.
6. Dependencies are listed with a status, or the list is explicitly empty.
7. The estimate is on the team's scale and within the maximum, or the item is a spike with a question and a timebox.
8. A story that changes a screen has an accessibility criterion.
9. The story cites at least one evidence ID; no invented facts, sources or personas.
10. Open questions are listed; none blocks the estimate.

## Review pass

- [ ] Each story passes INVEST.
- [ ] Each story passes every Definition of Ready line.
- [ ] No two stories overlap in what they deliver.
- [ ] Together the stories cover the epic's scope for this release.
