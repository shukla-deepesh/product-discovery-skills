# Story template (JSON)

```json
{"stories": [
  {"id": "S1", "type": "story", "epic_id": "E2",
   "title": "Short, user-centred",
   "persona": "Persona name",
   "as_a": "Persona name and the situation that matters",
   "i_want": "capability",
   "so_that": "outcome for the persona, not a restatement of i_want",
   "acceptance_criteria": [
     {"id": "AC1", "kind": "happy", "given": "...", "when": "...", "then": "observable result"},
     {"id": "AC2", "kind": "unhappy", "given": "...", "when": "...", "then": "observable result"}],
   "non_functional": {"accessibility": "...", "performance": "...", "privacy": "...", "security": "..."},
   "customer_facing_numbers": [{"what": "...", "source": "evidence ID and description", "refresh_rule": "..."}],
   "dependencies": [{"name": "...", "type": "data source | system | sign-off | epic | story",
                     "status": "confirmed | in progress | not started | at risk | blocked | done"}],
   "estimate": 3, "labels": [], "evidence": ["E-3"], "ui": true, "open_questions": []}
 ],
 "notes": "one line, or empty"}
```

For a spike, replace persona, as_a, i_want and so_that with "question" and "timebox", and give a "done when" acceptance criterion.

Leave out non_functional keys you have nothing for; use empty lists rather than omitting list fields.
