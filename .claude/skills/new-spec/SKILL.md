---
name: new-spec
description: Start a feature, bug fix or chore the spec-driven way. Creates docs/specs/NNN-name/ and writes intent.md, then spec.md, then plan.md, stopping for human approval after each. Use when the user wants to start new work, or asks for an intent, spec or plan.
license: MIT
compatibility: Any git repo. Written for Claude Code and OpenAI Codex.
metadata:
  author: Nadeem Dev.
  version: "1.0"
---

# New spec

Every piece of work is written down before it is coded: intent (what and why,
in the owner's words), spec (requirements and design), plan (files, steps,
tests). A human approves each file before the next one starts. No code is
written until the plan is approved.

## 1. Set up

1. Find the next number: the highest `NNN` folder in `docs/specs/`, plus one.
   Start at `001`.
2. Pick a short name, lowercase with hyphens: `002-triage`, `007-fix-timeout`.
3. Pick the kind:
   - **feature** or **fix**: intent, spec and plan.
   - **chore** (tooling, docs, clean-up): plan only.
4. Suggest the branch; the user creates it:
   `git switch -c feature/NNN-name` (or `fix/` or `chore/`).
5. Create `docs/specs/NNN-name/` and copy the files you need from
   `assets/`. Fill in `{{TITLE}}` and `{{OWNER}}`.

## 2. Intent

- Ask the owner, one question at a time: what can't they do today, who is
  affected, what better looks like, any constraints, anything undecided.
- Write `intent.md` in their words: first person, plain sentences, their
  grammar fixed but their way of saying it kept. No technical terms.
- Leave `Status: draft`. **Stop** and ask the owner to read it. Move on only
  when they approve; then set `Status: approved`.

## 3. Spec

- Write `spec.md`: numbered requirements, the design, numbered acceptance
  criteria that a test can prove, and what is out of scope.
- Answer every open question from the intent, or carry it forward.
- **Stop** for approval, then set `Status: approved`.

## 4. Plan

- Write `plan.md`: a table of files, small steps that each end with the
  project's checks passing, and a test plan with every acceptance criterion
  mapped to a test.
- **Stop** for approval, then set `Status: approved`.

## 5. Build and close

- Build only from the approved plan, one step at a time.
- When every step is done, set the plan to `Status: built`.
- When every acceptance criterion has a passing test and all checks pass, set
  it to `Status: tested`.
- Give the commit command; do not run it.

## Statuses

| File | Statuses |
|---|---|
| `intent.md` | draft → approved |
| `spec.md` | draft → approved |
| `plan.md` | draft → approved → built → tested |

## Rules

- One file at a time. Never write the next file before the current one is
  approved.
- Never write code for work whose plan is not `approved` or `built`.
- If the work changes while building, stop and update the spec and plan first.
