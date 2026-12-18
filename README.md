# pragmatic-skills

Agent skills that keep the engineer in the loop.

Most agent tooling optimises for handing you an answer. These optimise for the
opposite: making you produce the answer, and leaving a written record of why.

## Install

**As a Claude Code plugin** — managed, auto-updating:

```
/plugin marketplace add marcin-jasinski/pragmatic-skills
/plugin install pragmatic-skills
```

**With `npx skills`** — editable, and works across Claude Code, Codex, Cursor,
Copilot, Gemini, OpenCode and ~75 other agents:

```
npx skills@latest add marcin-jasinski/pragmatic-skills
```

The installer detects which agents you have and asks which skills to take.
Update later with `npx skills update`.

## The skills

| Skill | What it does |
|---|---|
| [`design-kickoff`](skills/design-kickoff) | Starts a new system from a rough brief without handing you an architecture. Interviews you on the problem, users, constraints and scale; makes you rank quality attributes (and name one you'll be bad at) and turn adjectives into measurable scenarios; has you model the domain and sketch the first architecture *before* it shows any, then critiques your sketch against the drivers. Saves the brief at every phase boundary so a kickoff can span sessions. Ends with a design brief and an ordered backlog of open decisions, ready to take one at a time with `socratic-design`, and offers a `premortem` before you commit. |
| [`socratic-design`](skills/socratic-design) | Questions you through an architecture or design decision instead of handing you options. One open-ended question at a time, critiques your answer, steers you off bad practice without solving it for you, and falls back to laying out options only after 5 rounds on the same gap. Concedes when you name something it missed, holds (and records the disagreement) when you don't. Records each decision as it closes, wherever your repo already keeps them — matching the house format, superseding the old record rather than contradicting it — and asks rather than scaffolding a tree if it can't find one. |
| [`write-spec`](skills/write-spec) | Turns an agreed brief into a spec someone who wasn't in the room can build and a test can check. You write each part first: personas and use cases, features with acceptance criteria, edge and error behaviour, domain and interfaces, user-experience flows, machine-checkable quality checks, and the scenarios virtual users will play. It pushes every criterion until it's observable and traces every feature to a use case. Output follows [`spec-format.md`](skills/write-spec/spec-format.md) (`pragmatic-spec/1`). |
| [`simulate-users`](skills/simulate-users) | Walks the spec's personas through its scenarios before anything is built. You predict where each persona will fail; a `virtual-user` agent that has seen only what a user would see plays the scenario and reports where the spec left it stuck, undefined or harmed. You answer each finding — change the spec, accept, out of scope, or "unrealistic" — and the ones you didn't predict are your blind spots. Checks the spec against your assumptions about users; it doesn't replace real ones. |
| [`write-plan`](skills/write-plan) | Cuts the spec into an ordered plan: a walking skeleton first, then vertical, risk-first units with traceable tasks, the scenarios and quality checks that must pass after each, the prerequisites only you can provide, operations work (deploys, monitoring, the premortem's tripwires) and an observable definition of done. You cut; it checks the cuts and the coverage. Output follows [`plan-format.md`](skills/write-plan/plan-format.md) (`pragmatic-plan/1`), which the dark-factory plugin executes one unit per run. |
| [`premortem`](skills/premortem) | "It's a year from now and this failed — why?" You write the failure stories first; when you stall it changes the angle rather than feeding you risks, then pushes each story into a concrete trigger → chain → consequence. Only then does it add the failures you missed, labelled as agent-raised (via `red-team-architect` when available). You rate, you pick the top three, you propose prevent / detect / contain / accept — every non-prevention gets a real tripwire. The record ends with your **blind spots**: the agent-raised risks you rated as serious — and an offer to turn each tripwire into a tracked issue or alert so it actually fires. |
| [`defend-architecture`](skills/defend-architecture) | Reads the architecture you actually shipped, then interviews you on why. One question at a time, no recommended answer supplied, one pushback per topic (plus one re-ask if dodged), and it checks your answers against the files. Rejects "it's best practice" and "for scalability"; accepts "I don't know" without snark, and "the agent wrote it" as an honest answer it marks Unowned. Ends with a verdict per decision — Solid, Unproven, Gap, Contradicted, or Unowned — plus what to record as an ADR, what to delete, and what to take ownership of — and offers to reason the Gap and Unowned ones through with `socratic-design`. |

## The agents

| Agent | What it does |
|---|---|
| [`virtual-user`](agents/virtual-user.md) | Plays one persona through one scenario against the written spec, step by step — *I see, I try, then* — with only the persona, the goal and the user-facing spec sections. Reports `REACHED`, `STUCK` or `BROKEN`, and each place the spec says nothing, as an open question for the owner. Never proposes a design. Read-only. |
| [`red-team-architect`](agents/red-team-architect.md) | Adversarial reviewer with a fresh context. Reads a design brief, ADR, plan or codebase cold — deliberately without your reasoning — and returns ranked, concrete attacks: failure scenarios, unjustified components, unstated assumptions, and places where the docs and the code disagree, each with file evidence. It never proposes fixes; each attack ends with an open question for you to answer, one at a time. Read-only. |

Agents ship with the Claude Code plugin. `npx skills` installs skills only — to
use an agent elsewhere, copy its file from `agents/` into your agent's subagent
directory (for Claude Code without the plugin: `.claude/agents/`). The skills that
use them fall back to doing the work themselves when they're missing.

## From an idea to a build

The skills chain; each one reads what the previous one wrote and offers the next.

```
idea ─► design-kickoff ─► socratic-design ─► write-spec ─► simulate-users ─► write-plan ─► build
        brief, open        ADRs, one per     features, ACs,  findings answered   units in
        decisions, risks   decision          UX, personas,   in the spec         pragmatic-plan/1
                                             scenarios, QCs
          premortem — on the brief before you commit, and on the plan before you build
          defend-architecture — on what got built, including what an agent decided
```

The build step can be you, or the
[dark-factory](https://github.com/marcin-jasinski/dark-factory) plugin, which takes
the plan one unit at a time with no human approvals — `/dark-factory:bootstrap` for
the walking skeleton, `/dark-factory:run` for each unit after it — and walks the
spec's scenarios against the running system with its own simulated users before it
merges. Everything you settle here (ADRs, spec, plan) the factory treats as already
decided; only what you leave open goes to its agent panel. Afterwards,
`defend-architecture` finds the decisions the factory made and asks you to own them.

None of this needs dark-factory: the skills stand on their own, and the plan is
readable by a human or any agent. The spec and plan formats are defined here, in
[`spec-format.md`](skills/write-spec/spec-format.md) and
[`plan-format.md`](skills/write-plan/plan-format.md), for people and agents alike;
dark-factory reads plans in any form, and this one simply leaves it nothing to guess.

## Repo layout

```
skills/<name>/SKILL.md      # the skill; support files live alongside it
skills/write-spec/spec-format.md   # the spec format (defined here)
skills/write-plan/plan-format.md   # the plan format (defined here)
agents/<name>.md            # subagents (Claude Code plugin only)
scripts/                    # repo tooling (shared-block check)
.claude-plugin/             # plugin.json + marketplace.json for the Claude Code path
```

`SKILL.md` is the portable format — Claude Code and Codex read it natively, and
`npx skills` translates it for the agents that use a different shape.

## Working on these skills

This repo is the source of truth. Edit here, then reinstall to pick the change
up — editing the installed copy under `~/.claude/skills/` instead just makes the
two drift.

### Shared blocks

Skills install one at a time, so they can't share a file at runtime. Rules
that must behave the same in every skill — how to handle pushback, where
records go and how they supersede old ones — are copied into each `SKILL.md`
between `<!-- shared:NAME -->` and `<!-- /shared:NAME -->` markers.

The canonical copy lives in `skills/socratic-design/SKILL.md`. Edit it there,
then sync and check:

```
python3 scripts/check-shared-blocks.py --write   # copy canonical blocks into every skill
python3 scripts/check-shared-blocks.py           # fail if any copy has drifted (CI runs this)
```

Every skill marks what the user handed off with the same words — *decided by
agent* — so a later skill can find what nobody has yet made their own.

## Adding a skill

Drop a directory under `skills/`, then add its path to the `skills` array in
`.claude-plugin/plugin.json`. Agents go in `agents/` as a single markdown file
and are picked up from there without registration. Frontmatter needs a `name` and a `description`;
the description is the only thing an agent sees when deciding whether to load
the skill, so make it say what it does *and* when to trigger it.

## License

MIT
