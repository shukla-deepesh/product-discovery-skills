# Output templates

## Answers

```json
{"answers": [
  {"qid": "Q1", "status": "answered",
   "answer": "Two to six sentences, each supported by a citation.",
   "citations": [{"id": "FB-012", "quote": "exact words from that record"}]},
  {"qid": "Q2", "status": "not_in_evidence",
   "answer": "One sentence naming what is missing.",
   "citations": []}
]}
```

Some pipelines name the missing status differently (for example `not_in_retrieved`). Use the name the workflow gives.

## Theme tags

```json
{"codes": [
  {"id": "FB-012", "themes": ["REMINDERS"]},
  {"id": "FB-090", "themes": ["OTHER"]}
]}
```

## Theme list (input) format

```
REMINDERS: the customer did not get, see or act on a reminder in time
FINES: the amount, fairness or payment of fines
OTHER: none of the above
```

Good theme lists have short codes, one-line descriptions that say what is in and out, and an OTHER code. Propose a list only when asked, and mark it as a proposal for the user to approve.

## No-work reply

When a workflow sends a slot with nothing to do (for example the text `NO_WORK`), reply exactly with what the workflow asks for, typically `{"none": true}`.
