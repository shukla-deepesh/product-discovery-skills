---
name: epic-definition
description: Turns validated needs, decisions and constraints into a first-release (MVP) scope with non-goals, then splits that scope into epics with goals, coverage of every scope item, dependencies and relative scores ready for a WSJF (weighted shortest job first) ranking that code calculates. Use this skill whenever someone asks to define an MVP, cut scope for a first release, write or split epics, build a roadmap slice, prepare items for prioritisation or WSJF scoring, or turn discovery findings into delivery-ready work, even if they do not say "epic".
license: Apache-2.0
metadata:
  author: Deepesh Shukla
  version: 0.1.0
---

# Epic definition

Move from "what we learned" to "what we will deliver first". The output is a small, defensible first release and a set of epics that a team can rank, plan and later split into stories. Two disciplines matter most: decisions already made are final, and every piece of scope is traceable to an input and covered by exactly one epic.

## Terms

- **MVP (minimum viable product)**: the smallest release that lets the main user complete their main job well enough to learn from real use.
- **Non-goal**: something deliberately left out of this release, with the reason.
- **Scope item**: one testable line of MVP scope ("The user can see X"). Usually numbered S1, S2, ...
- **Epic**: a large piece of work delivered over several sprints and later split into user stories.
- **WSJF (weighted shortest job first)**: rank = cost of delay / job size, where cost of delay = value + time criticality + risk reduction or opportunity. This skill proposes the four inputs; code does the arithmetic and the ranking.

## When to use

- After discovery, when needs, conflicts and decisions are known.
- When a backlog needs epics before story writing or quarterly planning.
- When someone asks for an MVP cut or wants items scored for prioritisation.

## When not to use

- The request has not been screened or the problem is unclear (use request-screening first).
- The task is writing user stories from agreed epics (use story-standards).
- Someone wants the ranking itself computed in prose; give the inputs and leave the calculation to code or a spreadsheet so it can be checked.

## Inputs

1. Discovery outputs: requirements or needs, conflicts, and decisions with IDs (D1, D2, ...).
2. The main user or persona, if named.
3. Target date or launch window, if any.
4. Guidance: rules on claims, data, privacy, accessibility, approvals.
5. Optional: the output format the workflow expects.

## Method

```
Epic definition progress
- [ ] 1. List decisions, constraints and the main user
- [ ] 2. Write MVP scope items and non-goals
- [ ] 3. Record assumptions and open questions
- [ ] 4. Split scope into epics; check coverage
- [ ] 5. Map dependencies
- [ ] 6. Propose WSJF inputs with reasons
- [ ] 7. Validate
```

### Step 1: Ground yourself in the inputs

List each decision with its ID and effect. Decisions are final: never put back something a decision removed or deferred. Name the main user the MVP serves. Note every constraint from the guidance that affects scope.

### Step 2: Write the MVP scope and non-goals

- Each scope item is one line saying what the user does or sees, so it can be tested.
- The scope is the smallest set that lets the main user answer their main question or complete their main task.
- Each non-goal says what is left out and why (decision ID, rule, or "later phase").
- If guidance is silent on something you need, write "not in the inputs" rather than making a rule up.

### Step 3: Assumptions and open questions

List what must be true for the MVP to work. Where two inputs conflict and no decision covers it, list it as an open question; do not decide it yourself.

### Step 4: Split into epics

- Usually five to seven epics for a first release; fewer for a small feature.
- Every scope item belongs to exactly one epic (its "covers" list). Nothing is covered twice; nothing is orphaned.
- Put approval or compliance work (legal, privacy, accessibility, security) in its own epic when the guidance requires it, so it is planned rather than discovered late.
- When several epics share a core (a calculation engine, a data service), make the core its own epic.
- You may add one epic outside the MVP to show where a deferred item would rank; mark it as not in the MVP with no scope items.

Each epic uses the template in [references/templates.md](references/templates.md): ID, name, goal, summary, in-MVP flag, scope covered, non-goals, dependencies, acceptance outline, scores, sources.

### Step 5: Map dependencies

List each epic's dependencies on other epics. Look for cycles (E1 needs E2 needs E1); break a cycle by splitting the shared part into its own epic.

### Step 6: Propose WSJF inputs

Propose four relative scores per epic using a modified Fibonacci scale (1, 2, 3, 5, 8, 13, 20):

- **value**: how much it matters to users and the organisation;
- **time criticality**: how much value is lost if it is late (consider the target date);
- **risk reduction or opportunity**: how much risk it removes or how many later options it opens;
- **job size**: how big it is to build (bigger number, bigger job).

Score epics relative to each other, not on an absolute scale. Give a one-sentence reason and the inputs used (decision IDs, page names). Do not compute cost of delay or WSJF and do not rank; code does that, so the ranking is reproducible and people can change a score and re-run. Guidance on calibrating scores is in [references/scoring.md](references/scoring.md).

### Step 7: Validate before you finish

- Every scope item is covered by exactly one MVP epic.
- No epic or scope item contradicts a decision.
- Every number in summaries and reasons appears in the inputs.
- Every score is on the allowed scale; every epic has all four.
- Dependencies refer to epics that exist; there are no cycles.
- Data sources and rule names are spelled as the inputs spell them.

## Output contract

Follow the workflow's format when one is given; typical pipelines ask for the MVP in Markdown (scope, non-goals, assumptions, open questions) and the epics as one JSON object. A neutral format for both is in [references/templates.md](references/templates.md).

## Quality bar

- A product owner can see why each item is in or out, from the cited decision or rule.
- Someone else could re-score one epic and re-run the ranking without re-reading everything.
- Compliance and shared-core work are visible as epics, not hidden inside feature epics.

## Common failure modes

| Failure | Prevention |
|---|---|
| Re-adding something a decision removed | Check each scope item against the decisions list |
| An MVP that is the whole wish list | Test each item: can the main user do their main job without it? If yes, make it a non-goal |
| Epics that mirror teams or systems instead of outcomes | Name epics by what users or the organisation gain |
| Scores that are all 8s | Score relative to each other; force at least some spread |
| Computing WSJF by hand | Leave the arithmetic to code |
| Inventing numbers in summaries | Every number must appear in the inputs |

## Worked example

A fictional council's waste service decided: D1 "Text reminders are in; app push notifications are deferred." D2 "Only the council's own collection calendar may be used as data." Main user: a resident who misses collection days.

MVP scope: S1 resident subscribes with a postcode and a phone number; S2 resident receives a text the evening before each collection; S3 resident can stop texts by replying STOP; S4 the service shows which bins are collected that day. Non-goals: push notifications (D1); third-party calendars (D2).

Epics: E1 Collection calendar service (covers S4; core used by E2); E2 Reminder sending (covers S1, S2; depends on E1); E3 Opt-out and consent (covers S3; privacy rule); E4 Push notifications (not in MVP; covers nothing; shown for ranking). Scores and reasons follow the template; code ranks them.

A fuller example with scores is in [references/examples.md](references/examples.md).
