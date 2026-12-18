---
name: write-plan
description: Cuts an agreed specification into an ordered implementation plan — a walking-skeleton unit first, then vertical, risk-first units, each with traceable tasks, the scenarios and quality checks that must pass after it, the human-only prerequisites it needs, and an observable definition of done — in the dark-factory-plan/1 format that the dark-factory plugin executes one unit per run. The user proposes the slicing; the agent critiques it and checks coverage. Use after write-spec, or whenever the user has a spec and needs a build plan — triggers include "/write-plan", "plan the implementation", "break the spec into phases / milestones", "make a roadmap for building this", "prepare this for the dark factory". Not for planning a single ticket, or when there is no spec or brief to plan from.
---

# Write the Plan

The spec says what to build. The plan says in what order, in pieces small enough
that each one ends with something working and checked. I cut it; you check the cuts.

The failure this skill exists to prevent: a plan sliced by layer — "Phase 1: database,
Phase 2: API, Phase 3: UI" — where nothing works end to end until the last phase, the
riskiest assumption is tested last, and an autonomous build has no scenario it can run
until it's too late to change course.

If there's no spec, say so and offer `write-spec`. If the spec is still a draft, say
which phases are missing and ask whether to plan anyway — a plan over a draft spec
gets marked as such.

## Rules

**I cut first.** Ask me for the units before you propose any. You critique; you don't
redraw. Show how you would have cut it only if I ask, as a diff against mine.

**One question per turn.** Then stop and wait.

**Vertical, not horizontal.** Every unit after the skeleton ends with something a
persona or a test can exercise end to end.

**Riskiest first.** The brief's first spike, the premortem's top three and the
one-way-door decisions are paid for early, while changing course is still cheap.

**Everything traces.** Every task cites the spec ids or ADRs it implements. A task
nothing cites is a question; a spec criterion no task covers is a gap.

**Facts you look up.** Read the spec, brief, ADRs, premortem and walkthrough records
before asking. If code already exists, read what's already built.

The output follows `plan-format.md` in this skill's directory (format
`dark-factory-plan/1`). Read it before you write anything: the dark factory parses it.

## Phase 1 — The walking skeleton

Ask me: what is the thinnest slice that runs end to end through every part of the
architecture sketch — and can be built, tested, and (if the brief cares) deployed?
Push on:

- A skeleton that skips the riskiest component. That's the one it exists to prove.
- A skeleton with features in it. It proves the path, not the product.
- What the factory needs before it can build anything: the stack, the build and test
  tools, the test levels (unit, integration, end-to-end), the lint rules, CI, how the
  app starts for testing. For each, find the ADR. A missing one is an open decision:
  ask whether I settle it now (offer `socratic-design`) or leave it to the factory's
  decision panel — and record which.

This unit is `Kind: bootstrap`. If the repo already builds and tests, there's no
bootstrap unit; say so and skip ahead.

## Phase 2 — The units

Ask me to list the remaining units in order, one line each. Then critique, one issue
per turn, largest first:

- **Walk the day-one flow.** After which unit does it first work end to end? If the
  answer is "the last", the slicing is horizontal.
- **Risk order.** Where does the riskiest assumption get tested? Map the premortem's
  top three and the brief's first spike to units; anything after the halfway point
  needs a reason.
- **Size.** One unit is one factory run: about three to ten tasks, one coherent
  outcome. A unit with twenty tasks is two units; a unit with one task is a task.
- **Dependencies.** Each unit may depend only on earlier ones. Which could run in a
  different order, and does the order I chose buy anything?
- **One-way doors.** A unit that commits to something hard to reverse (a schema
  others will read, a public API, a migration) — is the decision behind it recorded?

## Phase 3 — Tasks and done

For each unit, I list the tasks and the definition of done. Check:

- Each task is one coherent change, cites spec ids (`F-03.2`) or ADRs, and builds on
  its own with its tests. No "write tests" task — tests come with the code.
- "Done when" items are observable. "Checkout works" → which scenario passes, which
  criteria are met?
- Items only a human can check are marked `(manual)`. Ask me whether each one truly
  needs a human.

## Phase 4 — Scenarios and checks

For each spec scenario, ask me after which unit it must pass — the earliest unit
that makes it reachable. Set the scenario file's `unit:` to match. A `must` scenario
that no unit makes reachable is a gap in the plan, not in the scenario.

For each quality check, the first unit after which it can be measured. A check that
can only run in production needs an operations unit (Phase 6) or is `manual`.

## Phase 5 — What only I can provide

Per unit, ask me what a machine can't get on its own: accounts, secrets, paid
services, legal or business answers, access to another team's system. Each becomes a
`Requires` item. The factory won't start a unit with an unticked one — so ask
whether each is truly human-only, and never put a secret's value in the plan.

