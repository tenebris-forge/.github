# CLAUDE.md

The organization repository of Tenebris Forge. It follows `brunolemosdl/.github`
(`CONTRIBUTING.md`, `ENGINEERING.md`). Public: nothing private, personal or secret goes here.

- `ISSUE_TEMPLATE/` and `pull_request_template.md` are copies of `brunolemosdl/.github`: change
  them there first, then copy them here unchanged.
- The logo is drawn by `scripts/logo.py` with the kit of `tenebris-forge/brand-kit`; never edit an
  exported file by hand. Rerun `logo.py` and the kit's `render.mjs`, then compare the PNGs.
- The profile's lines of work and stack follow the site (`tenebris-forge/site`,
  `scripts/copy.mjs`).
- Test: `uvx ruff check .`, `uvx ruff format --check .`, `npx markdownlint-cli2 "**/*.md"`.
