# Decision log

Every decision, newest last. Entries are never rewritten: a new entry supersedes an
old one. This file is public, so nothing private goes in it.

Technical decisions made before 2026-12-28 are in the
[docs repo](https://github.com/AlessandroKuz/personalhub-docs/blob/main/docs/decisions.md).

## D-001 | 2026-12-28 | supersedes: none
- **Question:** How should coding agents work in this project?
- **Decision:** Trial the approved constitution and project rules here, with Spec Kit
  1.5.0, speckit-superpowers-bridge 1.4.0, Superpowers and the `grilling` skill
  (mattpocock/skills, commit 558baad).
- **Reason:** The user decides what matters, and widely used tools are preferred to
  custom ones.
- **Rejected:** SpecKit Grill Me (too young), the whole mattpocock suite (overlaps).
- **Affects:** `.specify/`, `.claude/skills/`, `CLAUDE.md`
- **Revisit if:** the trial feature shows that a step costs more than it gives.

## D-002 | 2026-12-28 | supersedes: none
- **Question:** Where do the decision log and project documents live?
- **Decision:** In `planning/`, in this repo.
- **Reason:** `docs/` is a separate repo, so each decision would need commits in two
  repos.
- **Rejected:** The `docs/` submodule.
- **Affects:** Paths in the constitution and `CLAUDE.md`
- **Revisit if:** the documentation moves into this repo.

## D-003 | 2026-12-28 | supersedes: none
- **Question:** May the constitution, specs and decision log be public?
- **Decision:** Yes, as long as nothing private goes in them.
- **Reason:** The repo is public and these files belong with the code.
- **Rejected:** Keeping them out of git.
- **Affects:** `planning/`, `specs/`, `.specify/`
- **Revisit if:** a decision depends on private information.

## D-004 | 2026-12-28 | supersedes: none
- **Question:** Which feature tries out the workflow?
- **Decision:** The contact form: fields, validation and email sending. No cal.com
  embed.
- **Reason:** It is already planned, and it raises real questions about errors, spam
  and personal data.
- **Rejected:** Unique page titles and descriptions (too small to test the workflow).
- **Affects:** `/contact/`
- **Revisit if:** grilling shows it is too large for a trial.

## D-005 | 2026-12-28 | supersedes: none
- **Question:** The constitution lists quality gates the project does not have. What
  now?
- **Decision:** Exception until after the trial. Import rules and the secret scan do
  not exist yet. `ty` is installed but run by hand, not by a hook or CI.
- **Reason:** Try the workflow first, then automate the gates.
- **Rejected:** Adding every gate before the trial.
- **Affects:** Quality Gates in the constitution
- **Revisit if:** the trial is finished.

## D-006 | 2026-12-28 | supersedes: none
- **Question:** `AGENTS.md` tells agents to update it on their own. Does that stand?
- **Decision:** No. Agents propose the addition and wait for approval.
- **Reason:** It conflicts with "The user decides".
- **Rejected:** Leaving both rules in place.
- **Affects:** `CLAUDE.md`
- **Revisit if:** asking for each addition becomes a burden.

## D-007 | 2026-12-28 | supersedes: none
- **Question:** How do we fix the error 500 on the development server?
- **Decision:** Add Django's `static` context processor in `config/settings/base.py`.
- **Reason:** `base.html` uses `{{ STATIC_URL }}`, which was empty in development.
- **Rejected:** Going back to `{% static %}`, which would undo a staging fix (00ad036).
- **Affects:** All environments. Not checked on staging yet.
- **Revisit if:** the staging build reports a compression error.

## D-008 | 2026-12-28 | supersedes: none
- **Question:** Which files does Ruff skip?
- **Decision:** `.specify` and `docs`.
- **Reason:** A Python file from Spec Kit fails the lint rules, and newer Ruff versions
  also format code blocks in the Markdown of the docs submodule.
- **Rejected:** Editing files that belong to Spec Kit or to the docs repo.
- **Affects:** `pyproject.toml`
- **Revisit if:** the docs repo gets its own Ruff setup.

## D-009 | 2026-12-28 | supersedes: none
- **Question:** Do we move to Python 3.15, and do we keep supporting 3.14?
- **Decision:** Move to 3.15 as the minimum. This changes the stack line of the
  constitution, which becomes version 1.0.1.
- **Reason:** Tests, lint and type checks pass on 3.15.3 on Windows and Linux, Django
  6.1 supports it, and only one version is ever deployed.
- **Rejected:** Allowing both versions, staying on 3.14.
- **Affects:** `.python-version`, `pyproject.toml`, `uv.lock`, `Dockerfile`, CI, README,
  `AGENTS.md`, the constitution
- **Revisit if:** the Docker image or staging fails on 3.15. Neither was tested yet.

## D-010 | 2026-12-28 | supersedes: none
- **Question:** Do we move from HTMX 2 to HTMX 4?
- **Decision:** Yes, to 4.0.2, before any feature uses it. This changes the stack line
  of the constitution, which becomes version 1.0.2.
- **Reason:** No template or script uses HTMX yet, so there is nothing to migrate.
  Version 4 changes how attributes are inherited, so code written for version 2 could
  need changes later.
- **Rejected:** Updating to 2.0.11 and migrating later.
- **Affects:** `templates/base.html`, `AGENTS.md`, the constitution, the contact form
- **Revisit if:** the contact form needs something that `django-htmx` does not support
  in version 4 yet.

## D-011 | 2026-12-28 | supersedes: none
- **Question:** The "Go back" and "Try again" buttons do nothing in production, because
  the security policy blocks inline click handlers. How do we fix them?
- **Decision:** Move the click code to `static/js/goBack.js`. `500.html` keeps its own
  small script with the nonce, because it must work without static files. A test
  rejects inline handlers in any template.
- **Reason:** The policy stays as strict as it is, and the test covers what development
  does not show.
- **Rejected:** Allowing inline handlers in the policy.
- **Affects:** The error pages and the "coming soon" pages
- **Revisit if:** the policy is also turned on in development.

## D-012 | 2026-12-28 | supersedes: none
- **Question:** Does the production security policy still need its exception for one
  inline style?
- **Decision:** No, remove it.
- **Reason:** It matched the style that HTMX 2 added to the page. HTMX 4 does not add an
  inline style.
- **Rejected:** Keeping it, which would allow something nothing uses.
- **Affects:** `SECURE_CSP` in `config/settings/prod.py`. Checked in a browser with
  production settings, not by an automated test.
- **Revisit if:** we go back to HTMX 2.

## D-013 | 2026-12-28 | supersedes: none
- **Question:** `AGENTS.md` and `CLAUDE.md` must never get out of sync. How?
- **Decision:** `AGENTS.md` is the only file with content. `CLAUDE.md` holds one line
  that imports it. The working rules, and the change from D-006, are now in `AGENTS.md`.
- **Reason:** With one source there is nothing to keep in sync, and every coding agent
  gets the same rules.
- **Rejected:** A symlink, because git on Windows checks it out as a plain text file
  unless symlinks are enabled. Two full copies, because they drift apart.
- **Affects:** `AGENTS.md`, `CLAUDE.md`
- **Revisit if:** every tool we use reads `AGENTS.md` directly.

## D-014 | 2026-12-28 | supersedes: none
- **Question:** The app needs about 17 seconds to start in staging. How do we speed it
  up?
- **Decision:** Compile the Python packages when the image is built
  (`UV_COMPILE_BYTECODE=1`), and compile only this project's translations at startup.
- **Reason:** Without compiled files, every startup step compiles Django again. In a
  test with half a CPU, startup went from about 17 to 11 seconds.
- **Rejected:** Raising staging's CPU limit, which shows how the site behaves on a small
  server.
- **Affects:** `Dockerfile`, `entrypoint.sh`. The image grows by about 23 MB.
- **Revisit if:** the size of the image becomes a problem.

## D-015 | 2026-12-28 | supersedes: none
- **Question:** `deploy.sh` never gets past its pre-start tasks, because `entrypoint.sh`
  ignores the command it is given and starts the web server instead. How do we fix it?
- **Decision:** Remove that step, and wait until the app is healthy before purging the
  Cloudflare cache.
- **Reason:** `entrypoint.sh` already does the same tasks at every start.
- **Rejected:** Keeping the step and bypassing `entrypoint.sh`, which would do the same
  work twice.
- **Affects:** `deploy.sh`. Tested with fake commands and a dry run on staging, not on
  the server.
- **Revisit if:** the startup tasks move out of `entrypoint.sh`.

## D-016 | 2026-12-28 | supersedes: none
- **Question:** Building the arm64 image takes very long. Do we still need it, and how do
  we speed it up?
- **Decision:** Keep both images, and run the Docker workflow on GitHub's arm64 machines.
- **Reason:** Production runs on arm64, and `just staging-ghcr` uses the amd64 image.
  `libsass` has no ready-made arm64 package. Compiling it under emulation took 14 minutes
  on a PC, while for amd64 nothing has to be compiled.
- **Rejected:** Dropping either image. Building each one on its own machine and joining
  them, which needs a longer workflow.
- **Affects:** `.github/workflows/docker-deploy.yml`. It runs only on version tags, so the
  next release is its first real test.
- **Revisit if:** `libsass` is replaced or publishes an arm64 package.

## D-017 | 2026-12-28 | supersedes: none
- **Question:** `just up` and `just deploy` used their own project name, so on the server
  they start a second stack next to the live one. How do we prevent that?
- **Decision:** Remove the separate name, so every production command uses the same stack
  as `deploy.sh`, and let `just deploy` run `deploy.sh`.
- **Reason:** One stack and one way to deploy. The old `just deploy` did not download the
  published image either.
- **Rejected:** Using the separate name in `deploy.sh` too, which would move the live site
  to new, empty volumes.
- **Affects:** `justfile`, README. `just down` now stops the live site when it is run on
  the server.
- **Revisit if:** production and another stack have to run on the same machine.
