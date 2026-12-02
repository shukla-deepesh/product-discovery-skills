---
name: request-screening
description: Screens an incoming product, feature or enhancement request for clarity before anyone designs or builds anything, and returns a verdict of "clear" or "not clear". When the request is not clear it drafts a reply asking for exactly what is missing; when it is clear it writes a one-page overview and an assumptions log. Use this skill whenever a stakeholder, customer, business unit or partner sends a request, idea, brief, ticket or email asking for something to be built, including phrases such as "triage this request", "is this ready to work on", "intake review", "screen this brief", "check this idea before we start" or "turn this ask into a brief", even if the word "screening" is not used. Works for any product, feature or service.
license: Apache-2.0
metadata:
  author: Deepesh Shukla
  version: 0.1.0
---

# Request screening

Decide whether a request is clear enough to act on. A request that is not clear goes back to the requester with specific questions. A request that is clear becomes a one-page overview and an assumptions log that the team can take into discovery.

Screening is a gate, not a design step. The most expensive mistake at this stage is building what was asked for because it was asked for: a solution named in a request ("build X like Y has") is an idea to test later, not a requirement.

## Terms

- **Request**: everything the requester sent: the form entry, the email thread, attachments, and any answers they sent later.
- **Claim**: any statement of fact the request relies on, especially a number, percentage, date, count, cost or comparison.
- **Evidence**: a claim with a named source the team could check.
- **Assumption**: a claim with no source, or one the requester marks as an estimate. It may be true; it has not been shown.
- **Checklist**: the screening questions, template fields and fail rules. This skill holds a default checklist; a team checklist supplied with the request replaces it.

## When to use

- A new request, idea, brief or ticket arrives and the team must decide whether to start work.
- A requester resubmits with answers to earlier questions (screen again, treating the answers as part of the request).
- Someone asks "is this ready?", "what is missing from this brief?" or "turn this into a one-pager".

## When not to use

- The request has already been accepted and the task is to design, estimate or write stories (use later-stage skills such as epic-definition or story-standards).
- The input is a bug report with clear steps to reproduce; route it to the defect process instead.
- The task is to judge whether a claim is true. Screening records where claims come from; validation tests them later.

## Inputs

1. The request in any text form (form entry, email thread, document).
2. Optional: the team's own checklist. If supplied, use its questions, template fields and fail rules instead of the defaults below, keep its numbering, and say that you did.
3. Optional: a list of claims already extracted, with IDs and a source status. If supplied, refer to claims by those IDs rather than re-listing them.
4. Optional: the language the reply to the requester should be written in.

## Method

Work through the steps in order. Copy this checklist into your notes and tick each item:

```
Screening progress
- [ ] 1. Read everything that came in
- [ ] 2. Fill the brief template field by field
- [ ] 3. Answer every screening question
- [ ] 4. Apply every fail rule
- [ ] 5. Classify every claim
- [ ] 6. Decide and write the output
- [ ] 7. Validate the output against the checks
```

### Step 1: Read everything that came in

Read the request and every attachment, including earlier messages in a thread and any later answers. Note who said what and when. Later messages can correct earlier ones; the latest statement from the requester wins, but record the change.

### Step 2: Fill the brief template

For each field record **filled**, **partial** or **blank**, and quote what the request says. Quoting keeps the judgement checkable and stops you filling gaps from your own knowledge.

| Field | Filled means |
|---|---|
| Problem statement | The user or business problem in one or two sentences, with no solution named |
| Target users | Who has the problem and roughly how many |
| Evidence | Data, customer feedback or user pain, each number with a source |
| Why now | A trigger: launch, regulation, competitor move, cost of delay |
| Strategic theme | Which current organisational goal this supports |
| Success measure | One measurable outcome with today's baseline |
| Markets or segments interested | Named regions, segments or teams, and named contacts |
| Assumptions to test | What must be true for this to be worth doing |
| Constraints | Legal, data, brand, systems, budget, deadlines |

### Step 3: Answer the screening questions

For each question give a status of **answered**, **partial** or **missing**, a short quote as evidence, and the gap in one line.

