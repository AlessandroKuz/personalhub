# Changelog

## [v0.3.0] - 2026-12-28

### Fixed

- fix: serve pages on the dev server again (e870482)
- fix: make the go back and try again buttons work in production (bce73be)
- fix: let pre-commit install djhtml itself (75179f8)
- fix: keep Linux line endings in shell scripts (1c0f10a)
- fix: stop deploy.sh from hanging before the restart (84eb031)

### Updated

- perf: start the app faster in Docker (5c93b00)
- chore: move to Python 3.15 (c714d6f)
- chore: update HTMX to 4.0.2 and Bootstrap to 5.3.9 (ef1b08c)
- chore: update dependencies and add ty (5a6ce6e)
- chore: update Ruff and uv in pre-commit and CI (a5d4d89)
- chore: remove the unused HTMX 2 exception from the security policy (230920f)
- ci: update the GitHub Actions (fa3b994)
- ci: build the Docker images on an arm64 machine (2594a73)

### Other

- chore: add agent workflow for a trial (658e98b)
- chore: ignore the local rules file (0210745)
- docs: agent rules, backlog, example environment file and README (456c484, 01d1ae4, 1c7a30f, d22049c, a381b8c, fdc2968)

---

## [v0.2.3] - 2026-06-24

### Fixed

- fix: multi-arch CI, Dash compat, CF purge prefix (3cbae01)

---

## [v0.2.2] - 2026-06-24

### Fixed

- fix: remove --noinput from compilemessages calls (9ed3ebd)

---

## [v0.2.1-fix] - 2026-06-24

### Other

- ci: lowercase repo name for GHCR tag (0c28425)
- ci: exclude submodules from docker build (8133fcc)

---

## [v0.2.1] - 2026-06-24

### Updated

- update: update uv version in github CI/CD Pipeline (f992e3a)

### Other

- ci: add GHCR pipeline, gettext, compilemessages, deploy script (42b1edc)
- chore: add opencode agent config and instructions (cb5587d)
- test: close gaps, deduplicate, drop dead tests (2dab04e)

---
