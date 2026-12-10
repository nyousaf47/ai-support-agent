# new-spec

Starts a feature, fix or chore the spec-driven way. It creates
`docs/specs/NNN-name/` and writes `intent.md`, then `spec.md`, then `plan.md`,
stopping for human approval after each. No code is written before the plan is
approved.

Workflow step: **2, for every piece of work.** Set up the project first with
[new-python-project](../new-python-project/).

## The workflow

Based on Anthropic's
[AI-native SDLC playbook](https://claude.com/resources/articles/the-ai-native-sdlc-playbook):
write down what you want before any code, and have a human approve each step.

```
intent ──approve──▶ spec ──approve──▶ plan ──approve──▶ build ──▶ tested ──▶ commit
```

- `intent.md`: what and why, in the product owner's own words
- `spec.md`: requirements, design, acceptance criteria
- `plan.md`: files, steps, and a test for every acceptance criterion

The build follows the approved plan one step at a time, each step ending with
passing checks.

## Files

```
new-spec/
├── SKILL.md        # Required: frontmatter + the steps the agent follows
├── README.md       # This file
└── assets/         # Starting shape for each spec file
    ├── intent.md
    ├── spec.md
    └── plan.md
```

## Statuses

| File | Statuses |
|---|---|
| `intent.md` | draft → approved |
| `spec.md` | draft → approved |
| `plan.md` | draft → approved → built → tested |

A chore (tooling, docs, clean-up) needs only `plan.md`.

## Install

Copy this folder, keeping its name, into:

| Tool | Path |
|---|---|
| Claude Code | `.claude/skills/new-spec/` |
| OpenAI Codex | `.agents/skills/new-spec/` |

## Use

- Ask: "start a new feature", "write the intent for X". The agent picks the
  skill from its description.
- Or call it by name: `/new-spec` (Claude Code), `$new-spec` (Codex).

## Requirements

A git repo. Branches are named after the spec folder: `feature/NNN-name`,
`fix/NNN-name`, `chore/NNN-name`.

## Validate

```bash
skills-ref validate ./new-spec
```

Format: [Agent Skills specification](https://agentskills.io/specification).
