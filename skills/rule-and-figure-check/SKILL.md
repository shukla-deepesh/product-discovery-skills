---
name: rule-and-figure-check
description: Checks requirements, user-facing wording and stated figures against rules and reference figures that the user supplies, and reports each breach or mismatch with word-for-word quotes, the rule or reference it was checked against, and a compliant rewording that keeps the underlying need. Holds a method only, never rules or figures of its own. Use this skill whenever someone asks to check claims, copy, prices, percentages or requirements against guidelines, brand, legal, privacy or data rules, wants a compliance or fact check before something reaches customers, or is merging requirements from several teams that quote different numbers, even if they do not say "rule check".
license: Apache-2.0
metadata:
  author: Deepesh Shukla
  version: 0.1.0
---

# Rule and figure check

Check what people want to say or build against the rules and reference figures they have given you. The value of this check comes from its discipline: it only uses supplied rules and figures, quotes both sides exactly, and offers a fix that keeps the need intact. It holds no rules or numbers of its own.

## Terms

- **Rule**: a written constraint supplied in the inputs (for example "Show running costs as estimates, never as guaranteed"). Rules may have IDs.
- **Reference figure**: a supplied number with its source and date (for example "Standard tariff: 24.5p per unit, supplier price list, January").
- **Claim**: a figure stated in a requirement, finding or piece of wording.
- **Breach**: wording or a need that, followed as written, would break a rule's words.
- **Reframe**: a rewording that keeps the underlying need and complies with the rule.

## When to use

- Before wording, figures or requirements are shown to customers or committed to a backlog.
- When several teams or segments state figures for the same thing and they need reconciling.
- When asked "does this comply with our guidelines?" and the guidelines are supplied.

## When not to use

- No rules or reference figures are supplied. Say so and return no flags; checking against remembered rules makes the result unverifiable.
- The task is legal advice or a final compliance sign-off. This check prepares the ground for the people who sign off.
- The task is to find themes in feedback (use evidence-synthesis).

## Inputs

1. The items to check: requirements, findings, wording or claims, each with an ID if available.
2. Rules (a RULES section or file).
3. Reference figures with sources (a REFERENCE FIGURES section or file). Background pages may also contain figures.
4. Optional: the output format the workflow expects.

## Method

```
Check progress
- [ ] 1. Confirm rules and reference figures were supplied
- [ ] 2. List every figure in the items to check
- [ ] 3. Check each figure against the references
- [ ] 4. Check each item against each rule
- [ ] 5. Write reframes for every breach
- [ ] 6. Validate quotes and coverage
```

### Step 1: Confirm the inputs

If both rules and reference figures are missing, return empty results with a note. If only one is missing, check what you can and say what you could not check.

### Step 2: List the figures

Every price, cost, rate, percentage, count, duration, distance, temperature or date stated in the items is a figure to check. Copy each one with its surrounding words.

### Step 3: Check each figure

1. Find a reference that measures the same thing, for the same place, group and period.
2. Compare like with like: units, tax treatment, time period, rounding. Convert only when the reference gives what you need to convert.
3. If the reference gives a range, the claim is consistent only if it falls inside it.
4. Give a verdict:
   - **contradicts**: a comparable reference exists and the claim is outside it;
   - **consistent**: a comparable reference exists and the claim matches;
   - **unverifiable**: nothing comparable was supplied.
5. Copy the claim and the reference word for word, name the reference's file or section, and add one line on the difference ("claim is below the lowest reference price").

### Step 4: Check each item against each rule

A rule applies when following the item as written would break the rule's words. For each breach, record the item's words, the rule's ID (or none), the rule's words, and one sentence on why. Do not flag what no rule covers, and do not invent rules, even obvious-seeming ones.

### Step 5: Write the reframe

Keep the need; change the wording or the mechanism. "Guaranteed savings of 30 a month" under a rule allowing only estimates becomes "Estimated savings, shown as a range with the assumptions used". A reframe that drops the need ("remove the savings figure") is a last resort; say why if you use it.

### Step 6: Validate before you finish

- Every quote appears word for word in its source.
- Every figure from step 2 has a verdict.
- Every breach names a rule that exists in the inputs.
- No rule or figure was used that the inputs do not contain.

## Output contract

Follow the workflow's format when one is given. Otherwise return two lists:

- **figure_checks**: claim quote, where it came from, verdict, reference quote, reference file, note.
- **rule_flags**: item quote, rule ID, rule quote, why, reframe.

Field-level templates and patterns of common breaches are in [references/templates.md](references/templates.md).

## Quality bar

- A reviewer can confirm every flag by finding both quotes.
- "Unverifiable" is used honestly; it is a finding, not a failure.
- Each reframe would pass the same rule if checked again.

## Common failure modes

| Failure | Prevention |
|---|---|
| Using rules from general knowledge | Check only supplied rules; note gaps as open questions |
| Comparing a figure with a reference for a different period, place or unit | Match what is measured before comparing |
| Paraphrasing the rule or the claim | Copy both word for word |
| Reframes that delete the need | Rewrite the mechanism, keep the outcome the user wanted |
| Flagging style preferences as breaches | A breach must break a rule's words |

## Worked example

Fictional inputs for a home-energy supplier's app:

- Rule R2: "Savings must be shown as estimates with the assumptions stated."
- Reference: "Average standing charge: 53p per day (supplier price list, current edition)."
- Item F1: "Show customers they will save 30 a month by switching tariff."
- Item F2: "Standing charge is about 40p a day."

Results:

- Figure check: F2 "about 40p a day" **contradicts** "53p per day" (price list); claim is below the reference.
- Rule flag: F1 "they will save 30 a month" breaks R2 "Savings must be shown as estimates with the assumptions stated"; it promises a fixed saving. Reframe: "Show an estimated monthly saving as a range, with the usage and tariff assumptions listed."

More examples, including ranges, unit mismatches and multiple segments, are in [references/examples.md](references/examples.md).
