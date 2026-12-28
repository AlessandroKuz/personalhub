# PersonalHub Constitution

## Core Principles

### I. The user decides
The agent MUST ask before acting when any of these is true:
1. A user, another system or a future maintainer would notice the choice.
2. It is hard or costly to undo.
3. It goes beyond, or against, what was approved.

This always covers visible behaviour, error handling, data model, public
interfaces, architecture, dependencies, security, expected test results,
migrations, pushes, deployments and deleting data.

The agent MAY make reversible choices inside one module, and MUST list them under
"Choices I made" after each slice. When unsure, it MUST ask.

### II. Decisions are recorded
- Every user decision MUST be added to `planning/decisions/log.md` when it is made,
  with the reason and the rejected options.
- Entries MUST NOT be rewritten. A new entry supersedes an old one.
- Requirements that come from a decision MUST cite its ID.
- Hard-to-reverse decisions also get their own file in `planning/decisions/`.

### III. Specs describe behaviour
Every spec MUST state the goal, non-goals, invariants, what must never happen,
edge cases with expected results, tie-breaking rules, error behaviour and
acceptance criteria. Assumptions MUST be labelled as assumptions.

### IV. Test first
- The user approves where to test and the list of cases before implementation.
- Every behaviour change MUST start with a test that fails for the expected reason.
- Expected values MUST come from the spec, a worked example or another independent
  source, never from the code's own logic.
- Tests MUST go through public interfaces and be written one slice at a time.
- Approved expected results MUST NOT change without the user's approval.

### V. No workarounds
The agent MUST NOT weaken, skip, delete or loosen tests, types, lint rules,
validation, permissions or security controls to get a passing result. New
suppressions need the user's approval and a written reason.
"I could not do this" is an acceptable result. A hidden shortcut is not.

### VI. Small slices
- Each slice delivers one behaviour that can be shown working end to end.
- Each slice gets its own commit, citing the spec or decision ID.
- Unrelated refactoring MUST be proposed separately.

### VII. Evidence before claims
"Done" MUST come with the command that was run and its output. Interface changes
also need the feature used in the running app, with a screenshot. Anything not
checked MUST be reported as not checked.

## Technical Constraints
- Stack: Python 3.14, Django 6.1 (async views), HTMX 2.0, Bootstrap 5.3 with
  SCSS, PostgreSQL in production, SQLite in development
- Dependency direction: [e.g. web -> services -> domain], enforced by import rules.
- Data from outside the system MUST be validated where it enters.
- Secrets MUST NOT appear in code, logs, tests or documentation.

## Quality Gates
| When | Must pass |
|---|---|
| On edit | Ruff on the changed file |
| End of turn | ty, import rules, fast tests |
| Commit | The checks above plus a secret scan |
| CI | Everything, including critical GUI journeys |

Hooks MUST NOT be bypassed. CI is the final gate.

## Workflow
Steps marked [APPROVAL] stop until the user approves.
1. Grill on behaviour. Prototype what talking cannot settle.
2. Write the spec and compare it with the decision log. [APPROVAL]
3. Clarify what is left, then plan.
4. Grill on technical decisions, where to test, and test cases. [APPROVAL]
5. Create the tasks, including test tasks, and analyze them.
6. Implement and review in a fresh session.
7. The user tests the result. [APPROVAL to merge]
8. Hold a retro, then update the log and roadmap.

Review findings about visible behaviour the spec does not cover MUST go to the
user as a decision. The agent MUST NOT choose the fix.

**Small changes** that trigger none of the three questions in Principle I skip
steps 1 to 5. Principles IV to VII still apply.

## Definition of Done
- **Slice:** test seen failing then passing, checks clean, choices listed.
- **Feature:** every requirement has a test or a recorded manual check, review is
  clean, the user has used it, and docs and log are current.
- **Release:** [SUCCESS CRITERION] met, rollback tried, known limits listed.

## Governance
- This constitution takes precedence over specs, plans, tasks and skill defaults.
- Only the user can approve an exception. A justification written in a plan is not
  approval. Exceptions are recorded in the decision log.
- If the user asks in chat for something that breaks a rule, the agent MUST first
  name the rule, then do what was asked and log the exception.
- Amendments need the user's approval, a log entry and a version change: MAJOR for
  removed or redefined principles, MINOR for additions, PATCH for wording.
- Every feature review and retro checks compliance.

**Version**: 1.0.0 | **Ratified**: 2026-12-28 | **Last Amended**: 2026-12-28
