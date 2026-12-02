# Product delivery skills

Five reusable agent skills that take a product idea from an incoming request to user stories a delivery team can pick up. Each skill is a folder with a `SKILL.md` (instructions an agent follows) and a `references/` folder (checklists, templates and worked examples the agent reads when it needs them).

The skills hold methods, not content. Everything specific to a product, organisation or feature (the request, the evidence, the rules, the reference figures, the personas, the Definition of Ready) comes in as input. That is what makes them reusable across teams and features.

Author: Deepesh Shukla. Licence: Apache 2.0.

## The skills

| Skill | Stage | What it does |
|---|---|---|
| [request-screening](skills/request-screening/SKILL.md) | Intake | Decides whether a request is clear enough to act on; returns questions for the requester, or a one-page overview and an assumptions log |
| [evidence-synthesis](skills/evidence-synthesis/SKILL.md) | Discovery | Answers questions and tags themes across customer comments or documents, with cited IDs and verbatim quotes; leaves counting to code |
| [rule-and-figure-check](skills/rule-and-figure-check/SKILL.md) | Validation | Checks needs, wording and figures against supplied rules and reference figures; proposes compliant rewording |
| [epic-definition](skills/epic-definition/SKILL.md) | Definition | Cuts an MVP with non-goals, splits it into epics with dependencies and WSJF inputs for code to rank |
| [story-standards](skills/story-standards/SKILL.md) | Delivery | Writes and checks user stories against INVEST and a Definition of Ready, with happy and unhappy Given/When/Then criteria |

## How they chain

```
 Incoming request
        │
        ▼
 request-screening ──► not clear ──► questions back to the requester ──┐
        │ clear                                                         │
        ▼                                                               │
 one-page overview + assumptions log  ◄──────────── resubmission ◄──────┘
        │
        ▼
 evidence-synthesis  (what do customers and documents actually say?)
        │
        ▼
 rule-and-figure-check  (do the needs, wording and figures respect the rules?)
        │
        ▼
 people decide conflicts  ──►  decisions D1, D2, ...
        │
        ▼
 epic-definition  (MVP, non-goals, epics, WSJF inputs; code ranks)
        │
        ▼
 story-standards  (stories meeting the Definition of Ready)
```

Each skill can also be used on its own.

## Design principles shared by all five

- **Inputs, not memory.** Rules, figures, personas and checklists come from the inputs. Missing information is reported as "not in the evidence" (or "not in the inputs"), never filled in.
- **Traceable output.** Judgements quote their source or cite an ID, so a reviewer can check them.
- **Code does arithmetic.** Counts, trends and rankings (such as WSJF) are left to code so they are exact and repeatable.
- **Validate before finishing.** Every skill ends with a checklist the agent runs against its own output.
- **Workflow format wins.** When a calling workflow defines an output format (for example a JSON shape), the skill follows it.

## Using the skills

### As a custom Git skill in an agent studio

Most agent platforms that support skills can load them from a Git repository:

1. In the platform's skills area, choose to add a custom skill from Git.
2. Give the repository URL and, if asked, the path of the skill folder (for example `skills/request-screening`).
3. Choose "public repository / no credential" for a public repository.
4. Attach the skill to the agent that should use it, and mention the skill by name in the agent's instructions ("Screen the request with the request-screening skill").

Check your platform's documentation for the exact steps; menu names differ.

### As pasted instructions (fallback)

If the platform cannot attach skills, paste the body of `SKILL.md` (everything after the second `---` line) at the end of the agent's system prompt under a heading such as "SKILL: request-screening". The references are optional extras; paste the relevant one only if the agent needs it and the prompt has room.

### With a general-purpose assistant

Upload or paste the `SKILL.md` and ask the assistant to follow it for your task.

## Adapting and extending

- **Your own checklist or Definition of Ready**: supply it as input; the skills use it in place of their defaults.
- **Your own rules and figures**: supply them as input to rule-and-figure-check; the skill holds none.
- **A new skill**: follow [CONTRIBUTING.md](CONTRIBUTING.md) and run the validator.

## Validating

```
python3 scripts/validate_skills.py
```

Checks every `SKILL.md` for frontmatter, naming, description length, body length and working links to references. Exit code 0 means all checks passed.

To keep organisation, client or project names out of your skills, list them one per line in a plain-text file kept outside the repository and run `python3 scripts/validate_skills.py --banned-terms path/to/terms.txt`.

## Versioning

Semantic versioning, recorded per skill in `metadata.version` and for the repository in [CHANGELOG.md](CHANGELOG.md): patch for wording, minor for a new step or rule, major for a changed output contract.

## Licence

Apache License 2.0. See [LICENSE](LICENSE).
