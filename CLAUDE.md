@AGENTS.md

# Working rules
Before changing code, read `.specify/memory/constitution.md`.

The "Auto-maintenance" section of `AGENTS.md` does not allow edits on your own:
propose the addition and wait for my approval.

## Commands
- All checks: `just ci`, then `uv run ty check`
- One test file: `just test apps/core/tests/test_views.py`
- Run the app: `just run`, then open http://127.0.0.1:8000

## Asking for a decision
DECISION NEEDED: <area>
Found: <what came up>
Options: <2 or 3, with consequences>
Recommendation: <which one, and why>
Meanwhile: <what I can continue with, or "stopped">

## When blocked
Two failed attempts at the same problem means blocked. Stop and tell me what you
tried, the evidence, the likely cause, and 2 or 3 options with your
recommendation. Then wait.

## Grilling
- Use `grilling`, not `superpowers:brainstorming`.
- Record each round's answers in the decision log before the next round.
- Cover users, scope, states and errors, data, permissions, concurrency,
  performance, migration, deployment, rollback and testing.
- Finish with the remaining assumptions and anything you did not ask about.
- Do not write a spec, plan or code until I say "approved".
- After writing the spec, list every answer that is missing from it or weaker than
  what I decided.

## Before merging
Summarise what changed, evidence from before and after, whether it can be undone,
and what it could affect.

## Where things live
- `planning/project.md`: purpose, users, scope, constraints, definition of done
- `planning/decisions/log.md`: every decision
- `planning/roadmap.md`: now, next, later, dropped, not yet clear, out of scope
- `planning/learnings.md`: surprises, until they become a check, a doc or a decision
- `specs/`: one folder per feature

## Decision log format
D-001 | <date> | supersedes: <ID or none>
Question / Decision / Reason / Rejected / Affects / Revisit if
