# Claude Code harness kit

## Executive summary

| | |
|---|---|
| **WHAT** | A ready-made set of working rules and tools that makes an AI coding assistant (Claude Code) dependable on long software projects. One command installs it into any project. |
| **WHY** | Left alone, AI coding assistants forget everything between sessions, report work as finished without proving it, and can ignore written rules. That makes them risky on work that lasts weeks. |
| **WHEN** | Grown out of real projects since July 2026, with a rule added each time a session went wrong. Packaged as this kit in November 2026 and still maintained. |
| **WHO** | For developers and teams who use Claude Code on projects that last longer than a day. A person stays in charge throughout: they approve the plan and the final change. |
| **HOW** | The assistant starts every session by reading a short project memory and ends by updating it. It works from a plan the person has approved, proves its work with automatic checks and a second, independent AI review, and is blocked from touching protected files. No change is accepted until the person approves it. |

## Overview

A paste-able way of working with Claude Code: skills, seats (subagents), hooks, rules and
templates that make a coding agent dependable on a real, long-lived repo. Every session starts
warm from a living memory, nothing is built without a spec, nothing merges without a check the
agent ran and a reviewer who read the diff cold, and a human owner merges.

Paste the pieces a repo needs, adapt them to its workflow, keep the rest in the kit.
`/kit-start` does that for you in one guided pass.

## Why it exists

Out of the box, a coding agent fails long-running work in three predictable ways:

1. **It starts cold.** Each session re-derives the project from the code and spends its context
   before it does any work. Decisions made last week are rediscovered, or contradicted.
2. **"Looks done" is its only signal.** Without a check that returns pass or fail, it reports
   success it has not proven.
3. **Rules in prose are advisory.** A line in `CLAUDE.md` that says "never edit this folder" is a
   suggestion the model can still ignore.

The kit answers each one with a mechanism, not a reminder: a budgeted memory the agent reads
first and writes back last, gates that turn "done" into evidence, and hooks that turn the rules
that must hold into hard blocks.

## How a session runs

```mermaid
flowchart LR
  R["/resume: read the memory, prove the state"] --> G["/groom: the owner rules the backlog"]
  G --> B["session brief: goal, plan, Done-when"]
  B --> Q["/interview-me: the owner confirms the brief"]
  Q --> O["/orchestrator: one expert seat at a time"]
  O --> V["/verify: every check the repo names"]
  V --> C["code-reviewer: reads the diff cold"]
  C --> S["/ship: a PR with the evidence"]
  S --> M{"the owner merges"}
  M --> W["/wrap-session: write back, sort the tech debt"]
  W -.-> R
```

The human stays in the loop at the three points that matter: they rule the backlog, they confirm
the plan before any agent is briefed, and they merge. The agent never merges its own work.
[`docs/WORKFLOW.md`](docs/WORKFLOW.md) walks the whole loop, step by step.

## What you get

| Problem | Mechanism | Pieces |
|---|---|---|
| Context management | A living memory with line budgets (a 20-line RESUME block, 150 lines per file), an append-only journal of lessons, and a consolidation pass every fifth session | `templates/notes/`, `/resume`, `/wrap-session`, `/dream`, the SessionStart hook |
| Spec before code | A spec with a validator, an interview that resolves the ambiguous parts, and numbers labelled PROPOSED until the owner rules them | `/spec`, `/interview-me` |
| Verification | One table of every check command the repo names, each pass or fail | `/verify`, `templates/scripts/harness_guards.py` |
| Independent review | A read-only reviewer seat with a fresh context and CONFIRMED / PLAUSIBLE verdicts | `.claude/agents/code-reviewer.md` |
| Guardrails | A PreToolUse hook that hard-blocks edits to protected or generated paths; a SessionStart hook that loads the memory and the branch state | `templates/hooks/` |
| Orchestration | One lead briefs one expert seat at a time; each seat owns its files, so two writers never touch one file | `/orchestrator`, `seats/` |
| Delivery | PRs sized to the change, carrying acceptance evidence and merge risk | `/ship`, the PR template, `MERGE-POLICY.md` |
| Learning loop | A retro when the harness fought back; a defect class found twice is closed by a check | `/retro`, `diagnose` |

## Sixty-second start

