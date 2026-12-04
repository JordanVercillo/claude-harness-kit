# Prior art: why `/co-work` is shaped this way

Researched 2026-12-04 (three research passes, five citations re-opened and checked). Read this
when changing the skill, not when running it. Evidence grades: **peer-reviewed**, **RCT**,
**preprint**, **vendor** (a company's own docs or claims), **practitioner**.

## What already exists

Nothing found does the whole loop (brief → research into an expert → the owner grills the expert
→ pair as peers). Each project covers part of it, and the grill-the-expert step had no match.

| Project (licence) | Covers | Borrowed here | Left behind |
|---|---|---|---|
| obra/superpowers, `brainstorming` (MIT) · https://github.com/obra/superpowers | the brief | one question at a time with 2–3 approaches and a pick; the playback of each settled part; a hard gate, nothing built before the human approves | the human approves but never co-builds |
| mattpocock/skills, `grilling` and `teach` (MIT) · https://github.com/mattpocock/skills | the grill; a stateful tutor | the design tree walked in rounds, each question carrying a recommended answer; "finding facts is your job, never the user's" (checked); `teach` keeps learner state in files | grilling writes no file (ours logs every answer) |
| BMAD-METHOD Toolsmith, agents with memory (MIT) · https://docs.bmad-method.org/toolsmith/agents-with-memory/ | forging a specialist | an agent with its own identity files and an onboarding conversation, "First Breath" (checked); here the charter plus the optional `memory: project` | a heavy installer; built by interview, with no field research |
| Stanford STORM / Co-STORM (MIT) · https://github.com/stanford-oval/storm | research into an expert | find the field's perspectives first, then question grounded sources; a human in the expert roundtable | its experts aren't kept as reusable agents |
| github/spec-kit `clarify` (MIT) · https://github.com/github/spec-kit | the brief | coverage checked per section, a capped set of questions each with a recommendation, answers logged by dated session | spec ceremony for creative or small work |
| Agent OS `plan-product` (MIT) · https://github.com/buildermethods/agent-os | the brief | mission, roadmap and stack written as the "current state and goal" files | no persona, no pairing |
| disler meta-agent (no licence: ideas only) · https://github.com/disler/claude-code-hooks-mastery | writing an agent | read the live subagent docs before writing an agent file; minimal tools | no domain research |
| Claude Code Learning output style (vendor) · https://code.claude.com/docs/en/output-styles | the peer loop | `TODO(human)` at a real decision, then Context / Your task / Guidance, wait, one insight (checked); here `TODO(owner)` | styles don't reach subagents, so the charter carries it |
| Anthropic skill-creator (Apache-2.0) · https://github.com/anthropics/skills | testing a skill | runs with and without the skill, compared: the trial in Phase 3 | — |
| wshobson/agents, VoltAgent awesome-claude-code-subagents (MIT) | static expert catalogs | worth reading for ideas before forging | generic, unaudited personas |

## What the evidence says

1. **A role label alone doesn't make a model more expert.** 162 personas in system prompts gave
   no consistent gain on objective questions (Zheng et al., peer-reviewed, EMNLP Findings 2024,
   checked: https://aclanthology.org/2024.findings-emnlp.888/); expert personas gave no reliable
   gain on GPQA or MMLU-Pro, and mismatched ones hurt (Wharton Prompting Science Report 4,
   preprint: https://arxiv.org/abs/2512.05858). Contested: ExpertPrompting and Multi-expert
   Prompting report gains on open-ended outputs judged by a model
   (https://arxiv.org/abs/2305.14688). → *The expert's authority is its sources:* the charter's
   operating rules, quality bar and failure modes, each traced to the dossier. The title only
   sets stance and tone, which is what vendor guidance uses a role for.
2. **Grounded context, a few canonical examples and an explicit checklist do the work.**
   Anthropic's context-engineering guidance (vendor:
   https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents);
   self-generated checklists improved reasoning scores (TICK/STICK, preprint:
   https://arxiv.org/abs/2410.03608). → the dossier's `## Operating rules` and `## Quality bar`;
   the charter loads short, the dossier loads on demand (skills' progressive disclosure).
3. **Over-reliance has the strongest evidence of any risk.** In a randomized study, developers
   using AI help scored 50% on a follow-up quiz against 67% for hand-coders, and the time saved
   was not significant; the few who asked conceptual questions scored highest, an observation
   the authors don't treat as causal (Anthropic, RCT, n=52, checked:
   https://www.anthropic.com/research/AI-assistance-coding-skills). Unrestricted chat cut exam
   scores; a guardrailed tutor only recovered the no-AI level (Bastani et al., peer-reviewed,
   PNAS 2025). → the owner's parts stay theirs, explain-backs, predict-before-show, and the
   course ladder in `modes.md`. Cognitive forcing functions reduce over-reliance but are the
   least liked (Buçinca et al., peer-reviewed: https://arxiv.org/abs/2102.09692), so they apply
   where the owner is learning or must defend the work.
4. **People use an AI pair in two modes**: acceleration, when they know the next step, and
   exploration, when they don't (Barke et al., "Grounded Copilot", peer-reviewed). Proactive
   suggestions helped until they came too often (preprint: https://arxiv.org/abs/2410.04596).
   → read the mode; proactivity is the owner's dial, recorded in the brief.
5. **Peer means pushing back.** Models drift toward agreeing with the user (Sharma et al.,
   "Towards Understanding Sycophancy", preprint: https://arxiv.org/abs/2310.13548). → disagree
   with evidence, then log the owner's ruling with their reason.
6. **Pairing protocols are established practice, with mixed evidence on outcomes.**
   Navigator–driver, ping-pong and strong-style (practitioner:
   https://martinfowler.com/articles/on-pair-programming.html). Experienced developers using
   agents keep the navigator's seat (preprint: https://arxiv.org/abs/2512.14012). → the styles
   in `modes.md`; for building, the owner navigates and the co-worker drives.
7. **Study modes scaffold instead of answering**: Claude's learning mode, ChatGPT study mode and
   Khanmigo all use Socratic questions and hints (vendor). They're prompt layers that can be
   switched off, and Khanmigo's own evaluations are mixed. → the integrity line is quoted from the
   real policy and recorded in the brief, not left to a style.
8. **Research that decomposes, fans out briefly, and checks its citations.** One subagent per
   sub-question with an objective, an output format and boundaries; broad queries first; a
   separate citation pass (Anthropic multi-agent research, vendor:
   https://www.anthropic.com/engineering/multi-agent-research-system). Trace claims to the
   original (Caulfield's SIFT, practitioner: https://hapgood.us/sift/); even strong models often
   cite sources that don't support the claim (ALCE, peer-reviewed:
   https://arxiv.org/abs/2305.14627). → `research_brief.md`'s method, evidence grades, and the
   lead re-opening three sources when the research lands.

## Where `/co-work` goes past the prior art

- **The owner grills the expert** before it is trusted, with a trial run on questions they can
  judge, against a plain baseline: no surveyed project does this.
- **One file, two uses**: the charter the main session takes on is also the seat for deep dives.
- **The integrity line is part of the contract**, quoted from the real policy and copied verbatim
  into the expert, so a course, client or employer rule binds every session.
