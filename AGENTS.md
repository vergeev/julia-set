# Project Overview

- This project uses Python 3.14, as specified in `.python-version`.
- The Julia iteration implementation is in the `julia_set` package.
- The project uses `uv` as its package and dependency manager.

## Testing

- Write tests in arrange-act-assert structure, with each section separated by a blank line.
- Parametrize similar tests.
- Do not use comments in tests.

## Formatting

- Run `uv run ruff check .` to check Python code for lint errors.
- Run `uv run ruff check --fix .` to automatically fix supported lint issues.
- Use `uv run ruff format` to format Python code.

## Type Checking

- Use `uv run pyrefly check` in strict mode for type checking; tests are not a substitute for type checking.

## Git Hooks

- After cloning, enable the repository's pre-commit hook for that clone with `git config --local core.hooksPath .githooks`.

## Protected Files

- Do not modify, rename, delete, or regenerate any file named `study_notes.txt`.