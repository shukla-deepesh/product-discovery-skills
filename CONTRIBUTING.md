# Contributing

## Folder layout

```
skills/<skill-name>/
├── SKILL.md            required
└── references/         optional, one level deep
    ├── checklist.md
    ├── templates.md
    └── examples.md
```

## SKILL.md rules

1. **Frontmatter**: `name` (lowercase letters, digits and hyphens, at most 64 characters, same as the folder name), `description`, `license: Apache-2.0`, and `metadata` with `author` and `version`.
2. **Description**: third person; says what the skill does and when to use it, with the phrases people actually use; at most 1,024 characters. The description is what an agent reads to decide whether to load the skill, so include trigger phrases.
3. **Body**: under 400 lines. Sections in this order: purpose, terms, when to use, when not to use, inputs, method (with a copyable progress checklist), validation step, output contract, quality bar, common failure modes, worked example, links to references.
4. **Generic**: no organisation, client, product or case content. Examples use clearly fictional, neutral domains (a library, a gym, a utility, a council service).
5. **Inputs, not memory**: rules, figures, personas and checklists come from inputs. Tell the agent to write "not in the evidence" when something is missing.
6. **Explain why**: give the reason behind an instruction rather than shouting MUST.
7. **Define terms on first use** and keep terminology consistent across skills.
8. **No time-sensitive facts** (prices, dates, versions of other products).
9. **Workflow format wins**: if an output format is described, say that a calling workflow's format takes precedence.
10. **References**: link each from `SKILL.md` with a sentence saying when to read it; keep them one level deep.

## Before opening a pull request

```
python3 scripts/validate_skills.py
```

Fix every error. Add an entry to `CHANGELOG.md` and bump the skill's `metadata.version`.

## Attribution

Do not add tool or generator attribution lines to files. Authorship is recorded in the frontmatter `metadata.author`, the README and the LICENSE copyright line.
