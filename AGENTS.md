# PersonalHub: Agent Instructions

Before changing code, read `.specify/memory/constitution.md`.

## Project
Django 6.1 SSR portfolio. Python 3.15, uv, just. Bootstrap 5.3 SCSS + custom CSS tokens. HTMX 4.0. 5 languages (EN/IT/ES/DE/UK). PostgreSQL prod, SQLite dev.

## Commands
- `just install`: uv sync
- `just run`: uvicorn dev (reload .html/.css/.scss/.js), then open http://127.0.0.1:8000
- `just test`: pytest. One file: `just test apps/core/tests/test_views.py`
- `just lint` / `just format`: ruff check/format
- `just migrate` / `just makemigrations`
- `just messages` / `just compile-messages` / `just i18n`
- `just compress`: SCSS/JS offline compilation
- `just ci`: lint + format check + test. All checks: `just ci`, then `uv run ty check`
- `just up`: docker compose build + up -d
- `just secret-key`: generate SECRET_KEY
- `uv run manage.py <command>`

## Structure
- `apps/core/`: home, about, work, contact views
- `apps/projects/`: portfolio (scaffolded)
- `apps/blog/`: blog (scaffolded)
- `config/settings/{base,dev,test,staging,prod}.py`
- `templates/`: base.html, components/_*.html, error pages
- `static/css/main.css`: tokens + custom CSS
- `static/css/home.css`: page styles
- `static/scss/custom.scss`: Bootstrap overrides
- `static/js/`: modular JS
- `locale/{en,it,es,de,uk}/`: translations
- `design-system/`: submodule (canonical design ref)

## Conventions
- Views: `async def` (error handlers: sync `def`)
- Templates: Django template lang, partials prefixed `_`
- i18n: `{% load i18n %}`, `{% trans %}`, `{% blocktrans %}`
- URLs: `i18n_patterns`, admin at `/stratos/`
- Ruff: py315, line-length 88, double quotes
- Tests: pytest, ASGI Django, `apps/*/tests/`, `asyncio_mode = auto`
- Git: no direct pushes to `main`. Pre-commit: ruff + djhtml + uv-lock
- Design: editorial/minimalist, DM Sans + JetBrains Mono, accent #275DAD, sharp 2px corners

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

## Auto-maintenance
- When you discover a project pattern, convention, or command not listed here, propose adding it to the relevant section and wait for my approval
- When the user gives preference feedback, propose adding it here and wait for my approval
- Keep under 200 lines; if exceeded, split into `docs/agent/*.md` and reference via `opencode.json` instructions
- Never remove the Auto-maintenance section
