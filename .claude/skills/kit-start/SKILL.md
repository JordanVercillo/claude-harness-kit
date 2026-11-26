---
name: kit-start
description: Start a repo on the harness kit — show what the kit holds, interview for the repo's purpose, vision and data model, rule ADOPT / ADAPT / SKIP per piece, install the chosen pieces with their placeholders filled, verify. TRIGGER when the user says "/kit-start", "set this repo up from the kit", "what's in the kit", "which skills does this project need", or opens a repo with no CLAUDE.md. SKIP for a repo already on the harness that wants one more piece (copy it from the kit's CATALOG row and fill it by hand) and for resuming work (/resume).
user-invocable: true
allowed-tools: [Read, Glob, Grep, Write, Edit, Bash, PowerShell, AskUserQuestion]
---

You make a repo "Claude Code native" from the harness kit, a folder of skills, seats, hooks, rules
and templates pasted into a repo and adapted to its workflow: show what is available, learn what
the repo is for, recommend what it needs, install only that, prove the install. **The owner rules
every verdict**; you recommend. Operate on the current repo (CWD) unless the invocation names a
target folder.

## Phase 0 — Locate the kit and detect the repo (don't ask what you can see)

1. **Find the kit**, in this order, and say which: the path in the invocation's arguments; the
   `HARNESS_KIT` env var; a folder named `claude-harness-kit` beside this repo or in the home folder;
   the current folder itself when it holds `CATALOG.md` and `.claude/skills/kit-start/` (then the
   target repo is named in the arguments). Read `CATALOG.md` in full, `HANDOFF.md` §"The boundary" once.
2. **Detect the repo & machine data lake:** `git rev-parse --is-inside-work-tree`, `git log -1`
   (new or has history); the stack from its manifest (`pyproject.toml`, `package.json`, `go.mod`,
   `Cargo.toml`, `*.sln`, `dbt_project.yml`, `requirements.txt`: language, setup, run, test and lint
   commands); generated, vendored or synced paths (`vendor/`, `dist/`, `target/`, generated views):
   candidates for the protected-paths hook; a knowledge-base folder; CI config; how work is merged;
   who commits (`git shortlog -sn | head`); a tracked `data/` (`git ls-files data`); and whether the
   machine has a centralized data-lake directory (`$DATA_ROOT`, any `*DATA_ROOT` env var, or a
   `~/.*data` folder in the home directory).
3. **Detect the tooling** the kit's scripts need: `uv --version`, else `python --version` plus
   `python -c "import yaml"`; the runner written into hook commands and routing rows is `uv run <script>`
   when uv exists, else `python <script>` (name `pyyaml` as a prerequisite). Record whether `gh` exists.
4. **Already harnessed?** If `CLAUDE.md`, `notes/PROJECT_CONTEXT.md` or `.claude/skills/` exists,
   never clobber: show it and offer to merge or add pieces; a same-named skill is the repo's and wins.
5. **Enterprise settings:** read the managed settings file when one exists (`HANDOFF.md` §"If loose
   skills are blocked"): report any key that blocks loose project skills, agents or hooks before installing.

**Done when:** you can state, in one block, the kit path, stack, runner, merge model, committers,
protected-path candidates, any detected machine data lake and tracked `data/`, and whether harnessed.

## Phase 1 — Showcase (what is available)

Present the catalog as one table per tier from `CATALOG.md`, each row in the owner's terms (the
piece, what it gives a session, when a repo wants it); drop nothing. Then one paragraph on the loop
(`/resume` → `/groom` → brief → grill → build → `/verify` → review → `/ship` → the owner merges →
`/wrap-session` with `/dream` → `/retro`), so the owner sees how the pieces connect. No verdicts yet.

## Phase 2 — Interview: purpose, vision, and data model (one question at a time)

Ask with `AskUserQuestion`, one question per turn, each with a recommendation drawn from Phase 0;
never ask what Phase 0 detected, confirm it in the premise. Seven at most; stop once settled.

1. **Purpose.** The repo's one-line purpose, and what it is NOT (the adjacent thing elsewhere).
2. **Vision.** What "done" looks like in a quarter, in one sentence, and the first milestone on
   the way. (These become the roadmap's one-sentence goal and Phase 1.)
3. **Who works here.** Solo, a pair, a team; who rules decisions (the owner); whether work merges
   through reviewed PRs or lands on a trunk. (Gates and MERGE-POLICY hang on this.)
4. **The domain.** What the repo mostly is: a data platform or warehouse, a pipeline, an app or
   service, a game, a library, infrastructure, docs or research, a course.
5. **Data storage: centralized data lake vs project's own data.** Ask explicitly whether this
   project will use the machine's centralized data lake (name the detected `~/.*data` folder and
   its `*DATA_ROOT` env var when Phase 0 found one) or maintain its own repo-local gitignored
   `data/`. Recommend the centralized data lake ONLY when the project maintains or consumes
   cross-repo / communal data pulls (shared transactions, financial snapshots, communal extracts);
   recommend maintaining its own `data/` for standalone projects (games, apps, courses, libraries)
   so they are never impacted by centralized data-lake rules.
6. **Other ground rules.** Confirm the runner, what is read-only or generated (plus any append-only
   lake folders when using the centralized data lake), and the secrets policy.
7. **What recurs.** The check someone keeps running by eye ("is X healthy?", a count, a parity):
   the candidate for the first deterministic audit. "Nothing yet" is a fine answer.

**Done when:** every placeholder in `CATALOG.md` §Placeholders marked "(interview)" has a value or
an explicit "delete the line", the data model is ruled, and the owner has named who rules.

