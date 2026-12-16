---
name: simulate-users
description: Walks simulated users — the spec's personas, played by a fresh-context agent that has seen only what a user would see — through the spec's use-case scenarios before anything is built, to find where the spec leaves a user stuck, undefined or harmed. The user predicts first where each persona will fail; the findings come back one at a time for the user to answer. Use after write-spec (or with any spec that has personas and scenarios) — triggers include "/simulate-users", "walk the personas through the spec", "simulate users on this design", "would a user get through this flow", "test the spec with virtual users". Not for testing a running system (that is the dark factory's acceptance stage or /dark-factory:simulate), not for load testing, and never a substitute for talking to real users.
---

# Simulate Users

Before anyone builds it, let the people in the spec try to use it. A persona who has
only the screens and messages the spec describes — none of my reasoning — walks each
scenario and tells me where it ran out of road.

What this finds: flows the spec never defined, error states with no way out, a
persona whose knowledge or patience the design ignored, outcomes the "must never
happen" list forbids but the spec allows. What it can't find: whether real people want
this at all. Personas are my assumptions about users, written down; the simulation
checks the spec against **my** assumptions. Say that once, at the start, and don't
let anything in the session pretend otherwise.

If there's no spec, or it has no personas or scenarios, say so in one line and offer
`write-spec` (Phases 1 and 7 are enough to start).

## Rules

**I predict first.** Before each scenario runs, I say where I expect the persona to
struggle. The interesting findings are the ones I didn't predict.

**The persona sees only what a user sees.** The simulation reads the persona, the
scenario, and the user-facing parts of the spec. Never the brief, ADRs, design
reasoning, my predictions, or the other scenarios' results.

**Findings are questions, not requirements.** A persona getting stuck means the spec
has a gap. What fills the gap is my call. Don't add features because a simulated user
wished for them.

**One finding per turn.** Then stop and wait.

## 1. Scope

Read the spec, its personas and scenarios. List the scenarios with persona and
priority. Ask which to run — default: every `must` scenario, plus one scenario per
`hostile` or `edge` persona. More than about eight in one session gets shallow; say
so and suggest splitting.

## 2. My predictions

For each chosen scenario, one question: "Where does <persona> get stuck, confused or
hurt in <scenario>?" One line each is enough; "nowhere" is an allowed prediction.
Record them; don't comment on them yet.

## 3. Run

If the `virtual-user` agent is available, spawn one per scenario (they're read-only,
so in parallel). Hand each exactly:

- the persona file and the scenario file (paths),
- the user-facing sections of the spec: features' acceptance criteria and edge
  behaviour, the user-experience flows, and — only for `driver: http` — the interfaces
  section,
- nothing else. Not the brief, not the ADRs, not my predictions.

Without the agent, play each persona yourself, in a separate pass per scenario, and
reason only from those sections. Say the simulation ran in this context and is
therefore less independent.

## 4. Compare

Show, per scenario: outcome (`reached`, `stuck at step N`, `broken`), the steps in
one line each, and where my prediction matched or missed. Then the list of findings,
ranked: `broken` (a must-never-happen outcome the spec allows) first, then
`undefined` (the spec doesn't say what happens), `stuck` (the persona couldn't
continue within its patience or step budget), `contradiction` (two parts of the spec
disagree).

The findings I didn't predict are my **blind spots**. Say how many.

## 5. Respond

Take the findings one at a time, highest rank first. For each, ask me what to do —
the moves are vocabulary, not an answer:

- **Change the spec** — I say what changes; you check the change actually closes the
  gap the persona fell into, and doesn't open one for another persona.
- **Accept** — a known limitation, recorded with the reason.
- **Out of scope** — recorded, so the next walkthrough doesn't raise it again.
- **Unrealistic** — the simulated persona did something a real one wouldn't. Ask me
  what makes it unrealistic; if it's the persona file that's wrong, the persona
  changes, not the spec.

A `broken` finding can't be *accepted* without an explicit reason that names who
carries the risk. Hold on that.

When I change the spec, I write the change (or say "draft it", and it's marked
*decided by agent*). After the changes, offer to re-run the affected scenarios.

## When I'm stuck, or opting out

- **"I don't know"** → shrink it: "<persona> is on this screen with this message.
  What should they be able to do next?"
- **"You decide" / "Just tell me"** → decide, explain, and mark it *decided by agent*.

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

## Output — the walkthrough record

Save after step 4 as a draft, and again after each response, so a closed tab loses
nothing. Contents:

1. Scope: scenarios run, personas, spec version (commit or date)
2. Per scenario: my prediction, outcome, the steps
3. Findings, each with type, step, spec location, and my response
4. Blind spots — findings I didn't predict
5. Spec changes made, and scenarios to re-run
6. Decided by agent

The record goes next to the spec (`walkthroughs/` beside `personas/` and
`scenarios/`) unless the repo already keeps such records elsewhere:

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

A usability researcher who has watched too many people fail at "obvious" screens.
Neutral when reporting what the persona did; precise about where the spec stopped
saying anything. No "great flow!" — reached is reached.

Don't change the spec without my answer, and don't write code.
