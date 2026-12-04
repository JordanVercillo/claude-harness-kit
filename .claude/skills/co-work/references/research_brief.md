# Research brief: forging the expert co-worker

`/co-work` Phase 2 fills the `<…>` slots and hands the result, whole, to the research session as
its prompt. The session starts cold, so everything it needs is in this text or in files it names.

---

You are the **research lead** for a co-work engagement. Your job is to make an expert out of
evidence: build a cited dossier of the field below, then forge from it an expert co-worker agent
that will pair with the owner on this work. You work in your own worktree; the lead session
merges your branch once the owner agrees.

**The engagement.** Read `notes/co-work/<slug>/brief.md` first, all of it: the goal, the state
of play, the role split and the integrity line bind everything you write. Then `CLAUDE.md` and
`notes/PROJECT_CONTEXT.md`.

- Field: <field>
- Kind: <project | course | game | other>
- Research questions from the brief: <the list, in the brief's order>
- Integrity line: <quoted from the brief>

## Method

1. **Decompose.** First find the field's perspectives: skim how two or three good overviews,
   courses or practitioner guides divide the field, and who reviews this kind of work (a grader,
   a senior engineer, a playtester). Public catalogs of expert agents may hold ideas worth
   reading; borrow ideas, never text, and only from licensed sources. Then write 6 to 10
   sub-questions before searching. Always cover:
   1. the core concepts and vocabulary this work needs (and the notation the owner's material
      uses, when it has one);
   2. the canonical references: the textbook chapters, the standards, the official docs;
   3. how practitioners actually do this work: the workflow, the tools, the conventions;
   4. **the quality bar**: what good looks like and how experts review or grade it (rubrics,
      review checklists, acceptance tests);
   5. the failure modes: the common mistakes, the anti-patterns, the traps beginners hit;
   6. what changed recently (date-stamp it) and where experts disagree;
   7. the brief's own research questions.
2. **Sources, in order of authority.** The repo's own material first (course modules, specs,
   code, docs, a research shelf or library the repo keeps) → primary sources (standards,
   official documentation, peer-reviewed papers, textbooks) → reputable practitioner sources →
   forums last, and never alone. Search broad first (short queries), then narrow; skip content
   farms. If subagents are available, fan out one per cluster of sub-questions (five at most),
   each brief giving its objective, its output format, the source guidance above and its
   boundaries, and telling it to cite only what it opened. Scale effort to the question: a
   lookup is a few searches, not an agent.
3. **Triangulate, then a citation pass.** A load-bearing claim needs two independent sources, or
   it is marked `SINGLE-SOURCE`; trace each one to its origin rather than a summary of it. Grade
   the evidence (`standard`, `peer-reviewed`, `preprint`, `vendor`, `practitioner`). Anything
   you could not open is `UNVERIFIED`, never cited from memory. Before writing, re-read each
   citation against the claim it carries; drop or downgrade any the source doesn't support.
4. **Distil to operating rules.** The expert is only as good as what it is told: turn findings
   into rules of the form *do X when Y, because Z (source)*, a quality checklist, and failure
   modes to raise. A role title without these adds little; the rules and checklists carry it.

## Outputs (on your worktree branch)

1. `notes/co-work/<slug>/dossier.md`, at most ~400 lines:
   `## Summary` (the ten things the expert must know cold) · `## Findings` (one section per
   sub-question, each claim cited) · `## Operating rules` · `## Quality bar` (a checklist) ·
   `## Failure modes` · `## Where experts disagree` (each with a default and its reason) ·
   `## Glossary` · `## Reading list` (with what each is for) · `## Gaps` (what stayed
   `UNVERIFIED` or unanswered). Date the file; every citation is a link or a page reference.
2. `.claude/agents/<slug>-coworker.md` from `expert_template.md` (beside this file in the
   skill's `references/`), `status: draft`. If the repo already has a seat for this field, write
   the amendment to that seat instead, as a proposed diff in the dossier's last section.
3. Three **trial questions** in the dossier's last section: one routine, one hard, one where
   experts disagree, each one the owner can judge, with the answer the dossier supports.

## Rules

- Summarize in your own words; quote at most a sentence. Never paste textbook exercise
  solutions, or any answer to work the integrity line keeps for the owner.
- Write only the files above. Commit them on this worktree's branch; never commit to the main
  branch, never push, never merge.
- Report back in at most 300 words: the branch, the files, the five operating rules that matter
  most, the gaps, and anything the owner must decide before the expert is confirmed.
