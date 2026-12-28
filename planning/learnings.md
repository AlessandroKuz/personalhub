# Learnings

Surprises, kept here until they become a check, a doc or a decision.

- **2026-12-28:** The test settings turn the asset compressor off, so the tests passed
  while the home and contact pages returned a 500 on the development server (D-007).
- **2026-12-28:** Compiled translations are not in git. On a fresh clone, install
  gettext and run `just compile-messages`, or every language shows English.
- **2026-12-28:** The marquee stops when the system asks for reduced motion. That is
  intended, not a bug.