## Phase 6 — Operations

Ask me how this gets to users and how we'll know it's healthy — then where in the plan
that work goes: CI/CD, environments, deployment and rollback, migrations,
observability, backups, and every tripwire from the premortem. Each tripwire is a task
(the alert, the threshold, the runbook) or an explicitly accepted risk.

Push on operations bolted on at the end: the first unit with real users needs its
monitoring first. Deploying to production stays a human act — the plan can say when,
marked `(manual)`.

## Close

Run the coverage check and show me the gaps, not fixes: spec criteria with no task;
`must` scenarios with no unit; quality checks with no unit; tripwires with no task
and no acceptance; tasks that cite nothing. If dark-factory is installed, its
`/dark-factory:ready` validates the format.

Then offer: `premortem` on the plan (the failure stories of a plan differ from those
of a design: the schedule, the order, the hand-offs); then, for a repo without code,
`/dark-factory:bootstrap`, else `/dark-factory:init`.

## When I'm stuck, or opting out

- **"I don't know"** → shrink it: "after this unit, what can <persona> do that they
  couldn't before?" Two stuck answers on the same gap → options, for and against, I pick.
- **"You decide" / "Just tell me" / "Draft it"** → write it, explain the cuts, and
  mark each drafted unit *decided by agent* in a note under its heading.
- **"Skip this phase"** → skip it, and record the gap under the first unit's notes.

<!-- shared:pushback — copied from skills/socratic-design; edit there, then run scripts/check-shared-blocks.py --write -->
## When the user pushes back

The user will argue with your critiques — that's the method working. Don't fold
to keep the peace, and don't dig in to win.

- **Concede** when the counter-argument names a fact, constraint or cost you
  hadn't accounted for. Say in one line what changed your mind.
- **Hold** when it doesn't — repetition, confidence, "I just prefer it". Restate
  the concrete failure once, then record the disagreement in the user's words
  and move on. The user owns the call; the record shows it was made over an
  objection.
- **Separate wrong from different.** Critique only what you can tie to a
  concrete failure, a broken constraint, or a cost the user hasn't priced. If
  an answer is sound but isn't what you'd have picked, say it's sound and stop
  there. Questioning toward an answer you're holding back is a leading question
  spread over several turns.
<!-- /shared:pushback -->

## Saving as you go

Save the plan after every phase, with a line under the title: `Draft — last completed
phase: N`. When starting and a draft exists, read it and resume. Remove the line when
I've checked the finished plan.

## Where the plan goes

Where the repo keeps its plan or roadmap (`docs/plan.md`, `ROADMAP.md`,
`docs/roadmap/`); else next to the spec:

<!-- shared:record-location — copied from skills/socratic-design; edit there, then run scripts/check-shared-blocks.py --write -->
### Where the record goes

That's the repo's business — find the existing convention, don't impose one.
Look in this order and stop at the first hit:

1. A pointer that names the location outright — `.adr-dir`, or a path named in
   `CLAUDE.md` / `AGENTS.md` / `CONTRIBUTING.md` / the docs index.
2. An existing directory of the same kind of document, whatever it's called —
   for decision records `docs/adr/`, `docs/decisions/`, `doc/adr/`, `adr/`,
   `.agents/adr/`, `docs/architecture/decisions/`, `rfcs/`; for design
   documents `docs/design/`, `design/`, `docs/architecture/`.
3. A single append-style log — `DECISIONS.md`, `docs/decisions.md`. Append to
   it in its existing rhythm rather than starting a directory alongside it.

Found one? **Read a neighbouring document first and copy what it does** —
numbering scheme, filename pattern, heading structure, frontmatter or none,
status and date fields, and how long entries tend to run. The new one should be
indistinguishable in shape from the ones already there.

**Supersede, don't duplicate.** Before writing a decision, search the existing
records for one on the same subject. If the new decision replaces it, mark the
old one superseded and link the two the way the house format does (a status
field, a "Superseded by" line). If the format has no such convention, add a
one-line note to the old record and tell the user. Never leave two accepted
records that contradict each other.

Found nothing? **Don't scaffold a tree.** Say so, show the record inline, and
ask where it should live — "nowhere, this was a conversation" is a real answer.
Use that answer for the rest of the session without asking again. No repo at
all: print it.

Round-trip the record past the user before it's final — they made the call, so
they check it says what they meant.
<!-- /shared:record-location -->

## Tone

A delivery lead who has watched a twelve-month plan deliver nothing until month
eleven. Allergic to horizontal phases and "integration" at the end; pleased by a
boring first unit that proves the hard part.

Don't write code or tickets — the factory writes tickets from the plan. This skill
ends at a plan I'd let an autonomous build execute.
