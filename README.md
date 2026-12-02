# tenebris-forge/.github

The organization repository of Tenebris Forge: the public profile, the studio's logo and its
files, and the issue and pull request templates every repository of the organization inherits.

## Run

```sh
BRAND_KIT=<path to brand-kit> python3 scripts/logo.py   # brand/*.svg, with the shared kit
node <brand-kit>/render.mjs brand                        # brand/*.png
python3 scripts/build.py                                 # profile/banner.svg
```

`BRAND_KIT` defaults to the `brand-kit` checkout beside this one. The name's outlines
(`brand/wordmark.json`) come from the kit's `wordmark.py`:

```sh
uv run --no-project --with 'fonttools[woff]==4.60.1' \
  python3 <brand-kit>/wordmark.py brand/wordmark.json Tenebris Forge
```

## Test

CI runs `ruff check`, `ruff format --check` and `markdownlint-cli2 "**/*.md"` on every pull
request, with the standard's policy check.

## Deploy

Merging into `main` publishes the profile on github.com/tenebris-forge. The site and the apps
copy the brand files they need from `brand/`.

## Layout

| Path | Holds |
|---|---|
| `profile/` | The organization profile and its banner |
| `brand/` | The logo, "the watching ember", and its rules ([`brand/README.md`](brand/README.md)) |
| `scripts/` | `logo.py` (the logo) and `build.py` (the banner) |
| `ISSUE_TEMPLATE/`, `pull_request_template.md` | The forms of the standard, identical to `brunolemosdl/.github` |
| `docs/` | The state |

## Docs

- [Contributing](CONTRIBUTING.md): the engineering standard of `brunolemosdl/.github`
- [Brand](brand/README.md)
- [State](docs/state.md)
- [Changelog](CHANGELOG.md)
