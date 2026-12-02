# Templates

## MVP (Markdown)

```
### MVP scope
1. <what the user does or sees>
2. ...

### Non-goals
1. <what is left out>: <why: decision ID, rule, or later phase>

### Assumptions
- <what must be true>

### Open questions
- <conflict or gap no decision covers>, or "None"
```

## Epic (one entry)

| Field | Content |
|---|---|
| id | E1, E2, ... |
| name | Short, outcome-focused |
| goal | One sentence: the outcome when this epic is done |
| summary | One or two sentences of scope |
| in_mvp | true or false |
| covers | Scope item IDs (empty when not in the MVP) |
| non_goals | What this epic will not do |
| depends_on | Epic IDs |
| acceptance_outline | Two to four bullet outcomes that show the epic is done |
| value, time_criticality, risk_opportunity, job_size | 1, 2, 3, 5, 8, 13 or 20 |
| score_reasons | One sentence |
| sources | Decision IDs, page or file names used |

## Epics (JSON)

```json
{"epics": [
  {"id": "E1", "name": "Collection calendar service", "summary": "One or two sentences.",
   "in_mvp": true, "covers": ["S4"], "depends_on": [],
   "value": 8, "time_criticality": 5, "risk_opportunity": 8, "job_size": 5,
   "score_reasons": "Core used by reminders; removes the main data risk (D2).",
   "sources": ["decision D2"]}],
 "assumptions": ["one line each"]}
```

Pipelines may omit goal, non_goals and acceptance_outline from the JSON; include them only if the workflow's shape has those keys.
