# Contributing

Thank you for your interest in CommutatorX. Bug reports, physics corrections, new
operators and documentation fixes are all welcome.

## Set up

```bash
git clone https://github.com/elex07/commutatorx
cd commutatorx
python -m venv .venv && source .venv/bin/activate
pip install -e ".[dev,docs]"
pytest
mkdocs build --strict
```

## Ground rules

- **Correctness first.** Every physics result needs a test against a known identity,
  such as `[x, p] = i hbar`, the Jacobi identity, or a textbook result.
- **Nothing breaks.** Existing behaviour stays available. If something must change,
  deprecate it first and list it in `CHANGELOG.md`.
- **Docs are tested.** Python blocks in `README.md` and `docs/*.md` are run by the
  test suite, so keep them self-contained.
- **Feature-based docs.** Describe capabilities in the README and docs, and keep
  release-specific notes in `CHANGELOG.md` only.

## Making a release

1. Update `__version__` in `src/commutatorx/__init__.py`.
2. Add the changes to `CHANGELOG.md`.
3. Make sure CI is green.
4. Tag the release the way `.github/workflows/publish.yml` expects and push the tag.
5. In a fresh virtual environment, run `pip install -U commutatorx` and try it.