> **Starting a new repo?** Follow [the playbook](docs/WORKFLOW.md#4-starting-a-new-repo-the-playbook)
> in order: name it once, create the remote empty, bootstrap, keep real values out of every
> commit, prove the history clean, then push. The steps below install the kit; the playbook is
> the whole path from an empty folder to the first slice.

1. Put this folder somewhere stable (beside your repos, or `~/claude-harness-kit`).
2. Install the startup skill once, at user scope, so it works in every repo:
   copy `.claude/skills/kit-start/` to `~/.claude/skills/kit-start/`
   (Windows: `%USERPROFILE%\.claude\skills\kit-start\`).
3. Open the target repo in Claude Code and run:

   ```
   /kit-start <path to this folder>
   ```

   It detects the repo and its tooling, shows the catalog, asks seven questions (purpose,
   vision, who works there, the domain, where data lives, the ground rules, what recurs),
   recommends ADOPT / ADAPT / SKIP per piece, installs what you rule, and proves the install.
4. Begin with `/resume` (it grooms the backlog with you and grills you on the session brief before
   any work starts); end every working session with `/wrap-session` (it sorts the tech debt and
   consolidates the memory).

Prerequisites: Claude Code, git, Python 3.11+ with `uv` (or `python` plus `pyyaml`; the startup
skill writes whichever it finds into the hook commands). `gh` is optional (`/ship` uses it).

## A first session, end to end

```text
/kit-start ~/claude-harness-kit
    detects the repo, asks the seven questions, installs CLAUDE.md, notes/, the hooks and the
    pieces you ruled ADOPT, then runs the guards to prove the install
/resume
    reads notes/PROJECT_CONTEXT.md, checks the repo's health, grooms the backlog with you and
    drafts the session brief; you confirm it before any work starts
(the build)
    /orchestrator briefs one seat at a time on a branch; /verify runs every check;
    code-reviewer reads the diff cold; /ship opens the PR with the evidence; you merge
/wrap-session
    checks the brief against its Done-when lines, sorts the tech debt, updates the memory and
    the journal, commits and pushes, so the next /resume starts warm
```

## What is in here

| Folder | Holds |
|---|---|
| `.claude/skills/` | the shared skills, ready to paste: `kit-start`, `resume`, `groom`, `wrap-session`, `dream`, `orchestrator`, `handoff`, `retro`, `diagnose`, `verify`, `spec` (+ validator), `interview-me`, `ship`, `co-work` (+ its `references/`) |
| `.claude/agents/` | the shared seats, ready to paste: `code-reviewer` (the review gate), `kb-librarian` |
| `templates/` | the repo-shaped pieces with `{{…}}` placeholders: `CLAUDE.md`, `notes/`, `.claude/settings.json`, the two hooks, the rule, the guards, the PR template, `MERGE-POLICY.md` |
| `seats/` | domain-seat templates: the generic shape, plus SQL, data-modeling, Python and testing seats |
| `skills-domain/` | the domain-partner orchestrator and the deterministic audit worker with its script skeleton |
| `docs/` | the workflow, the skill patterns, the audit pattern card: read, never installed |

`CATALOG.md` has every piece with what it gives, when a repo wants it, and how to adapt it.

## The principles behind it

Each of these was paid for once, in a real session that went wrong. The full list of ten is in
[`docs/WORKFLOW.md` §3](docs/WORKFLOW.md#3-the-principles-each-paid-for-once).

- **One home per fact.** Status, counts and baselines live in one file; everything else links to it.
- **Memory is budgeted.** A context file or a skill that grows past its budget fails a check.
- **A check you haven't seen fail isn't a check.** A new guard is broken on purpose before it counts.
- **Deterministic over prose.** Must-happen behaviour is a hook; conventions a script can check
  are guards in CI.
- **Gates cost less than the slice they guard.** Process that crowds out the work is a bug.

## How the kit itself is kept honest

The kit is generated from one canonical source by a build script; nothing in this folder is
hand-edited. The build rewrites or placeholders every personal or machine-local term, and a
deny-list fails the build on any that slip through. A separate check script holds the built kit
to what it promises (frontmatter, placeholders both ways, catalog parity, portable hooks, no
secrets, the skill budget), and each of its checks has been made to fail on purpose once.

## Taking it to work

`HANDOFF.md` covers carrying the kit to another machine or workplace: what to settle first, the
install, the first slice, and the one-way boundary (method goes in; nothing that names an
employer's systems, data or people ever comes back).