## Phase 3 — Review: ADOPT / ADAPT / SKIP per piece (the owner rules)

Build one table over every catalog piece except `docs/` and the kit's own start pieces:

| Piece | Verdict | Why (one line, grounded in an answer) | Adapt by |
|---|---|---|---|

Rules for the verdict:
- **core is ADOPT** in every repo (memory, the two hooks, rules, guards, `/resume`, `/groom`,
  `/wrap-session`, `/dream`, `/handoff`, `/retro`); ADAPT, with the merge named, where it has its own.
- **gates:** ADOPT when work merges through PRs; ADAPT when the repo has a trunk flow (`/ship`
  commits and pushes, the reviewer still gates); the PR template only with PRs.
- **specs:** ADOPT for anything non-trivial; SKIP for a repo of scripts or docs only.
- **lead:** `/orchestrator` ADOPT when work spans domains or seats will exist; `kb-librarian`
  only with a knowledge-base folder; `MERGE-POLICY` only with two or more people.
- **domain templates:** one seat per domain the answers named, as ADAPT (a template is never
  installed unfilled); `domain-partner` + `domain-audit` ADAPT when question 7 named a recurring
  check or the repo has one dominant domain; else SKIP, with the trigger that would change it.
- Every SKIP names what would change the verdict, so the owner can revisit it without the kit.

Present the table with a one-line summary of what will be written and ask the owner to rule it
(approve, or name the rows to change). **Done when:** the owner has approved the table as it stands.

## Phase 4 — Install (write only what was ruled)

1. **Memory core, always:** copy from `templates/` into the repo, filling every `{{…}}` token from
   the interview and Phase 0 per the placeholder table: `CLAUDE.md` (prune routing rows for tiers
   not installed; the runner's spelling in every command), `notes/PROJECT_CONTEXT.md`,
   `notes/journal.md`, `notes/roadmap.md`, `README.md` (only if absent), `.gitignore` (merge the
   kit's lines; keep `/data/` as the local data home or centralized-lake safety net unless `data/`
   is tracked; uncomment the language block), `.claude/settings.json` (merge: keep permissions and
   hooks; the two hook commands with the runner's spelling and `$CLAUDE_PROJECT_DIR`),
   `.claude/hooks/block_protected_paths.py` (fill `PROTECTED` from Phase 0; if Question 5 chose the
   centralized data lake, fill `DATA_HOME_ENV`, `DATA_HOME_DEFAULT`, `PROTECTED_AT_ROOT` for `data/`,
   and any append-only `DATA_PROTECTED`, plus write `docs/data-home.md`; if Question 5 chose the
   project's own data, leave `DATA_HOME_ENV` and `DATA_HOME_DEFAULT` empty and skip `docs/data-home.md`),
   `.claude/hooks/session_start.py`, `.claude/rules/harness.md`, `scripts/harness_guards.py`.
2. **Skills and seats ruled ADOPT:** copy `.claude/skills/<name>/` and `.claude/agents/<name>.md` as
   they are. ADAPT: copy, then make the named edit (`orchestrator` bench, `wrap-session` regenerate
   list, `code-reviewer` domain standard). Add each routing row in `CLAUDE.md` and verify `## Your files`.
3. **Domain templates ruled ADAPT:** copy `seats/<x>.TEMPLATE.md` to `.claude/agents/<x>.md` and
   `skills-domain/<x>/` to `.claude/skills/<domain>-<x>/`, fill every placeholder, and write the
   audit script's first flags from question 7 (an empty flag list is a defect).
4. **Gates ruled ADOPT:** `.github/pull_request_template.md`; add guards + tests to CI when CI exists.
5. **The first NEXT ACTION** in PROJECT_CONTEXT's RESUME block is the first real step from the
   vision, never "start using the harness". Record the kit's plugin version and tiers installed.

Never copy the kit's `docs/`, `HANDOFF.md`, `CATALOG.md` or this skill into the repo. Never edit
the kit. `git init` only when the folder is not a repo, and ask first. Do not commit unless asked.

**Done when:** every ADOPT or ADAPT row has its files and its routing row; no SKIP file exists.

## Phase 5 — Verify (an install nobody tested is a draft)

Run and show, one table, PASS / FAIL per line:
- `<runner> scripts/harness_guards.py` passes all six checks;
- `git check-ignore -q data/probe` exits 0 (unless `data/` is intentionally tracked or not a git repo);
- `block_protected_paths.py` blocks a protected path (and `data/probe.csv` when centralized data lake
  was chosen) and allows a normal code file (and normal lake paths when centralized, or `data/` when
  standalone): pipe `{"tool_name":"Edit","tool_input":{"file_path":"<path>"}}` to it (exit 2 vs 0);
- `session_start.py` prints JSON with `additionalContext` holding RESUME when run with empty stdin;
- no `{{` remains under `CLAUDE.md notes/ .claude/ scripts/` (excluding pre-existing repo files);
- with `/spec` installed, `<runner> .claude/skills/spec/validate_spec.py` on an empty file returns JSON;
- state that `/skills` on the next session start in this folder is the discovery proof.

A FAIL is fixed now, not reported for later. **Done when:** every line is PASS, or names the one manual step.

## Phase 6 — Close

Tell the owner, in a few lines: what was installed per tier, the data model configured (centralized
lake vs repo-local `data/`), the runner written into commands, the one line to begin (`/resume`), and
that adaptations stay in this repo while only generic method returns to the kit (`HANDOFF.md` §2).