1. What real problem does this solve, and for whom?
2. Why now: what trigger makes this urgent or valuable?
3. How does this align with strategy and with the priorities of the teams asking?
4. What proof is there that this matters (data, feedback, user pain)?
5. What would success look like in measurable terms?
6. What are the key assumptions to validate next?

### Step 4: Apply the fail rules

The request **fails** if any of these is true:

1. It names a solution instead of a problem (for example "build a tool like the one competitor Y has").
2. A number is stated with no source and is not marked as an estimate.
3. There is no measurable success measure with a baseline.
4. The markets, segments or teams involved are vague ("maybe", "probably", "others too?").

Record each rule as triggered true or false with a one-line reason. A number the requester clearly marks as an estimate does not trigger rule 2; log it as an assumption instead.

### Step 5: Classify every claim

List every claim. For each, say where it appears, who made it, and whether a source is given. A claim with no source is an **assumption**, however confident it sounds. Do not judge whether it is true; that belongs to validation. If claims were supplied with IDs and a status, use those and do not promote an "assumption" or "unreviewed" claim to evidence.

### Step 6: Decide

- **Not clear**: any question is partial or missing, or any fail rule is triggered. Write a short, polite reply to the requester listing exactly what to add, field by field. Write no requirements and no design.
- **Clear**: every question is answered and no fail rule is triggered. Write the one-page overview and the assumptions log.

A request that passes on its first submission is unusual; when it happens, double-check steps 3 to 5 before deciding.

### Step 7: Validate before you finish

Check the output against this list, fix anything that fails, then check again:

- The verdict is exactly "clear" or "not clear", and it agrees with the question statuses and fail rules.
- Every template field, every question (numbered from 1) and every fail rule appears.
- Every quote can be found in the request.
- "Not clear" has a reply to the requester; "clear" has an overview and an assumptions log.
- Every unsourced claim appears in the assumptions log (when clear) or in the reply as a source to supply (when not clear).
- No fact, source, person, team or number appears that is not in the request. Where something is missing, the output says "not in the evidence".

## Output contract

When the calling workflow specifies a format (for example a JSON object with named keys), follow it exactly. Otherwise produce, in this order:

1. **Verdict and one-sentence summary.**
2. **Template table**: field, status, quote.
3. **Screening questions**: number, question, status, evidence, gap.
4. **Fail rules**: rule, triggered, why.
5. **Claims**: claim, where, who, source or "none", classification.
6. Either the **reply to the requester** (not clear) or the **one-page overview** and **assumptions log** (clear).

Templates for the reply, the overview and the assumptions log are in [references/templates.md](references/templates.md).

## Quality bar

- Every judgement is backed by a quote or by "not in the evidence".
- The reply to the requester can be answered field by field without a meeting.
- The overview fits on one page and contains no requirement or design the request did not state.

## Common failure modes

| Failure | Why it happens | Prevention |
|---|---|---|
| Accepting a named solution as the requirement | The request reads as a clear instruction | Restate the problem without the solution; record the solution as an idea to test |
| Treating a confident number as evidence | It is specific, so it feels sourced | Ask "who measured this, and where?" If nobody, it is an assumption |
| Writing requirements for an unclear request | Wanting to be helpful | Screening output for "not clear" is questions only |
| Inventing a source, contact or figure to fill a field | Pattern completion | Write "not in the evidence" |
| Vague questions back to the requester ("please add more detail") | Summarising instead of listing | Name the field and the exact thing to add |

## Worked example

A fictional city library service receives: "Members keep asking for a renew-by-text service like the one the next county has. Loads of people miss due dates. We want it live before the summer reading scheme."

- Template: problem partial (missed due dates; solution named), target users partial ("members", no count), evidence blank ("loads of people" has no source), why now filled (summer scheme), success measure blank.
- Fail rules: 1 triggered (names a solution), 3 triggered (no measure), 2 and 4 not triggered.
- Verdict: **not clear**. Reply asks for: how many members miss due dates per month and where that figure comes from; the outcome to measure (for example late returns per month) with today's value; which branches are involved; the problem in the members' words without the proposed service.

More examples, including a clear request and a resubmission, are in [references/examples.md](references/examples.md). The full default checklist with guidance on each status is in [references/checklist.md](references/checklist.md).
