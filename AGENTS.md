# AGENTS.md

This repository holds trained Padatious intent models, and the script and workflow that make them. It is not a Python package.

## Map

| Path | Content |
|---|---|
| `gen_cache.py` | Trains the models for each combination of `domain_engine`, `stem` and `cast_to_ascii` |
| `.github/workflows/generate_cache.yml` | Runs the script, commits the models and pushes to `dev` |
| `.github/workflows/docs.yml` | Runs `docs/check_examples.py` on pull requests to `dev` and on pushes to `dev`, except the pushes of `generate_cache.yml` |
| `intent_cache*/<lang>/` | Generated model files |
| `docs/` | User and maintainer pages, with `check_examples.py` |
| `renovate.json` | Renovate settings |

## Commands

The repository has no tests and no linter. `.github/workflows/generate_cache.yml` runs, in a `venv` in the repository root:

```bash
uv pip install requests langcodes ovos-core ovos-padatious -c https://github.com/OpenVoiceOS/ovos-releases/raw/refs/heads/main/constraints-alpha.txt
uv pip install --pre -r https://raw.githubusercontent.com/OpenVoiceOS/OpenVoiceOS/refs/heads/main/lists/skills.list
python gen_cache.py
```

The script rewrites tracked model files and takes a long time. Do not run it to check a documentation change.

Check the tables in the pages against the files (standard library only):

```bash
python3 docs/check_examples.py
```

## Rules

- The script writes the model files. Do not edit them by hand.
- `generate_cache.yml` commits with `git add -A`. Keep `venv/` in `.gitignore`.
- A push to `dev` starts `generate_cache.yml`, unless GitHub has disabled it for inactivity.
- The committed models are for `ovos-padatious` 1.4 releases, and releases from 2.0.5 do not use them (`docs/cache-layout.md`).
