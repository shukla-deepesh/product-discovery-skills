---
name: story-standards
description: Turns an epic and its evidence into user stories a delivery team can pick up, each with a named persona, Given/When/Then acceptance criteria covering happy and unhappy paths, dependencies with status, an estimate, sourced customer-facing numbers, accessibility and other non-functional criteria, and traceability to evidence IDs; checks every story against INVEST and the team's Definition of Ready. Use this skill whenever someone asks to write, split, refine, repair or review user stories or acceptance criteria, prepare a backlog for sprint planning or backlog refinement, or check stories are "ready", even if they do not say "story standards".
license: Apache-2.0
metadata:
  author: Deepesh Shukla
  version: 0.1.0
---

# Story standards

Reusable know-how for turning epics into user stories. Feature-specific rules come from the team's own Definition of Ready and evidence; where they conflict with this skill, the team's rules win.

## Terms

- **Epic**: a large piece of work with a goal, scope and non-goals.
- **User story**: one thin slice of user-visible value inside one epic, written "As a <persona> I want <capability> so that <outcome>".
- **Acceptance criterion**: a testable condition in Given / When / Then form.
- **Happy path**: the main flow succeeds. **Unhappy path**: something goes wrong or is missing.
- **Spike**: a timeboxed investigation that answers a question blocking an estimate.
- **Definition of Ready (DoR)**: the team's checklist a story must meet before planning.
- **INVEST**: Independent, Negotiable, Valuable, Estimable, Small, Testable.

## When to use

- Writing stories from agreed epics, or splitting a story that is too big.
- Repairing stories that failed a Definition of Ready check.
- Reviewing a backlog before refinement or sprint planning.

## When not to use

- The epics or MVP are not agreed yet (use epic-definition first).
- The task is technical design or task breakdown for developers; stories say what and why, not how.

## Inputs

1. The epics (goal, scope, non-goals) and which ones to write stories for.
2. Evidence items with IDs.
3. Personas.
4. The team's Definition of Ready, point scale and maximum points per story.
5. Optional: the output format the workflow expects.

## Method

```
Story writing progress
- [ ] 1. Read the epic, its non-goals and the evidence
- [ ] 2. Slice the epic into thin stories
- [ ] 3. Write each story from the template
- [ ] 4. Write acceptance criteria (happy and unhappy)
- [ ] 5. Add numbers, dependencies, estimate, non-functional criteria
- [ ] 6. Check INVEST and the Definition of Ready
- [ ] 7. Repair or split; check again
```

### 1. Start from the epic and the evidence

- Read the epic's goal, scope and non-goals first. Never write a story for something listed as a non-goal.
- Every story names the evidence items it rests on, by ID. If no evidence supports a story, do not write it.
- Never fill a gap with your own knowledge. Write "Not in the evidence: <what is missing>" as an open question.

### 2. Slice thinly

Good slicing patterns: by persona, happy path first and edge cases later, by data source, read-only before edit, simplest rule first. Each slice must still deliver something the persona would notice.

### 3. Template

- Title: short and user-centred ("See my next collection day", not "Calendar API integration").
- As a <named persona and the situation that matters> I want <capability> so that <outcome>.
- The outcome is the reason the persona cares; it must not repeat the capability.
- Use only personas supplied; pick the one whose situation the story serves.

### 4. Acceptance criteria

- Given = starting state, When = one action or event, Then = an observable result someone can test.
- At least one happy path and at least one unhappy path. Good unhappy paths: missing or invalid input, data unavailable or out of date, nothing found, a limit reached, the user not allowed.
- "Then" must be checkable: name the element, message, number or limit. Avoid words such as easy, fast, intuitive or user-friendly unless a measure follows.
- Three to five criteria is usual. More than seven usually means the story should be split.

### 5. Numbers, dependencies, estimate, non-functional

**Numbers the customer sees.** Any price, cost, rate or percentage shown to a customer needs a source (an evidence ID) and a refresh rule (how often, by whom). Add a criterion for what the customer sees when the number is missing or out of date. Describe estimates as estimates; never promise a figure.

**Dependencies.** Name every data source, system, sign-off or other story the story needs, each with a status: confirmed, in progress, not started, at risk, blocked or done. If there are none, give an empty list rather than omitting the field. A dependency on another story reduces independence; say why it is needed.

**Size.** Use the team's point scale. Above the maximum, split. A question that blocks estimation becomes a spike: a question, a timebox and a "done when" criterion, instead of persona and As a / I want / So that.

**Non-functional.** A story that changes a screen has an accessibility criterion (keyboard use, screen-reader labels, contrast, focus order) at the level the team's standard names. Add privacy when personal data is entered or stored, and performance when the team has a target.

### 6. Check INVEST and the Definition of Ready

- **Independent**: can be built and released without waiting for another story in the set, or the dependency is named.
- **Negotiable**: says what and why, not how (no frameworks, tables or endpoints).
- **Valuable**: the persona would notice it.
- **Estimable**: the team has what it needs to size it, or it is a spike.
- **Small**: within the maximum points.
- **Testable**: every criterion can pass or fail.

Then walk the team's Definition of Ready line by line. A full checklist and the default Definition of Ready used when the team supplies none are in [references/checklist.md](references/checklist.md).

### 7. Repair, then check again

Fix each failed check at its cause (missing unhappy path, unsourced number, oversized story), keep the story's ID, and re-run step 6. Report anything you could not fix as an open question rather than dropping the story silently.

## Output contract

Follow the workflow's format when one is given. Otherwise, for each story: ID, type (story or spike), epic ID, title, persona, as a / I want / so that, acceptance criteria (ID, kind happy or unhappy, given, when, then), non-functional criteria, customer-facing numbers (what, source, refresh rule), dependencies (name, type, status), estimate, labels, evidence IDs, whether it changes a screen, and open questions. A JSON shape is in [references/templates.md](references/templates.md).

## Quality bar

- A developer and a tester would agree on what "done" means from the criteria alone.
- Every story traces to an epic and to evidence.
- Nothing a customer sees is a number without a source.

## Common failure modes

| Failure | Prevention |
|---|---|
| Technical stories with no user value ("Set up database") | Fold into the story that needs it, or make it a spike with a question |
| Outcome restates the capability ("so that I can see the date") | Ask why the persona cares |
| Only happy-path criteria | Add the most likely failure first |
| Vague "Then" ("works correctly") | Name the observable result |
| Stories for non-goals | Re-read the epic's non-goals before writing |
| Invented personas, sources or figures | Use only supplied ones; log gaps as open questions |

## Worked example

Fictional epic: "Reminder sending" for a council waste service. Persona: Priya, works shifts and often misses collection day. Evidence E-3: "Residents who missed a collection said they forgot which week it was."

Story S1 "Get a text the evening before my collection"
- As Priya, a shift worker who loses track of which week it is, I want a text the evening before my bins are collected so that I put the right bins out and do not miss a collection.
- AC1 (happy): Given I am subscribed with a valid postcode, when the evening before my collection arrives, then I receive one text naming the bins due the next day.
- AC2 (unhappy): Given the collection calendar has no entry for my postcode next week, when the evening before arrives, then no reminder is sent and the gap is logged for the service team.
- AC3 (unhappy): Given I replied STOP, when the next reminder is due, then no text is sent.
- Dependencies: collection calendar service (epic, in progress). Estimate: 3. Evidence: E-3.

More examples (a spike, a split story, a customer-facing number) are in [references/examples.md](references/examples.md).
