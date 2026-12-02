---
name: evidence-synthesis
description: Answers questions and finds themes in a collection of customer comments, survey answers, support tickets, reviews, interview notes or documents, citing every statement to record IDs with verbatim quotes and saying "not in the evidence" instead of guessing. Leaves counting, totals and trends to code. Use this skill whenever someone asks what customers say about a topic, wants themes, pain points or voice-of-customer insight from feedback, asks "how many customers mention X", wants evidence for or against a feature idea, or asks questions over retrieved search results (RAG), even if they do not say "synthesis".
license: Apache-2.0
metadata:
  author: Deepesh Shukla
  version: 0.1.0
---

# Evidence synthesis

Turn a body of records (comments, tickets, reviews, notes, document passages) into answers and themes that a product team can trust. Trust comes from three habits: every statement points to the records it rests on, quotes are copied word for word, and anything the records do not say is reported as missing rather than filled in.

## Terms

- **Record**: one item in the collection, with an ID (for example a comment, a ticket, a paragraph). Records may carry fields such as date, channel or segment.
- **Corpus**: the whole collection. **Retrieved set**: the records a search step returned for one question; it may be a small part of the corpus.
- **Citation**: a record ID plus a short verbatim quote from that record.
- **Theme**: a label for what a record is about, from a list the user supplies or one you propose and the user approves.

## When to use

- "What do customers say about ...?", "What are the main complaints about ...?", "Is there evidence for ...?"
- Tagging records with themes so code can count them.
- Answering questions over search results in a retrieval (RAG) pipeline.

## When not to use

- The task is to compute counts, percentages or trends. Code computes those from tags; this skill produces the tags and the cited answers.
- The records are not supplied (for example "what do people generally think about X"). Say that evidence is needed.
- The task is to check figures against reference rules (use rule-and-figure-check).

## Inputs

1. Records, each with an ID. If records have no IDs, stop and ask for them or for permission to number them; uncitable evidence cannot be checked.
2. Either questions, or a theme list (code and description), or both.
3. Optional: which records were retrieved for which question.
4. Optional: the output format the workflow expects.

## Method

```
Synthesis progress
- [ ] 1. Check the inputs (IDs present, questions or themes present)
- [ ] 2. Read the records in scope (all of them, or the retrieved set per question)
- [ ] 3. Answer or tag, citing as you go
- [ ] 4. Separate what the records say from what they do not
- [ ] 5. Leave counting to code
- [ ] 6. Validate citations and coverage
```

### Step 1: Check the inputs

Confirm every record has an ID and that you know which records are in scope for each question. If a question depends on records you were not given, the answer must say so.

### Step 2: Read the records in scope

When a retrieved set is given, use only that set for that question, even if you know of other records. The retrieved set is what the pipeline can show to a reviewer.

### Step 3: Answer or tag

**Answering a question**

- Write two to six plain sentences.
- Support every statement with at least one citation: the record ID copied character for character, and a quote of about 3 to 15 words copied exactly from that record.
- Where records disagree, say so and cite both sides.
- If the records contradict the question's premise ("why do customers love X" when they complain about X), say so.

**Tagging records with themes**

- Tag every record in the package exactly once; do not skip or add records.
- Use only the theme codes supplied; a record may have several. Use OTHER when nothing fits.
- Tag on what the record says, not on what the writer might have meant.

### Step 4: Separate said from not said

If the records in scope do not answer the question, mark it **not in the evidence** (or the workflow's equivalent status) and state in one sentence what is missing. Do not fill the gap from general knowledge, and do not stretch a loosely related quote to fit.

### Step 5: Leave counting to code

Models miscount, especially over long lists. When a question asks "how many" or "is it rising", report only the cited records you used, note that the corpus may hold more that were not retrieved, and leave totals and trends to the code that counts tags. Never present an estimated count as a measured one.

### Step 6: Validate before you finish

- Every cited ID exists in the records in scope for that question.
- Every quote appears in the cited record exactly (case and spacing aside).
- Every question has an entry; every record to tag has exactly one entry.
- No statement lacks a citation; no number appears that you computed by eye.
Fix failures and check again.

## Output contract

Follow the workflow's format when one is given. Otherwise:

- **Answers**: for each question, an ID, a status of `answered` or `not_in_evidence`, the answer text, and a list of citations (`id`, `quote`).
- **Tags**: a list of `id` and `themes`.

JSON shapes that fit most pipelines are in [references/templates.md](references/templates.md).

## Quality bar

- A reviewer can verify every sentence by opening the cited records.
- Missing evidence is visible, not hidden.
- Minority views and contradictions are reported, not averaged away.

## Common failure modes

| Failure | Prevention |
|---|---|
| Quoting from memory with small wording changes | Copy and paste the quote; check it against the record |
| Citing an ID that was not in scope | Cite only IDs listed for that question |
| Counting by eye ("about 40 customers say...") | Cite what you used; leave counts to code |
| Answering a question the records do not cover | Use the not-in-evidence status and name the gap |
| Over-generalising from one vivid record | Say how many cited records support each point |
| Retrieval misses treated as absence | Say "not in the retrieved records", which is different from "customers never say this" |

## Worked example

Fictional records from a public library's feedback form:

- [FB-012] "I never see the reminder email until the book is already late."
- [FB-031] "Renewing online is fine but the reminder goes to my old address."
- [FB-044] "Would love a text a day before it is due."

Question Q1: "Why do members return books late?"

Answer (status answered): Members report not seeing reminders in time. One says the reminder arrives after the due date ([FB-012] "never see the reminder email until the book is already late") and another that it goes to an out-of-date address ([FB-031] "the reminder goes to my old address"). One asks for a text message the day before ([FB-044] "a text a day before it is due"). These are three retrieved records; the full collection may contain more.

Question Q2: "How much do late fines cost members per year?" Status: not in the evidence. None of the retrieved records mentions fine amounts.

More examples (theme tagging, contradictory evidence, a misleading premise) are in [references/examples.md](references/examples.md). A printable review checklist is in [references/checklist.md](references/checklist.md).
